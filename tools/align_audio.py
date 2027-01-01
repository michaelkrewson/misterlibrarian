#!/usr/bin/env python3
"""Work out when each word of a chapter is spoken in its recording, so the player can light it.

A forced aligner, not a transcriber: it takes OUR words as given and finds where each one sits in the sound (the wav2vec2
speech model, Apache-2.0, run by ONNX Runtime, MIT; free, offline). One small file per chapter: timings/<lang>/<slug>.json.
A word it isn't sure of is flagged, and the player lights the whole verse instead. A chapter whose recording no longer
matches the page is skipped (and any old timing file for it removed). English only so far: Spanish needs its own model.

    ~/.cache/mt-align/venv/bin/python tools/align_audio.py genesis-1 john-1
    ~/.cache/mt-align/venv/bin/python tools/align_audio.py --all --limit 100     # the next 100 recorded chapters with none

Set up once: brew install ffmpeg; python3 -m venv ~/.cache/mt-align/venv; that venv's pip install onnxruntime numpy; and
model.onnx + vocab.json from https://huggingface.co/Xenova/wav2vec2-base-960h in ~/.cache/mt-align/w2v/.
Heavy: run it under the Mac lock. A chapter recorded again needs its timings made again (--force); until then the player
notices the length changed and leaves the highlight off.
"""
import argparse, html, json, os, re, subprocess, sys, tempfile, unicodedata, urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import narrate  # noqa: E402  (only its page-reading functions; nothing is recorded)

MODEL = os.path.expanduser("~/.cache/mt-align/w2v")
RATE, STRIDE, FRAME = 16000, 320, 0.02     # the model gives one reading every 320 samples (20 ms)
CORE, SIDE = 1000, 100                     # frames: it hears 20 s at a time, with 2 s of context on each side
SURE = 0.50             # a word scoring under this is flagged as unsure
POOR = 0.20             # a word scoring under this wasn't really there
MAX_POOR = 0.06         # more than this share of poor words, or
MAX_GAP = 6             # this many in a row, means the text changed since the recording
MIN_VERSE = 0.70        # below this share of sure words a verse is lit whole
MAX_EXTRA = 10          # this many letters in a row that none of ours account for: speech the page no longer has

# Wording changed on 2026-12-27, after these were recorded; skipped until recorded again (then take them off this list).
STALE = {"en": set("""esther-3 esther-4 esther-5 esther-6 esther-7 esther-8 esther-9 exodus-4 2-kings-15 1-corinthians-2 acts-14
    habakkuk-2 isaiah-14 isaiah-25 isaiah-51 isaiah-54 jeremiah-10 jeremiah-32 jeremiah-33 malachi-3 malachi-4 psalms-24
    psalms-59 psalms-80 zechariah-9 zechariah-12 romans-16""".split())}

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()
TOKEN = re.compile(r"[^\s—–]+")      # the player splits words the same way
REAL = re.compile("[0-9A-Za-z\u00c0-\u024f]")


def words_of(text):
    return [t for t in TOKEN.findall(text) if REAL.search(t)]      # a lone Hebrew stanza letter (Psalm 119) isn't one


def said(word):
    """A word as the model spells it: capital letters and apostrophes, numbers written out."""
    w = "".join(c for c in unicodedata.normalize("NFKD", word) if not unicodedata.combining(c)).replace("\u2019", "'")

    def spell(n):
        if n < 20:
            return ONES[n]
        if n < 100:
            return TENS[n // 10 - 2] + (ONES[n % 10] if n % 10 else "")
        for size, name in ((1000000, "million"), (1000, "thousand"), (100, "hundred")):
            if n >= size:
                return spell(n // size) + name + (spell(n % size) if n % size else "")

    def number(m):
        return spell(int(m.group().replace(",", "")))
    w = re.sub(r"\d[\d,]*", number, w)
    return re.sub(r"[^A-Z']", "", w.upper()).strip("'")


def fingerprint(words):
    """FNV-1a over the words; audio-reader.js computes the same to know the page's verse hasn't changed."""
    h = 0x811C9DC5
    b = " ".join(words).encode("utf-16-le")
    for i in range(0, len(b), 2):
        h = ((h ^ (b[i] | b[i + 1] << 8)) * 0x01000193) & 0xFFFFFFFF
    return format(h, "08x")


def verses_of(path, lang):
    """[(element id, words)] in page order, plus the spoken heading's words."""
    got = narrate.chapter(path, lang)
    if not got:
        return None
    head, spoken = got
    page = open(path, encoding="utf-8").read()
    out, texts = [], []
    for vid, raw in re.findall(r'id="(v(?:\d+-)?\d+)"[^>]*>.*?<div class="%s">(.*?)</div>' % narrate.VERSE_CLASS[lang], page, re.S):
        raw = re.sub(r'<a class="notelink".*?</a>', "", raw, flags=re.S)
        t = re.sub(r"\s+", " ", html.unescape(narrate.TAG.sub("", raw))).strip()
        if t:
            texts.append(t)
            out.append((vid, words_of(t)))
    if texts != spoken:
        raise RuntimeError("the verses read from the page differ from narrate.py's")
    return words_of(head), out


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]}: {r.stderr[-300:]}")
    return r


