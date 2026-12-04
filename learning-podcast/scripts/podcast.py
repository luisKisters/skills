"""Learning podcast from a script with [PAUSE n] markers, local OmniVoice (MLX).

  python podcast.py plan  SCRIPT --target 18:00 [--quiz-marker "Das war der Stoff" --quiz-target 5:00]
  python podcast.py gen   SCRIPT --target 18:00 [...] [--only 3,17]
  python podcast.py check SCRIPT --blocks 9,12        # ASR transcript of cached blocks
  python podcast.py build SCRIPT --target 18:00 [...] [--out podcast.m4a]

Use the same --target / --quiz-* / --voice / --steps options for plan, gen and build.
The script text is never changed. [PAUSE n] lines become n seconds of silence.
Pronunciation fixes go in a JSON file (--pron): {"<block index>": [["Wort", "Lautschrift"], ...]}.
They change only what the model reads, not the script.
"""
import re, sys, json, time, argparse, subprocess, hashlib
from pathlib import Path
import numpy as np

SR = 24000
MODEL = "mlx-community/OmniVoice-bf16"
ASR_MODEL = "mlx-community/Qwen3-ASR-0.6B-8bit"


def mmss(s):
    if ':' in str(s):
        m, sec = str(s).split(':')
        return int(m) * 60 + float(sec)
    return float(s)


def fmt(s):
    return f"{int(s // 60)}:{s % 60:04.1f}"


def parse(path):
    parts = re.split(r'^\[PAUSE ([\d.]+)\]\s*$', Path(path).read_text(), flags=re.M)
    blocks = [p.strip() for p in parts[0::2]]
    pauses = [float(x) for x in parts[1::2]]
    if blocks and not blocks[-1]:
        blocks.pop()
    return blocks, pauses


def apply_pron(a, i, txt):
    for old, new in a.pron_map.get(str(i), []):
        txt = txt.replace(old, new)
    return txt


def est_seconds(txt):
    """Length in seconds at speed 1.0, as the MLX port computes target_len."""
    from mlx_audio.tts.models.omnivoice.duration import RuleDurationEstimator
    raw = RuleDurationEstimator().estimate_duration(txt, "Nice to meet you.", 25)
    return max(10, int(raw * 1.15)) / 25


def quiz_index(a, blocks):
    if not a.quiz_marker:
        return None
    for k, b in enumerate(blocks):
        if a.quiz_marker in b:
            return k
    sys.exit(f"Quiz marker not found: {a.quiz_marker!r}")


def plan(a, verbose=True):
    """Speed and extra thinking-pause seconds that hit --target and --quiz-target."""
    blocks, pauses = parse(a.script)
    q = quiz_index(a, blocks)
    est = [est_seconds(apply_pron(a, i, b)) for i, b in enumerate(blocks)]
    pz = pauses + [0.0] * (len(blocks) - len(pauses))
    qi = q if q is not None else len(blocks)
    s_pre, s_quiz = sum(est[:qi]), sum(est[qi:])
    p_pre, p_quiz = sum(pz[:qi]), sum(pz[qi:])
    think = [i for i in range(qi, len(pauses)) if pauses[i] >= a.think_min]
    speed, extra = a.speed or 1.0, 0.0
    if a.target and a.quiz_target and q is not None:
        T, Q = mmss(a.target), mmss(a.quiz_target)
        speed = a.speed or s_pre / (T - Q - p_pre)
        extra = (Q - s_quiz / speed - p_quiz) / max(1, len(think))
        if extra < 0:
            print(f"WARNING: quiz too long by {-extra * len(think):.0f}s at this speed; shorten the quiz text or its pauses.")
            extra = 0.0
    elif a.target:
        speed = a.speed or (s_pre + s_quiz) / (mmss(a.target) - p_pre - p_quiz)
    if not 0.8 <= speed <= 1.25 and verbose:
        print(f"WARNING: speed {speed:.3f} is outside 0.8-1.25; it will sound unnatural. Change the text or the pauses.")
    total = (s_pre + s_quiz) / speed + p_pre + p_quiz + extra * len(think)
    if verbose:
        print(f"{len(blocks)} blocks, {len(pauses)} pauses ({p_pre + p_quiz:.0f}s silence)")
        print(f"speed {speed:.3f}, +{extra:.2f}s on {len(think)} thinking pauses (>= {a.think_min}s after quiz start)")
        print(f"estimate: total {fmt(total)}", end="")
        if q is not None:
            print(f", quiz {fmt(s_quiz / speed + p_quiz + extra * len(think))} (from block {q})")
        else:
            print()
    return speed, extra


def cache_dir(a):
    if a.cache:
        return Path(a.cache)
    h = hashlib.sha1(str(Path(a.script).resolve()).encode()).hexdigest()[:8]
    return Path.home() / '.cache/learning-podcast' / f"{Path(a.script).stem}-{h}"


