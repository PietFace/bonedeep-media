import cairo, math, sys
sys.path.insert(0,".")
from draw import ell, fill_out, outline, caption, INK, W, H

def person(c,x,y,shirt,pants,hair,expr,arm_up=0.0,arm_side=1,bandage=False,physio=False,flip=False,mouth=None,blink=False,bob=0.0,squat=0.0,bend=0.0,box=None,legs=None,hand=None,hand2=None,rise=0.0,fem=False,headtilt=0.0):
    skin=(0.98,0.80,0.64) if not physio else (0.93,0.74,0.58)
    c.save()
    if flip: c.translate(2*x,0); c.scale(-1,1)
    drop=200*squat-45*rise
    KNEES={}
    for dx in (-45,45):
        sg=1 if dx>0 else -1
        hip=(x+dx,y+330+drop); ank=(x+dx,y+700-32*rise)
        kn=(x+dx+sg*(90*squat),(hip[1]+ank[1])/2-10*squat)
        if legs and dx in legs:
            m=legs[dx]   # (knee dx, knee dy, ankle dx, ankle dy, hip dy)
            hip=(hip[0],hip[1]+m[4]); kn=(kn[0]+m[0],kn[1]+m[1]); ank=(ank[0]+m[2],ank[1]+m[3])
        person.legpts=getattr(person,'legpts',{}); person.legpts[dx]=(hip,kn,ank)
        KNEES[dx]=kn
        for col,lw in ((INK,26),(pants,16)):
            c.move_to(*hip); c.line_to(*kn); c.line_to(*ank)
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        ell(c,ank[0]+18-6*rise,ank[1]+12+26*rise,40-12*rise,20+6*rise); fill_out(c,(0.15,0.15,0.18) if not physio else (0.95,0.95,0.97),6)
    if bandage:
        kx,ky=KNEES[45]
        c.rectangle(kx-24,ky-20,48,40); fill_out(c,(1,1,1),6)
        c.move_to(kx-15,ky-7); c.line_to(kx+15,ky+7); c.set_source_rgb(0.9,0.3,0.3); c.set_line_width(4); c.stroke()
    person.knee=KNEES[45]
    bob=bob+drop+230*bend
    c.save(); c.translate(0,bob)
    # body
    c.move_to(x-110,y+140); c.curve_to(x-130,y+260,x-110,y+360,x,y+360); c.curve_to(x+110,y+360,x+130,y+260,x+110,y+140)
    c.curve_to(x+80,y+100,x-80,y+100,x-110,y+140); c.close_path(); fill_out(c,shirt)
    if physio:   # polo collar + name badge + stethoscope-free physio look: whistle-like badge
        c.move_to(x-45,y+118); c.line_to(x,y+165); c.line_to(x+45,y+118); fill_out(c,(1,1,1),6)
        c.rectangle(x+30,y+200,60,40); fill_out(c,(1,1,1),5)
        c.move_to(x+40,y+215); c.line_to(x+80,y+215); c.move_to(x+40,y+227); c.line_to(x+70,y+227); c.set_source_rgb(0.3,0.5,0.8); c.set_line_width(4); c.stroke()
    else:
        c.move_to(x-38,y+235); c.line_to(x+38,y+235); c.set_source_rgb(1,1,1); c.set_line_width(16); c.stroke()
        for sx in (-1,1):
            for sy in (-1,1):
                c.arc(x+sx*42,y+235+sy*9,10,0,2*math.pi); c.fill()
    if box is not None:   # both hands on a box in front of the belly (or low when bent)
        bx,by=x,y+300+40*(1-bend)
        for sx in (-1,1):
            c.move_to(x+sx*105,y+170); c.line_to(bx+sx*95,by); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke()
            c.move_to(x+sx*105,y+170); c.line_to(bx+sx*95,by); c.set_source_rgb(*shirt); c.set_line_width(18); c.stroke()
        c.rectangle(bx-110,by-20,220,150); fill_out(c,(0.82,0.62,0.38),8)
        c.move_to(bx-110,by+25); c.line_to(bx+110,by+25); c.set_source_rgb(0.62,0.44,0.24); c.set_line_width(6); c.stroke()
        c.rectangle(bx-20,by-20,40,45); c.set_source_rgba(0.95,0.85,0.6,0.9); c.fill()
        for sx in (-1,1):
            ell(c,bx+sx*95,by,24,24); fill_out(c,skin,6)
    # arms
    if box is None:
     lx,ly=(x-170,y+300) if hand2 is None else hand2
     c.move_to(x-105,y+170); c.line_to(lx,ly); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke()
     c.move_to(x-105,y+170); c.line_to(lx,ly); c.set_source_rgb(*shirt); c.set_line_width(18); c.stroke()
     ell(c,lx,ly+12,24,24); fill_out(c,skin,6)
     ax=x+180; ay=y+300-260*arm_up
     if hand is not None: ax,ay=hand
     c.move_to(x+105,y+170); c.line_to(ax,ay); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke()
     c.move_to(x+105,y+170); c.line_to(ax,ay); c.set_source_rgb(*shirt); c.set_line_width(18); c.stroke()
     ell(c,ax,ay,26,26); fill_out(c,skin,6)
    else:
     ax=ay=0
    if physio and arm_up>0.5 and box is None:   # pointing finger
        c.move_to(ax+10,ay-20); c.line_to(ax+40,ay-55); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
        c.move_to(ax+10,ay-20); c.line_to(ax+40,ay-55); c.set_source_rgb(*skin); c.set_line_width(8); c.stroke()
    if headtilt: c.translate(x,y+100); c.rotate(headtilt); c.translate(-x,-y-100)
    if fem:   # shoulder-length blond hair hanging behind the face
        c.move_to(x-150,y-60); c.curve_to(x-185,y+40,x-190,y+130,x-170,y+175)
        c.curve_to(x-120,y+190,x-60,y+150,x-40,y+90); c.line_to(x+40,y+90)
        c.curve_to(x+60,y+150,x+120,y+190,x+170,y+175); c.curve_to(x+190,y+130,x+185,y+40,x+150,y-60)
        c.close_path(); fill_out(c,hair)
    ell(c,x,y-30,150,140); fill_out(c,skin)
    if fem:   # side-parted top + sunglasses on the head, no stubble
        c.move_to(x-150,y-20); c.curve_to(x-170,y-170,x-60,y-225,x+20,y-222)
        c.curve_to(x+120,y-218,x+168,y-150,x+152,y-10)
        c.curve_to(x+130,y-90,x+90,y-125,x+40,y-140); c.curve_to(x-30,y-150,x-100,y-120,x-150,y-20)
        c.close_path(); c.save(); c.set_source_rgb(*hair); c.fill_preserve(); c.clip_preserve()
        for i in range(6):
            c.move_to(x+30,y-215); c.curve_to(x-20-i*22,y-190,x-90-i*10,y-120,x-120-i*6,y-40+i*8)
            c.set_source_rgba(0.72,0.55,0.28,0.55); c.set_line_width(4); c.stroke()
        c.restore()
        c.move_to(x-150,y-20); c.curve_to(x-170,y-170,x-60,y-225,x+20,y-222)
        c.curve_to(x+120,y-218,x+168,y-150,x+152,y-10)
        c.curve_to(x+130,y-90,x+90,y-125,x+40,y-140); c.curve_to(x-30,y-150,x-100,y-120,x-150,y-20)
        c.close_path(); outline(c,10)
        for sx in (-1,1):   # sunglasses pushed up on the head
            ell(c,x+sx*55,y-178,46,26); c.set_source_rgba(0.35,0.22,0.12,0.92); c.fill_preserve(); outline(c,7)
        c.move_to(x-12,y-182); c.curve_to(x-4,y-192,x+4,y-192,x+12,y-182); outline(c,7)
    elif physio:   # Frank-ish: sandy hair swept up and back, light stubble
        c.move_to(x-146,y-40); c.curve_to(x-160,y-150,x-90,y-215,x+10,y-228)
        c.curve_to(x+90,y-236,x+150,y-180,x+150,y-60)
        c.curve_to(x+120,y-120,x+70,y-140,x+20,y-138); c.curve_to(x-40,y-136,x-110,y-110,x-146,y-40)
        c.close_path(); c.save(); c.set_source_rgb(*hair); c.fill_preserve(); c.clip_preserve()
        for i in range(5):   # combed strands
            c.move_to(x-90+i*40,y-125); c.curve_to(x-60+i*40,y-190,x-10+i*40,y-210,x+30+i*35,y-205)
            c.set_source_rgba(0.55,0.38,0.18,0.6); c.set_line_width(4); c.stroke()
        c.restore()
        c.move_to(x-146,y-40); c.curve_to(x-160,y-150,x-90,y-215,x+10,y-228)
        c.curve_to(x+90,y-236,x+150,y-180,x+150,y-60)
        c.curve_to(x+120,y-120,x+70,y-140,x+20,y-138); c.curve_to(x-40,y-136,x-110,y-110,x-146,y-40)
        c.close_path(); outline(c,10)
        c.save(); ell(c,x,y-30,150,140); c.clip()   # stubble on the jaw
        ell(c,x,y+95,135,75); c.set_source_rgba(0.55,0.40,0.25,0.28); c.fill()
        c.restore()
    else:
        c.move_to(x-150,y-40); c.curve_to(x-160,y-200,x+140,y-210,x+150,y-50)
        c.curve_to(x+110,y-110,x+60,y-90,x+40,y-130); c.curve_to(x+10,y-90,x-40,y-110,x-60,y-140)
        c.curve_to(x-70,y-100,x-120,y-90,x-150,y-40); c.close_path(); fill_out(c,hair)
    if expr=="hurt":
        for sx in (-1,1):
            c.move_to(x+sx*70-22,y-35); c.line_to(x+sx*70+22,y-20 if sx<0 else y-50)
            c.move_to(x+sx*70-22,y-20 if sx<0 else y-50); c.line_to(x+sx*70+22,y-35)
        outline(c,9)
        ell(c,x,y+60,40,24); fill_out(c,(0.45,0.1,0.12),8)
        c.move_to(x+150,y-90); c.curve_to(x+130,y-50,x+160,y-30,x+170,y-60); c.close_path(); fill_out(c,(0.6,0.85,1),5)
    elif expr=="worried":
        for sx in (-1,1):
            if blink:
                c.move_to(x+sx*60-24,y-30); c.line_to(x+sx*60+24,y-30); outline(c,8)
            else:
                ell(c,x+sx*60,y-30,24,30); fill_out(c,(1,1,1),7)
                ell(c,x+sx*60,y-22,11,14); c.set_source_rgb(*INK); c.fill()
            c.move_to(x+sx*60-25,y-75+sx*10); c.line_to(x+sx*60+25,y-75-sx*10); outline(c,8)
        if mouth:
            ell(c,x,y+62,22+10*mouth,6+30*mouth); fill_out(c,(0.45,0.1,0.12),8)
        else:
            c.move_to(x-35,y+70); c.curve_to(x-10,y+50,x+10,y+50,x+35,y+70); outline(c,9)
    else:
        for sx in (-1,1):
            if blink:
                c.move_to(x+sx*60-24,y-28); c.curve_to(x+sx*60-10,y-18,x+sx*60+10,y-18,x+sx*60+24,y-28); outline(c,8)
            else:
                ell(c,x+sx*60,y-30,24,30); fill_out(c,(1,1,1),7)
                if physio:
                    ell(c,x+sx*60+6,y-24,14,17); c.set_source_rgb(*((0.42,0.58,0.72) if fem else (0.40,0.58,0.55))); c.fill()
                if fem:
                    for k in (-1,0,1):
                        c.move_to(x+sx*60+k*12+sx*8,y-58); c.line_to(x+sx*60+k*16+sx*12,y-70); outline(c,5)
                ell(c,x+sx*60+6,y-24,8,10) if physio else ell(c,x+sx*60+6,y-24,11,14); c.set_source_rgb(*INK); c.fill()
        if physio:   # eyebrows
            for sx in (-1,1):
                c.move_to(x+sx*60-28,y-72); c.curve_to(x+sx*60-10,y-82,x+sx*60+10,y-82,x+sx*60+28,y-74)
                c.set_source_rgb(*((0.62,0.48,0.28) if fem else (0.55,0.40,0.22))); c.set_line_width(7 if fem else 9); c.stroke()
        if mouth is None:
            c.move_to(x-50,y+45); c.curve_to(x-20,y+95,x+20,y+95,x+50,y+45); c.close_path(); fill_out(c,(0.45,0.1,0.12),8)
            c.move_to(x-40,y+52); c.line_to(x+40,y+52); c.set_source_rgb(1,1,1); c.set_line_width(10); c.stroke()
        else:
            m=mouth
            c.move_to(x-45,y+50); c.curve_to(x-20,y+60+50*m,x+20,y+60+50*m,x+45,y+50); c.close_path(); fill_out(c,(0.45,0.1,0.12),8)
    ell(c,x-95,y+20,22,14); c.set_source_rgba(1,0.5,0.5,0.45); c.fill(); ell(c,x+95,y+20,22,14); c.fill()
    c.restore()
    c.restore()