def fetch(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": narrate.UA})
    data = narrate.call(req)
    open(dest, "wb").write(data)


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)


def hear(wav):
    """Log-probabilities of each letter, every 20 ms, for the whole recording."""
    import numpy as np
    import onnxruntime as ort
    path = os.path.join(MODEL, "model.onnx")
    if not os.path.exists(path):
        sys.exit(f"Missing model {path} (see the top of this file).")
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    x = (x - x.mean()) / (x.std() + 1e-7)
    opt = ort.SessionOptions()
    opt.intra_op_num_threads = 4
    model = ort.InferenceSession(path, opt, providers=["CPUExecutionProvider"])
    name, total, out = model.get_inputs()[0].name, len(x) // STRIDE, []
    for at in range(0, total, CORE):
        a, b = max(0, at - SIDE), min(total, at + CORE + SIDE)
        piece = x[a * STRIDE:b * STRIDE + 400]
        y = model.run(None, {name: piece[None, :]})[0][0][at - a:at - a + min(CORE, total - at)]
        out.append(y)
    y = np.concatenate(out)
    y = y - y.max(axis=1, keepdims=True)
    return y - np.log(np.exp(y).sum(axis=1, keepdims=True))


def place(logp, words):
    """[(start second, end second, score 0..1)] for each word: the best path of our letters through the recording."""
    import numpy as np
    vocab = json.load(open(os.path.join(MODEL, "vocab.json")))
    letters, owner = [], []
    for i, word in enumerate(words):
        if letters:
            letters.append(vocab["|"]); owner.append(None)
        for c in said(word):
            letters.append(vocab[c]); owner.append(i)
    # States: gap, letter, gap, letter, ..., gap. A path stays, steps on, or skips a gap between two different letters.
    n, T = 2 * len(letters) + 1, len(logp)
    label = np.zeros(n, dtype=np.int64)
    label[1::2] = letters
    can_skip = np.zeros(n, dtype=bool)
    can_skip[3::2] = label[3::2] != label[1:-2:2]
    score = np.full(n, -np.inf, dtype=np.float32)
    score[0], score[1] = logp[0, 0], logp[0, label[1]]
    back = np.zeros((T, n), dtype=np.int8)
    step, skip = np.empty(n, np.float32), np.empty(n, np.float32)
    for t in range(1, T):
        step[0] = -np.inf; step[1:] = score[:-1]
        skip[:2] = -np.inf; skip[2:] = score[:-2]
        skip[~can_skip] = -np.inf
        best = np.maximum(np.maximum(score, step), skip)
        back[t] = np.where(best == score, 0, np.where(best == step, 1, 2))
        score = best + logp[t][label]
    s = n - 1 if score[n - 1] >= score[n - 2] else n - 2
    if not np.isfinite(score[s]):
        raise Mismatch("the text doesn't fit in the recording")
    first, last, peak = [None] * len(letters), [None] * len(letters), [0.0] * len(letters)
    used = {}                  # frame -> the letter of ours that sits there
    for t in range(T - 1, -1, -1):
        if s % 2:
            k = s // 2
            first[k] = t
            last[k] = t if last[k] is None else last[k]
            peak[k] = max(peak[k], float(np.exp(logp[t, letters[k]])))
            used[t] = letters[k]
        s -= int(back[t, s])
    out = [None] * len(words)
    for k, i in enumerate(owner):
        if i is not None:
            if out[i] is None:
                out[i] = [first[k] * FRAME, 0.0, []]
            out[i][1] = (last[k] + 1) * FRAME
            out[i][2].append(peak[k])
    return [None if w is None else (w[0], w[1], sum(w[2]) / len(w[2])) for w in out], unexplained(logp, used)


