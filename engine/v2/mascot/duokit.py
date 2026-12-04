"""Shared engine for the patient + physio ('duo') Shorts.
A film module provides: D (dir), monitor_content(ctx, t, st, cx, cy) drawing the inside view centred at (cx, cy),
and optional hooks; then calls make_render(cfg)."""
import sys, math, json, re, os, subprocess
sys.path.insert(0, "/home/claude/v2"); sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/v2/mascot")
import numpy as np, soundfile as sf, cairo
import common as C
from common import W, H, kf, ss, mix, p, eo, eio, clamp, YEL, RED, WHITE, GREY, CYAN, GREEN, d2r
import anim2 as A
import duo
from draw import caption, INK
from anim import rrect

VOICES = {"pat": ("am_michael", "en-us", 1.08), "phy": ("bm_george", "en-gb", 1.08)}


def make_voice(segs, outdir, lead=0.2):
    from kokoro_onnx import Kokoro
    k = Kokoro("/home/claude/tts/kokoro-v1.0.int8.onnx", "/home/claude/tts/voices-v1.0.bin")
    sr = 24000; parts = [np.zeros(int(lead * sr), np.float32)]; t = lead; tl = []
    for sid, who, text, pause, gap in segs:
        if text is None:
            tl.append({"id": sid, "who": None, "text": "", "t0": round(t, 3), "t1": round(t + 0.2, 3), "words": []})
            parts.append(np.zeros(int(gap * sr), np.float32)); t += gap; continue
        v, lang, sp = VOICES[who]
        a, sr = k.create(text, voice=v, speed=sp, lang=lang); a = a.astype(np.float32)
        nz = np.where(np.abs(a) > 0.01)[0]
        if len(nz): a = a[max(0, nz[0] - 240): nz[-1] + 480]
        dur = len(a) / sr; words = text.split()
        wts = [len(re.sub(r"[^A-Za-z0-9']", "", w)) + 2 + (4 if w[-1] in ",.?!:" else 0) for w in words]
        tot = sum(wts); acc = 0; wl = []
        for w, wt in zip(words, wts):
            wl.append({"w": w, "t0": round(t + dur * acc / tot, 3), "t1": round(t + dur * (acc + wt) / tot, 3)}); acc += wt
        tl.append({"id": sid, "who": who, "text": text, "t0": round(t, 3), "t1": round(t + dur, 3), "words": wl})
        parts += [a, np.zeros(int(pause * sr), np.float32)]; t += dur + pause
    sf.write(os.path.join(outdir, "vo_raw.wav"), np.concatenate(parts), sr)
    json.dump({"total": round(t + 0.3, 3), "segs": tl}, open(os.path.join(outdir, "timeline.json"), "w"), indent=1)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(outdir, "vo_raw.wav"), "-af",
                    "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=90,equalizer=f=3000:t=q:w=1:g=2",
                    "-ar", "48000", os.path.join(outdir, "vo.wav")], check=True)
    for s in tl: print(f'{s["id"]:6s} {s["t0"]:6.2f}-{s["t1"]:6.2f} {s["text"]}')
    print("total", round(t + 0.3, 3))