def _bone(c,x0,y0,x1,y1,w,col=(0.97,0.94,0.86)):
    import math
    for lw,cc in ((w+10,INK),(w,col)):
        c.move_to(x0,y0); c.line_to(x1,y1); c.set_source_rgb(*cc); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for (bx,by) in ((x0,y0),(x1,y1)):
        ell(c,bx,by,w*0.75,w*0.75); fill_out(c,col,5)

def skeleton(c,sx,base,sc,stand=False,hands=0.0,feet=0.0):
    from anim import rrect
    BONE=(0.97,0.94,0.86)
    c.save(); c.translate(sx,base); c.scale(sc,sc); c.translate(-sx,-1360)
    if stand:
     c.move_to(sx,base-40); c.line_to(sx,560); c.set_source_rgb(0.55,0.58,0.62); c.set_line_width(14); c.stroke()
     ell(c,sx,base-20,90,18); fill_out(c,(0.45,0.48,0.52),5)
     for dx in (-70,0,70):
        ell(c,sx+dx,base-4,12,8); fill_out(c,(0.25,0.25,0.3),3)
    if feet>0:
        for sg in (-1,1): C_glow(c,sx+sg*60,1315,90,(0.3,1.0,0.6),feet)
    if hands>0:
        for sg in (-1,1): C_glow(c,sx+sg*126,960,90,(1.0,0.85,0.3),hands)
    # legs
    for sg in (-1,1):
        _bone(c,sx+sg*42,1005,sx+sg*50,1150,24)          # femur
        _bone(c,sx+sg*50,1160,sx+sg*48,1300,20)          # tibia
        ell(c,sx+sg*50,1155,16,13); fill_out(c,BONE,4)   # kneecap
        ell(c,sx+sg*60,1315,30,11); fill_out(c,BONE,5)   # foot
    # pelvis
    c.move_to(sx-75,935); c.curve_to(sx-80,1010,sx-30,1025,sx,1010); c.curve_to(sx+30,1025,sx+80,1010,sx+75,935)
    c.curve_to(sx+40,965,sx-40,965,sx-75,935); c.close_path(); fill_out(c,BONE,6)
    # spine
    for i in range(9):
        y=930-i*34; ell(c,sx,y,14,12); fill_out(c,BONE,4)
    # ribcage
    for i in range(5):
        y=660+i*42; r=78-abs(i-1.5)*6
        c.move_to(sx,y); c.curve_to(sx-r,y-6,sx-r-4,y+30,sx-r+16,y+38)
        c.move_to(sx,y); c.curve_to(sx+r,y-6,sx+r+4,y+30,sx+r-16,y+38)
        c.set_source_rgb(*INK); c.set_line_width(17); c.stroke_preserve() if False else None
        c.set_source_rgb(*INK); c.set_line_width(17); c.stroke()
        c.move_to(sx,y); c.curve_to(sx-r,y-6,sx-r-4,y+30,sx-r+16,y+38)
        c.move_to(sx,y); c.curve_to(sx+r,y-6,sx+r+4,y+30,sx+r-16,y+38)
        c.set_source_rgb(*BONE); c.set_line_width(8); c.stroke()
    # shoulders / arms
    _bone(c,sx-95,650,sx+95,650,14)
    for sg in (-1,1):
        _bone(c,sx+sg*100,660,sx+sg*118,800,18)
        _bone(c,sx+sg*118,808,sx+sg*125,935,15)
        ell(c,sx+sg*126,960,16,22); fill_out(c,BONE,4)
    # skull
    ell(c,sx,575,50,56); fill_out(c,BONE,6)
    rrect(c,sx-30,605,60,40,12); fill_out(c,BONE,5)
    for ex in (-19,19):
        ell(c,sx+ex,572,14,16); c.set_source_rgb(*INK); c.fill()
    c.move_to(sx-5,600); c.line_to(sx,590); c.line_to(sx+5,600); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for tx_ in range(-20,25,10):
        c.move_to(sx+tx_,612); c.line_to(sx+tx_,636); c.stroke()
    c.restore()