def unexplained(logp, used):
    """The longest run of letters heard in the recording that no letter of ours sits near, and when it starts."""
    heard, prev, run, worst = logp.argmax(axis=1), 0, [], (0, 0.0)
    for t, c in enumerate(heard):
        if c != prev and c > 4:      # a new letter (0-4 are the blank, the model's markers and the word gap)
            near = any(used.get(u) == c for u in range(t - 6, t + 7))
            run = [] if near else run + [t]
            if len(run) > worst[0]:
                worst = (len(run), run[0] * FRAME)
        prev = c
    return worst


def judge(placed, skip, extra):
    """How many words didn't fit; raises Mismatch when the recording can't be of this text."""
    body = placed[skip:]
    poor = gap = longest = 0
    for w in body:
        bad = w is None or w[2] < POOR
        poor += bad
        gap = gap + 1 if bad else 0
        longest = max(longest, gap)
    if poor / len(body) > MAX_POOR or longest >= MAX_GAP:
        raise Mismatch(f"{poor / len(body):.0%} of the words don't fit, longest run {longest}")
    if extra[0] >= MAX_EXTRA:
        raise Mismatch(f"speech around {extra[1]:.0f} s that the page doesn't have")
    return poor


def align(slug, lang, work):
    if lang != "en":
        raise RuntimeError("no model for this language yet")
    path = os.path.join(HERE, slug + ".html")
    got = verses_of(path, lang)
    if not got:
        raise RuntimeError("not a chapter page")
    if slug in STALE.get(lang, ()):
        raise Mismatch("wording changed since it was recorded")
    head, verses = got
    mp3 = os.path.join(work, slug + ".mp3")
    fetch(f"https://micwyn.com/narration/{lang}/{slug}.mp3", mp3)
    dur = duration(mp3)
    wav = os.path.join(work, slug + ".wav")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(RATE), wav])

    ours = head + [w for _, ws in verses for w in ws]
    placed, extra = place(hear(wav), ours)
    poor = judge(placed, len(head), extra)

    sure = [w is not None and w[2] >= SURE for w in placed]
    start, prev = [], 0.0
    for w in placed:
        prev = w[0] if w else prev
        start.append(prev)

    out, k = {}, len(head)
    for vid, ws in verses:
        n = len(ws)
        whole = sum(sure[k:k + n]) / n < MIN_VERSE
        # Negative = not sure: the player lights the whole verse from that moment.
        out[vid] = {"h": fingerprint(ws), "w": [(-1 if whole or not sure[i] else 1) * max(1, round(start[i] * 100)) for i in range(k, k + n)]}
        k += n
    words = len(ours) - len(head)
    doc = {"v": 1, "dur": round(dur, 2), "bytes": os.path.getsize(mp3), "verses": out}
    dest = os.path.join(HERE, "timings", lang, slug + ".json")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    json.dump(doc, open(dest, "w", encoding="utf-8"), separators=(",", ":"))
    unsure = sum(w < 0 for v in out.values() for w in v["w"])
    return f"{words} words, {poor} poor, {unsure} unsure, unexplained run {extra[0]}, {dur:.0f} s of audio, {os.path.getsize(dest) / 1024:.1f} KB"


class Mismatch(RuntimeError):
    pass


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--lang", choices=["en", "es"], default="en")
    ap.add_argument("--all", action="store_true", help="every recorded chapter that has no timing file")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--force", action="store_true", help="make timings again where they exist")
    ap.add_argument("--keep", help="keep the downloaded audio and Whisper output in this folder (for checking)")
    a = ap.parse_args()
    slugs = a.slugs or (narrate.load_manifest().get(a.lang, []) if a.all else [])
    if not a.force:
        slugs = [s for s in slugs if not os.path.exists(os.path.join(HERE, "timings", a.lang, s + ".json"))]
    if a.limit:
        slugs = slugs[:a.limit]
    failed = 0
    for slug in slugs:
        with tempfile.TemporaryDirectory() as td:
            work = a.keep or td
            os.makedirs(work, exist_ok=True)
            try:
                print(f"{slug}: {align(slug, a.lang, work)}", flush=True)
            except Mismatch as e:
                old = os.path.join(HERE, "timings", a.lang, slug + ".json")
                if os.path.exists(old):
                    os.remove(old)
                print(f"{slug}: SKIPPED, recording and page differ ({e})", flush=True)
            except Exception as e:      # one bad chapter never stops the run
                failed += 1
                print(f"{slug}: FAILED, {e}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