class Duo:
    LA = {"pat": (330, 1700, 1.05), "phy": (830, 1700, 1.05)}
    LB = {"pat": (215, 1890, 0.58), "phy": (865, 1890, 0.64)}
    PANEL = (60, 270, 960, 800)

    def __init__(self, D, tx, tb):
        self.D = D
        self.TL = C.Timeline(D + "/timeline.json"); self.T = self.TL.T; self.TOTAL = self.TL.total
        self.TX0, self.TX1 = tx; self.TB0, self.TB1 = tb
        vo, self.vsr = sf.read(D + "/vo_raw.wav")
        self.ENV = np.abs(vo if vo.ndim == 1 else vo.mean(1))
        self.PK = (330, 1400)

    def wt(self, s, w): return self.TL.wt(s, w)

    def mouth(self, t, who):
        for s in self.TL.segs:
            if s.get("who") == who and s["t0"] <= t <= s["t1"]:
                i = int(t * self.vsr); return min(1.0, self.ENV[i:i + self.vsr // 30].mean() * 9)
        return None

    def speaking(self, t, who):
        return any(s.get("who") == who and s["t0"] - 0.05 <= t <= s["t1"] + 0.1 for s in self.TL.segs)

    def k(self, t):
        return eio(p(t, self.TX0, self.TX1)) * (1 - eio(p(t, self.TB0, self.TB1)))

    def pos(self, who, k):
        a, b = self.LA[who], self.LB[who]
        return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))

    def monitor(self, ctx, t, k, content, tint=(0, 0, 0)):
        """tint: (green, red, night) amounts"""
        if k <= 0: return
        x, y, w, h = self.PANEL; cx, cy = x + w / 2, y + h / 2
        grn, red, night = tint
        ctx.save()
        sc = 0.2 + 0.8 * eo(k)
        ctx.translate(self.PK[0] + (cx - self.PK[0]) * eo(k), self.PK[1] + (cy - self.PK[1]) * eo(k)); ctx.scale(sc, sc); ctx.translate(-cx, -cy)
        rrect(ctx, x - 14, y - 14, w + 28, h + 28, 46); A.rgba(ctx, (0.12, 0.14, 0.18)); ctx.fill()
        rrect(ctx, x, y, w, h, 36); ctx.save(); ctx.clip()
        g = cairo.LinearGradient(0, y, 0, y + h)
        top = mix(mix(mix((0.06, 0.09, 0.16), (0.04, 0.16, 0.12), grn), (0.18, 0.05, 0.06), red), (0.05, 0.04, 0.14), night)
        g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, 0.02, 0.03, 0.06)
        ctx.set_source(g); ctx.paint()
        content(ctx, t, cx, cy, sc)
        ctx.restore()
        rrect(ctx, x, y, w, h, 36); A.rgba(ctx, mix(mix(CYAN, GREEN, grn), RED, red), 0.8); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()

    def characters(self, ctx, t, k, pat_kw, phy_point=None):
        px, pf, psc = self.pos("pat", k)
        ctx.save(); ctx.translate(px, pf); ctx.scale(psc, psc)
        kw = dict(pat_kw)
        knee = kw.pop("anchor", (0, -320))
        duo.person(ctx, 0, -712, mouth=self.mouth(t, "pat"), blink=((t % 3.3) < 0.12),
                   bob=4 * math.sin(t * 2 * math.pi * 0.9), **kw, **duo.PAT)
        self.PK = ctx.user_to_device(*(duo.person.knee if knee == "knee" else knee))
        ctx.restore()
        fx, ff, fsc = self.pos("phy", k)
        talking = self.speaking(t, "phy")
        point = phy_point if phy_point is not None else (1.0 if (talking and self.TX0 - 0.3 < t < self.TB0) else 0.3)
        ctx.save(); ctx.translate(fx, ff); ctx.scale(fsc, fsc)
        duo.person(ctx, 0, -712, expr="happy", physio=True, flip=True, arm_up=point,
                   mouth=self.mouth(t, "phy") if talking else 0.0, blink=(((t + 1.4) % 3.3) < 0.12),
                   bob=4 * math.sin(t * 2 * math.pi * 0.8 + 1), **getattr(self, "PHYSTYLE", duo.PHY))
        ctx.restore()

    def captions(self, ctx, t, k):
        cy = 1180 if 0.5 < k else 1520
        for s in self.TL.segs:
            if not s["words"] or not (s["t0"] - 0.05 <= t <= s["t1"] + 0.25): continue
            ws = s["words"]
            wi = max([i for i, w_ in enumerate(ws) if w_["t0"] <= t] or [0])
            chunk = ws[(wi // 4) * 4:(wi // 4) * 4 + 4]
            caption(ctx, [w_["w"].upper() for w_ in chunk], wi % 4, y=cy, size=92)

    def claim(self, ctx, t, line1, line2, hi=1):
        if t < self.TX0 - 0.2:
            caption(ctx, line1, -1, y=420, size=100)
            caption(ctx, line2, hi, y=540, size=110)


NLV = {"phy": ("/home/claude/nlvoices/voice-nl-rdh-medium/nl-rdh-medium", 0, 1.0),
       "pat": ("/home/claude/nlvoices/voice-nl-rdh-medium/nl-rdh-medium", 4, 0.95)}


def _piper(text, model, semis, length):
    import tempfile
    from scipy.signal import resample_poly
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["python3", "-m", "piper", "-m", model + ".onnx", "-c", model + ".onnx.json", "-f", tmp,
                    "--length-scale", str(length)], input=text.encode(), check=True, capture_output=True)
    if semis:
        r = 2 ** (semis / 12); tmp2 = tmp + "p.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", f"asetrate=22050*{r},atempo={1/r},aresample=22050", tmp2], check=True)
        tmp = tmp2
    a, sr = sf.read(tmp)
    if a.ndim > 1: a = a.mean(1)
    return resample_poly(a, 24000, sr).astype(np.float32)


def make_voice_nl(segs, outdir, lead=0.2):
    """like make_voice, Dutch via Piper. text may be (spoken, shown)."""
    sr = 24000; parts = [np.zeros(int(lead * sr), np.float32)]; t = lead; tl = []
    for sid, who, text, pause, gap in segs:
        if text is None:
            tl.append({"id": sid, "who": None, "text": "", "t0": round(t, 3), "t1": round(t + 0.2, 3), "words": []})
            parts.append(np.zeros(int(gap * sr), np.float32)); t += gap; continue
        spoken, shown = text if isinstance(text, tuple) else (text, text)
        model, semis, length = NLV[who]
        a = _piper(spoken, model, semis, length)
        nz = np.where(np.abs(a) > 0.01)[0]
        if len(nz): a = a[max(0, nz[0] - 240): nz[-1] + 480]
        dur = len(a) / sr; words = shown.split()
        wts = [len(re.sub(r"[^\w']", "", w)) + 2 + (4 if w[-1] in ",.?!:" else 0) for w in words]
        tot = sum(wts); acc = 0; wl = []
        for w, wt in zip(words, wts):
            wl.append({"w": w, "t0": round(t + dur * acc / tot, 3), "t1": round(t + dur * (acc + wt) / tot, 3)}); acc += wt
        tl.append({"id": sid, "who": who, "text": shown, "t0": round(t, 3), "t1": round(t + dur, 3), "words": wl})
        parts += [a, np.zeros(int(pause * sr), np.float32)]; t += dur + pause
    sf.write(os.path.join(outdir, "vo_raw.wav"), np.concatenate(parts), sr)
    json.dump({"total": round(t + 0.3, 3), "segs": tl}, open(os.path.join(outdir, "timeline.json"), "w"), indent=1)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(outdir, "vo_raw.wav"), "-af",
                    "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=90,equalizer=f=3000:t=q:w=1:g=2",
                    "-ar", "48000", os.path.join(outdir, "vo.wav")], check=True)
    for s in tl: print(f'{s["id"]:6s} {s["t0"]:6.2f}-{s["t1"]:6.2f} {s["text"]}')
    print("total", round(t + 0.3, 3))