def C_glow(c,x,y,r,col,a):
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,col[0],col[1],col[2],0.85*a); g.add_color_stop_rgba(1,col[0],col[1],col[2],0)
    c.set_source(g); c.arc(x,y,r,0,6.2832); c.fill()

def background(c):
    """practice room: wall strip, treatment table left, skeleton on a stand right"""
    BONE=(0.97,0.94,0.86)
    # baseboard + wall stripe
    c.rectangle(0,1330,W,20); c.set_source_rgb(0.72,0.77,0.82); c.fill()
    c.rectangle(0,880,W,16); c.set_source_rgb(0.86,0.90,0.94); c.fill()
    # ---- treatment table (left, against wall) ----
    tx,ty,tw=30,1180,520
    for lx in (tx+60,tx+tw-60):
        c.rectangle(lx-12,ty+40,24,190); fill_out(c,(0.62,0.66,0.70),5)
    c.rectangle(tx+40,ty+200,tw-80,22); fill_out(c,(0.62,0.66,0.70),5)
    for lx in (tx+60,tx+tw-60):
        ell(c,lx,ty+240,26,12); fill_out(c,(0.25,0.25,0.3),4)
    # padded top + headrest with face hole
    from anim import rrect
    rrect(c,tx,ty,tw,52,22); fill_out(c,(0.30,0.56,0.62),7)
    rrect(c,tx-10,ty-6,120,58,22); fill_out(c,(0.27,0.50,0.56),7)
    ell(c,tx+50,ty+20,22,10); fill_out(c,(0.18,0.35,0.40),4)
    # paper roll on top
    rrect(c,tx+150,ty-4,tw-170,16,8); c.set_source_rgb(0.98,0.98,0.97); c.fill()
    # rolled pillow
    ell(c,tx+tw-70,ty-22,56,26); fill_out(c,(0.95,0.78,0.35),6)
    skeleton(c,955,1360,0.86,stand=True)