def gen(a):
    import mlx.core as mx
    from mlx_audio.tts.utils import load_model
    from mlx_audio.audio_io import write
    from mlx_audio.tts.models.omnivoice.utils import create_voice_clone_prompt
    speed, _ = plan(a)
    cache = cache_dir(a); cache.mkdir(parents=True, exist_ok=True)
    blocks, _ = parse(a.script)
    ref_text = a.ref_text or first_sentences(blocks[0])
    meta = {"voice": a.voice, "ref_text": ref_text, "steps": a.steps, "speed": round(speed, 4), "language": a.language}
    mf = cache / 'meta.json'
    if mf.exists() and json.loads(mf.read_text()) != meta and not a.only:
        print("Settings changed: clearing the block cache.")
        for f in cache.glob('*.npy'): f.unlink()
        (cache / 'ref.wav').unlink(missing_ok=True)
    mf.write_text(json.dumps(meta, ensure_ascii=False))
    mx.set_cache_limit(512 * 1024**2)
    m = load_model(MODEL)
    ref = cache / 'ref.wav'
    if not ref.exists():
        r = list(m.generate(text=ref_text, language=a.language, instruct=a.voice, num_steps=a.steps))
        write(str(ref), np.array(r[0].audio), SR)
        print(f"Reference voice: {len(r[0].audio) / SR:.1f}s ({a.voice})")
    ref_tokens = create_voice_clone_prompt(str(ref), tokenizer=m.audio_tokenizer)
    only = set(int(x) for x in a.only.split(',')) if a.only else None
    t0, done = time.time(), 0.0
    for i, b in enumerate(blocks):
        f = cache / f'{i:03d}.npy'
        if only is not None and i not in only: continue
        if only is None and f.exists(): continue
        txt = apply_pron(a, i, b)
        r = list(m.generate(text=txt, language=a.language, ref_tokens=ref_tokens, ref_text=ref_text,
                            num_steps=a.steps, duration_s=est_seconds(txt) / speed))
        audio = np.concatenate([np.array(x.audio, dtype=np.float32) for x in r])
        np.save(f, audio); done += len(audio) / SR
        mx.clear_cache()
        print(f"[{i + 1}/{len(blocks)}] {len(audio) / SR:.1f}s  ({done:.0f}s audio in {time.time() - t0:.0f}s)", flush=True)
    print(f"cache: {cache}")


def first_sentences(text, max_words=22):
    """Reference text: whole sentences, at most ~10 s of speech."""
    out = []
    for s in re.split(r'(?<=[.!?])\s+', text):
        if out and len(' '.join(out + [s]).split()) > max_words: break
        out.append(s)
    return ' '.join(out)


def check(a):
    from mlx_audio.stt.utils import load_model
    from mlx_audio.audio_io import write
    cache = cache_dir(a)
    blocks, _ = parse(a.script)
    stt = load_model(ASR_MODEL)
    for i in (int(x) for x in a.blocks.split(',')):
        wav = cache / f'check_{i:03d}.wav'
        write(str(wav), np.load(cache / f'{i:03d}.npy'), SR)
        res = stt.generate(str(wav), language=a.asr_language)
        wav.unlink()
        print(f"--- block {i}\nSCRIPT: {blocks[i]}\nHEARD:  {res.text.strip()}\n")


def build(a):
    from mlx_audio.audio_io import write
    _, extra = plan(a, verbose=False)
    cache = cache_dir(a)
    blocks, pauses = parse(a.script)
    q = quiz_index(a, blocks)
    missing = [i for i in range(len(blocks)) if not (cache / f'{i:03d}.npy').exists()]
    if missing: sys.exit(f"Blocks not generated yet: {missing}")
    out, qstart = [], None
    for i in range(len(blocks)):
        if i == q: qstart = sum(len(x) for x in out)
        out.append(np.load(cache / f'{i:03d}.npy'))
        if i < len(pauses):
            p = pauses[i]
            if q is not None and i >= q and p >= a.think_min: p += extra
            out.append(np.zeros(int(round(p * SR)), dtype=np.float32))
    audio = np.concatenate(out)
    peak = np.abs(audio).max()
    if peak > 0.99: audio *= 0.99 / peak
    dest = Path(a.out) if a.out else Path(a.script).with_suffix('.m4a')
    wav = cache / 'podcast.wav'
    write(str(wav), audio, SR)
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', str(wav),
                    '-c:a', 'aac', '-b:a', '96k', '-ar', str(SR), str(dest)], check=True)
    wav.unlink()
    print(f"{dest}\ntotal {fmt(len(audio) / SR)}", end="")
    print(f", quiz {fmt((len(audio) - qstart) / SR)}" if qstart is not None else "")


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['plan', 'gen', 'check', 'build'])
    ap.add_argument('script')
    ap.add_argument('--target', help='total length, e.g. 18:00')
    ap.add_argument('--quiz-marker', help='text that starts the quiz block, e.g. "Das war der Stoff"')
    ap.add_argument('--quiz-target', help='quiz length, e.g. 5:00')
    ap.add_argument('--think-min', type=float, default=5.0, help='quiz pauses >= this get the extra time')
    ap.add_argument('--speed', type=float, help='fixed speed instead of computing it from --target')
    ap.add_argument('--voice', default='male, low pitch', help='OmniVoice instruct for the reference voice')
    ap.add_argument('--ref-text', help='text for the reference clip (default: first sentences of the script)')
    ap.add_argument('--language', default='german')
    ap.add_argument('--asr-language', default='de')
    ap.add_argument('--steps', type=int, default=32)
    ap.add_argument('--pron', help='pronunciation JSON')
    ap.add_argument('--cache')
    ap.add_argument('--only', help='gen: regenerate only these block indexes, e.g. 9,12')
    ap.add_argument('--blocks', help='check: block indexes to transcribe')
    ap.add_argument('--out', help='build: output .m4a (default: script name with .m4a)')
    a = ap.parse_args()
    a.pron_map = json.loads(Path(a.pron).read_text()) if a.pron else {}
    {'plan': plan, 'gen': gen, 'check': check, 'build': build}[a.cmd](a)
