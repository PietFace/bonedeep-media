import json, re, os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/tts/kokoro-v1.0.int8.onnx", "/home/claude/tts/voices-v1.0.bin")
V = {"pat": ("am_michael", "en-us", 1.08), "phy": ("bm_george", "en-gb", 1.08)}
SEGS = [  # id, who, text|None, pause_after, gap
    ("pat1", "pat", "Every time I squat...", 0.0, 0),
    ("crack", None, None, 0, 0.75),
    ("pat2", "pat", "Is that bad?", 0.25, 0),
    ("phy1", "phy", "Let's look inside.", 0.3, 0),
    ("phy2", "phy", "Your knee is filled with fluid. When you bend, a tiny gas bubble can pop.", 0.0, 0),
    ("pop", None, None, 0, 0.55),
    ("phy3", "phy", "Or a tendon slides over bone.", 0.3, 0),
    ("phy4", "phy", "No pain or swelling? It's harmless.", 0.25, 0),
    ("phy5", "phy", "Pain or swelling? Get it checked.", 0.35, 0),
    ("pat3", "pat", "So I can keep squatting?", 0.2, 0),
    ("phy6", "phy", "Keep squatting!", 0.6, 0),
]
sr = 24000; LEAD = 0.2
parts = [np.zeros(int(LEAD * sr), np.float32)]; t = LEAD; tl = []
for sid, who, text, pause, gap in SEGS:
    if text is None:
        tl.append({"id": sid, "who": None, "text": "", "t0": round(t, 3), "t1": round(t + 0.2, 3), "words": []})
        parts.append(np.zeros(int(gap * sr), np.float32)); t += gap; continue
    v, lang, sp = V[who]
    a, sr = k.create(text, voice=v, speed=sp, lang=lang); a = a.astype(np.float32)
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz): a = a[max(0, nz[0] - 240): nz[-1] + 480]
    dur = len(a) / sr
    words = text.split()
    wts = [len(re.sub(r"[^A-Za-z0-9']", "", w)) + 2 + (4 if w[-1] in ",.?!:" else 0) for w in words]
    tot = sum(wts); acc = 0; wl = []
    for w, wt in zip(words, wts):
        wl.append({"w": w, "t0": round(t + dur * acc / tot, 3), "t1": round(t + dur * (acc + wt) / tot, 3)}); acc += wt
    tl.append({"id": sid, "who": who, "text": text, "t0": round(t, 3), "t1": round(t + dur, 3), "words": wl})
    parts += [a, np.zeros(int(pause * sr), np.float32)]; t += dur + pause
raw = np.concatenate(parts); sf.write("vo_raw.wav", raw, sr)
json.dump({"total": round(t + 0.3, 3), "segs": tl}, open("timeline.json", "w"), indent=1)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "vo_raw.wav", "-af",
                "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=90,equalizer=f=3000:t=q:w=1:g=2",
                "-ar", "48000", "vo.wav"], check=True)
for s in tl: print(f'{s["id"]:6s} {s["t0"]:6.2f}-{s["t1"]:6.2f} {s["text"]}')
print("total", round(t + 0.3, 3))