def room(c):
    c.set_source_rgb(0.93,0.95,0.97); c.paint()
    c.rectangle(0,1350,W,570); c.set_source_rgb(0.80,0.84,0.88); c.fill()
    for i in range(0,W+400,120):
        c.move_to(i,1350); c.line_to(i-200,1920); c.set_source_rgba(0.6,0.65,0.7,0.5); c.set_line_width(3); c.stroke()
    for y in (1450,1580,1740):
        c.move_to(0,y); c.line_to(W,y); c.stroke()
    if globals().get('BG', True):
        background(c)
    if not globals().get('POSTER', True):
        return
    px,py=390,300
    c.rectangle(px,py,300,330); fill_out(c,(0.99,0.97,0.92),8)
    c.move_to(px+100,py+40); c.line_to(px+110,py+150); c.move_to(px+190,py+40); c.line_to(px+180,py+150)
    c.set_source_rgb(0.92,0.86,0.72); c.set_line_width(46); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ell(c,px+145,py+175,80,40); fill_out(c,(0.92,0.86,0.72),6)
    c.move_to(px+110,py+215); c.line_to(px+105,py+270); c.move_to(px+180,py+215); c.line_to(px+185,py+270)
    c.set_source_rgb(0.92,0.86,0.72); c.set_line_width(44); c.stroke()
    c.select_font_face("DejaVu Sans",0,1); c.set_font_size(40); c.set_source_rgb(*INK)
    c.move_to(px+52,py+315); c.show_text("THE KNEE")
