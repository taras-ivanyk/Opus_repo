"""Listens to the finished video like a stranger: speech recognition (Whisper small.en, Apache-2.0) writes down what it hears over the music, the script is compared word by word.
.cache/ai/bin/python tools/listen.py PROJECT [PROJECT ...]     prints every place where another word was heard, with its time. A wrong word = badly spoken, too fast or covered by music; numbers and names are normalised"""
import sys, json, re, subprocess, difflib, os, warnings
warnings.filterwarnings('ignore'); os.environ.setdefault('HF_HUB_DISABLE_PROGRESS_BARS', '1'); os.environ.setdefault('HF_HUB_DISABLE_XET', '1')
import numpy as np, torch, transformers
transformers.logging.set_verbosity_error()
from transformers import WhisperProcessor, WhisperForConditionalGeneration
torch.set_num_threads(4); N = 'openai/whisper-small.en'; pr = WhisperProcessor.from_pretrained(N); md = WhisperForConditionalGeneration.from_pretrained(N).eval()
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()


def say(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + (' ' + ONES[n % 10] if n % 10 else '')
    if n < 1000: return (ONES[n // 100] + ' hundred' + (' and ' + say(n % 100) if n % 100 else ''))
    for k, w in ((10 ** 9, 'billion'), (10 ** 6, 'million'), (1000, 'thousand')):
        if n >= k: return say(n // k) + ' ' + w + (' ' + say(n % k) if n % k else '')


def norm(s):
    s = s.lower().replace('’', "'").replace('%', ' percent').replace('°', ' degrees '); s = re.sub(r'(\d),(\d{3})', r'\1\2', s); s = re.sub(r'\b(1[1-9]|20)(\d\d)\b(?! *(metres|meters|km|kilom))', lambda m: say(int(m[1])) + ' ' + say(int(m[2])) if m[2] != '00' else say(int(m[1])) + ' hundred', s)
    s = re.sub(r'\d+', lambda m: ' ' + say(int(m[0])) + ' ', s); s = re.sub(r"[^a-z' ]", ' ', s)
    for a, b in (('meter', 'metre'), ('tons', 'tonnes'), (' and ', ' '), (' a hundred', ' one hundred'), (' a thousand', ' one thousand'), (' a million', ' one million'), (' a billion', ' one billion'), ('center', 'centre'), ('math ', 'maths '), (' km ', ' kilometres '), (' kg ', ' kilograms '), ('okay', 'ok')): s = (' ' + s + ' ').replace(a, b)
    return [w.strip("'") for w in s.split() if w.strip("'")]


def hear(f, a, b):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout; x = np.frombuffer(r, 'f4')
    with torch.no_grad(): o = md.generate(pr(x, sampling_rate=16000, return_tensors='pt').input_features, max_new_tokens=200, num_beams=2)
    return pr.batch_decode(o, skip_special_tokens=True)[0]


for P in sys.argv[1:]:
    S = json.load(open(P + '/seg.json')); f = P + '/final.mp4'; bad = 0; tot = 0; G = [[]]
    for s in S:                                              # pieces of up to 26 seconds, cut in the pauses
        if G[-1] and s['end'] - G[-1][0]['start'] > 26: G.append([])
        G[-1].append(s)
    print(os.path.basename(P.rstrip('/')))
    for g in G:
        a, b = max(0, g[0]['start'] - .15), g[-1]['end'] + .15; H = norm(hear(f, a, b)); W, T = [], []
        for s in g:
            w = norm(s['text']); W += w; T += [s['start'] + (s['end'] - s['start']) * i / max(1, len(w)) for i in range(len(w))]
        tot += len(W)
        for op, i, j, k, l in difflib.SequenceMatcher(None, W, H, autojunk=False).get_opcodes():
            if op == 'replace' and j - i == l - k and all(difflib.SequenceMatcher(None, x, y).ratio() > .85 for x, y in zip(W[i:j], H[k:l])): continue          # pedalled = pedaled
            if op != 'equal' and ''.join(W[i:j]) != ''.join(H[k:l]): bad += max(j - i, l - k); print(f"  {T[min(i, len(T) - 1)]:5.1f} s  script: {' '.join(W[i:j]) or '-'}   heard: {' '.join(H[k:l]) or '-'}")
    print(f'  {tot} words, {bad} heard differently ({100 * bad / max(1, tot):.0f} %)')
