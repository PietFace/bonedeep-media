"""Episode runner. python3 ep.py <id> voice|mix|still t out|video out"""
import sys, os
sys.path.insert(0, "/home/claude/v2/jan")
from art import *
import duokit, duomix
duo.POSTER = False
BASE = "/home/claude/v2/jan/ep"
_room = None


def room():
    global _room
    if _room is None:
        _room = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); duo.room(cairo.Context(_room))
    return _room


class E:
    def __init__(s, id_, ep):
        s.id, s.ep = id_, ep; s.D = f"{BASE}/{id_}"; TL = C.Timeline(s.D + "/timeline.json"); s.TL = TL; s.T = TL.T; s.wt = TL.wt
        o = ep.get("open", "phy1"); o = s.w(o) if not isinstance(o, float) else o
        c = s.w(ep.get("close", "pat2"))
        s.K = Duo(s.D, (o, o + .5), (c - .25, c + .25)); s.TOTAL = TL.total

    def w(s, ref):
        """'seg', 'seg:word', 'seg$' (end), optional +/-offset"""
        off = 0.0
        for sg in "+-":
            if sg in ref: ref, v = ref.split(sg); off = float(v) * (1 if sg == "+" else -1)
        if ref.endswith("$"): return s.T[ref[:-1]][1] + off
        if ":" in ref:
            a, b = ref.split(":")
            ws = [x["w"].lower().strip(",.?!:") for x in TLW(s, a)]
            assert b.lower() in ws, (s.id, ref, ws)
            return s.wt(a, b) + off
        return s.T[ref][0] + off

    def a(s, t, ref, d=.3): x = s.w(ref); return p(t, x, x + d)
    def io(s, t, r0, r1, d=.3): return s.a(t, r0, d) * (1 - s.a(t, r1, d))


def TLW(s, seg): return s.TL.W[seg]


def render_fn(e):
    K, ep = e.K, e.ep
    def r(t):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        k = K.k(t)
        c.save()
        z = 1 + .20 * (1 - eo(p(t, 0, .45))) + .05 * math.exp(-max(0, t - .1) * 6)        # punch-in opening
        z += .035 * (1 - k) * math.sin(min(1, t / 3) * 1.5)
        sh = 16 * math.exp(-t * 7) * math.sin(t * 70)
        for ref, amp in ep.get("shakes", []):
            dt = t - e.w(ref)
            if dt >= 0: sh += amp * math.exp(-dt * 7) * math.sin(dt * 75)
        c.translate(540 + sh, 1150); c.scale(z, z); c.translate(-540, -1150)
        c.set_source_surface(room(), 0, 0); c.paint()
        if "prop" in ep: ep["prop"](c, t, e, k)
        kw = dict(expr="happy", anchor=(0, -330), arm_up=.15); kw.update(ep["pat"](t, e))
        tl = .16 * (1 - p(t, e.w('phy1$'), e.w('phy1$') + .4)) if ep.get('tiltpat') else 0
        K.characters(c, t, k, dict(kw, headtilt=tl))
        if "over" in ep: ep["over"](c, t, e, k)
        c.restore()
        def cont(cc, tt, cx, cy, sc):
            cc.save(); cc.translate(cx, cy + 45); ep["content"](cc, tt, e); cc.restore()
        tint = ep["tint"](t, e) if "tint" in ep else (0, 0, 0)
        K.monitor(c, t, k, cont, tint)
        if k > .5:
            for ref, text, col, end in ep.get("stamps", []): C.stamp(c, t, e.w(ref), text, e.w(end), y=374, col=col)
        l1, l2, hl, hi = ep["hook"]
        he = e.w(ep['hook_end']) if 'hook_end' in ep else K.TX0
        if t < he + .1:
            fa = 1 - p(t, he - .1, he + .1); s0 = .86 + .14 * eo(p(t, 0, .22))
            def hk():
                c.translate(540, 440); c.scale(s0, s0); c.translate(-540, -440)
                caption(c, l1.split(), hi if hl == 1 else -1, y=400, size=112); caption(c, l2.split(), hi if hl == 2 else -1, y=530, size=124)
            fade(c, fa, hk)
        if t > K.TB1 - .1:
            for ref, text, col, end in ep.get("end", []):
                C.slam_word(c, text, t, e.w(ref), col, 118, 420, hold=e.w(end) - e.w(ref) if end else 9, rot=0)
            u = p(t, e.TOTAL - 1.9, e.TOTAL - 1.7)
            if u > 0:
                w = 560; rrect(c, 540 - w / 2, 520, w, 84, 42); A.rgba(c, (1, .2, .3), u); c.fill(); TXT(c, "+ FOLLOW FOR MORE", 540, 577, 44, WHITE, u, shadow=False)
        K.captions(c, t, k)
        return surf
    return r


def main(id_, argv):
    from eps import EPS
    ep = EPS[id_]; D = f"{BASE}/{id_}"; os.makedirs(D, exist_ok=True)
    if argv[0] == "voice":
        duokit.make_voice([(s, "pat" if s.startswith("pat") else "phy", tx, pa, g) for s, tx, pa, g in ep["segs"]], D); return
    e = E(id_, ep)
    if argv[0] == "mix":
        T = e.T; G_, Em_, WN = duomix.G, duomix.Em, duomix.WARN
        moods = {"G": (G_, "light"), "E": (Em_, "tense"), "W": (WN, "tense"), "U": (G_, "up")}
        secs = [(0 if i == 0 else e.w(r), *moods[m]) for i, (r, m) in enumerate(ep["music"])]
        ev = [(0.0, "thud", .9), (0.0, "whoosh", .7, .6), (e.K.TX0, "whoosh", .6, .7), (e.K.TB0, "whoosh", .4, .6)]
        for r, *x in ep.get("sfx", []): ev.append((e.w(r), *x))
        ev += [(e.w(r), "thud", .45) for r, *_ in ep.get("stamps", [])] + [(e.w(r), "thud", .6) for r, *_ in ep.get("end", [])] + [(e.TOTAL - 1.9, "pop", .3)]
        C.make_mix(e.TL, D, dict(bpm=112, seed=ep["seed"], arp_step=1, sections=secs, drops=[], sfx=ev)); return
    r = render_fn(e)
    if argv[0] == "still": r(float(argv[1])).write_to_png(argv[2]); return
    if argv[0] == "sheet":
        import numpy as np
        ts = [float(x) for x in argv[2:]]; out = np.zeros((640, 360 * len(ts), 3), np.uint8)
        for i, t in enumerate(ts):
            f = np.ndarray((H, W, 4), np.uint8, r(t).get_data())[..., :3]; out[:, i * 360:(i + 1) * 360] = C.cv2.resize(f, (360, 640), interpolation=C.cv2.INTER_AREA)
        C.cv2.imwrite(argv[1], out); return
    N = int(e.TOTAL * 30); tmp = D + "/v.mp4"
    pr = C.subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", D + "/mix.wav", "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart", argv[1]], stdin=C.subprocess.PIPE)
    for i in range(N): pr.stdin.write(r(i / 30).get_data())
    pr.stdin.close(); assert pr.wait() == 0; print("built", argv[1], round(e.TOTAL, 1), flush=True)


if __name__ == "__main__": main(sys.argv[1], sys.argv[2:])