PAT=dict(shirt=(0.10,0.62,0.72),pants=(0.25,0.3,0.45),hair=(0.55,0.33,0.16))
PHY=dict(shirt=(0.15,0.20,0.38),pants=(0.15,0.20,0.38),hair=(0.80,0.62,0.36))
AM=dict(shirt=(0.15,0.20,0.38),pants=(0.15,0.20,0.38),hair=(0.90,0.77,0.50),fem=True)
if __name__!="__main__":
    frames=[]
else:
  frames=[("1","hurt","happy",["MY","KNEE","CRACKS..."],1),("2","worried","happy",["LET'S","LOOK","INSIDE."],2)]
  pass
for name,pe,fe,words,hi in frames:
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
    room(c)
    c.save(); c.scale(0.75,0.75)
    person(c,400,1290,expr=pe,bandage=True,arm_up=0.9 if pe=="hurt" else 0.2,**PAT)
    person(c,1040,1260,expr=fe,physio=True,arm_up=1.0 if name=="2" else 0.3,flip=True,**PHY)
    c.restore()
    caption(c,words,hi)
    s.write_to_png(f"duo_{name}.png")
if __name__=="__main__":
  from PIL import Image
  a=Image.open('duo_1.png');b=Image.open('duo_2.png')
  im=Image.new('RGB',(2200,1920),'white');im.paste(a,(0,0));im.paste(b,(1120,0));im.resize((1100,960)).save('duo_sheet.png')
