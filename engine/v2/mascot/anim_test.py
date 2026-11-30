import sys, math, numpy as np, cairo, subprocess, soundfile as sf
sys.path.insert(0,"."); import duo
from draw import caption, W, H
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/tts/kokoro-v1.0.int8.onnx","/home/claude/tts/voices-v1.0.bin")
SR=24000
lines=[(0.3,"pat","My knee cracks every time I squat... Is that bad?","am_michael","en-us"),
       (None,"phy","Let's look inside.","bm_george","en-gb")]
audio=np.zeros(int(SR*7)); segs=[]; t=0.3
for t0,who,text,voice,lang in lines:
    if t0 is None: t0=t+0.35
    a,sr=k.create(text,voice=voice,speed=1.05,lang=lang)
    i=int(t0*SR); audio[i:i+len(a)]+=a; segs.append((who,t0,t0+len(a)/SR,text)); t=t0+len(a)/SR
crack,csr=sf.read("/home/claude/bonedeep-media/engine/sfx/sfx_crack_rec.wav")
if crack.ndim>1: crack=crack.mean(1)
import scipy.signal as ss
crack=ss.resample(crack,int(len(crack)*SR/csr))
ci=int((segs[0][1]+0.55)*SR); audio[ci:ci+len(crack)]+=0.8*crack[:len(audio)-ci]
TOTAL=segs[-1][2]+1.0; audio=audio[:int(TOTAL*SR)]
sf.write("test_audio.wav",audio/max(1e-6,abs(audio).max())*0.9,SR)
env=np.abs(audio); win=int(SR/30)
def mouth_at(t,who):
    for w,a,b,_ in segs:
        if w==who and a<=t<=b:
            i=int(t*SR); v=env[i:i+win].mean()*9
            return min(1.0,v)
    return None
def blink(t,ph): return ((t+ph)%3.1)<0.12
FPS=30
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","test_audio.wav",
                    "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-shortest","anim_test.mp4"],stdin=subprocess.PIPE)
crack_t=segs[0][1]+0.55
for f in range(int(TOTAL*FPS)):
    t=f/FPS
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    shake=8*math.exp(-(t-crack_t)*10)*math.sin(t*90) if t>crack_t else 0
    c.translate(shake,0)
    duo.room(c)
    c.save(); c.scale(0.75,0.75)
    pm=mouth_at(t,"pat"); fm=mouth_at(t,"phy")
    pexpr="hurt" if crack_t<t<crack_t+0.6 else "worried"
    duo.person(c,400,1290,expr=pexpr,bandage=True,arm_up=0.15+0.1*math.sin(t*3),mouth=pm,blink=blink(t,0),bob=6*math.sin(t*2*math.pi*0.9),**duo.PAT)
    talk=segs[1][1]-0.2<t
    duo.person(c,1040,1260,expr="happy",physio=True,arm_up=min(1.0,max(0.3,(t-segs[1][1]+0.2)*3)) if talk else 0.3,flip=True,
               mouth=fm if fm is not None else (0.0 if not talk else 0.0),blink=blink(t,1.4),bob=5*math.sin(t*2*math.pi*0.8+1),**duo.PHY)
    c.restore()
    # captions per segment, word highlight by time share
    for w,a,b,text in segs:
        if a-0.1<=t<=b+0.3:
            words=text.upper().split()
            chunks=[words[:3],words[3:6],words[6:]] if len(words)>4 else [words]
            chunks=[ch for ch in chunks if ch]
            frac=min(0.999,max(0,(t-a)/(b-a))); n=len(words); wi=int(frac*n)
            acc=0
            for ch in chunks:
                if acc<=wi<acc+len(ch) or (wi>=n and ch is chunks[-1]):
                    caption(c,ch,min(wi-acc,len(ch)-1)); break
                acc+=len(ch)
    if t>crack_t and t<crack_t+0.5:
        c.select_font_face("DejaVu Sans",0,1); sz=170*(1+0.3*math.exp(-(t-crack_t)*8)); c.set_font_size(sz)
        e=c.text_extents("CRACK!"); c.move_to(W/2-e.x_advance/2,420); c.text_path("CRACK!")
        c.set_source_rgb(0.08,0.07,0.09); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(1,0.3,0.25); c.fill()
    p.stdin.write(s.get_data())
p.stdin.close(); p.wait(); print(TOTAL, segs)
