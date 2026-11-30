import cairo, math
W,H=1080,1920
INK=(0.08,0.07,0.09)
def outline(c,w=10): c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def fill_out(c,col,w=10): c.set_source_rgb(*col); c.fill_preserve(); outline(c,w)
def ell(c,x,y,rx,ry): c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,0,2*math.pi); c.restore()

def room(c):
    c.set_source_rgb(0.93,0.95,0.97); c.paint()
    c.rectangle(0,1350,W,570); c.set_source_rgb(0.80,0.84,0.88); c.fill()
    for i in range(0,W,120):
        c.move_to(i,1350); c.line_to(i-200,1920); c.set_source_rgba(0.6,0.65,0.7,0.5); c.set_line_width(3); c.stroke()
    for y in (1450,1580,1740):
        c.move_to(0,y); c.line_to(W,y); c.stroke()
    # poster knee
    c.rectangle(60,420,300,380); fill_out(c,(0.99,0.97,0.92),8)
    c.move_to(160,470); c.line_to(170,600); c.move_to(250,470); c.line_to(240,600)
    c.set_source_rgb(0.92,0.86,0.72); c.set_line_width(46); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ell(c,205,630,80,40); fill_out(c,(0.92,0.86,0.72),6)
    c.move_to(170,670); c.line_to(165,740); c.move_to(240,670); c.line_to(245,740)
    c.set_source_rgb(0.92,0.86,0.72); c.set_line_width(44); c.stroke()
    c.select_font_face("DejaVu Sans",0,1); c.set_font_size(42); c.set_source_rgb(*INK)
    c.move_to(108,785); c.show_text("THE KNEE")
    # treatment table
    c.rectangle(560,1180,480,90); fill_out(c,(0.30,0.55,0.75),8)
    c.rectangle(580,1270,30,200); fill_out(c,(0.5,0.5,0.55),6); c.rectangle(990,1270,30,200); fill_out(c,(0.5,0.5,0.55),6)
    # skeleton on stand (silly detail)
def guy(c,x,y,expr="hurt",arm=0.0):
    skin=(0.98,0.80,0.64); shirt=(0.10,0.62,0.72)
    # legs
    for dx,bend in ((-45,0),(45,1)):
        c.move_to(x+dx,y+330); c.line_to(x+dx+(30*bend),y+520); c.line_to(x+dx+10*bend,y+700)
        c.set_source_rgb(*INK); c.set_line_width(26); c.stroke()
        c.move_to(x+dx,y+330); c.line_to(x+dx+(30*bend),y+520); c.line_to(x+dx+10*bend,y+700)
        c.set_source_rgb(0.25,0.3,0.45); c.set_line_width(16); c.stroke()
        ell(c,x+dx+10*bend+18,y+712,40,20); fill_out(c,(0.15,0.15,0.18),6)
    # knee bandage on right leg
    c.rectangle(x+45+30-24,y+500,48,40); fill_out(c,(1,1,1),6)
    c.move_to(x+60,y+512); c.line_to(x+92,y+528); c.set_source_rgb(0.9,0.3,0.3); c.set_line_width(4); c.stroke()
    # body
    c.move_to(x-110,y+140); c.curve_to(x-130,y+260,x-110,y+360,x,y+360); c.curve_to(x+110,y+360,x+130,y+260,x+110,y+140)
    c.curve_to(x+80,y+100,x-80,y+100,x-110,y+140); c.close_path(); fill_out(c,shirt)
    # bone logo on shirt
    c.move_to(x-38,y+235); c.line_to(x+38,y+235); c.set_source_rgb(1,1,1); c.set_line_width(16); c.stroke()
    for sx in (-1,1):
        for sy in (-1,1):
            c.arc(x+sx*42,y+235+sy*9,10,0,2*math.pi); c.fill()
    # arms
    c.move_to(x-105,y+170); c.line_to(x-170,y+300); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke()
    c.move_to(x-105,y+170); c.line_to(x-170,y+300); c.set_source_rgb(*shirt); c.set_line_width(18); c.stroke()
    ell(c,x-172,y+312,24,24); fill_out(c,skin,6)
    ax=x+180; ay=y+40-120*arm
    c.move_to(x+105,y+170); c.line_to(ax,ay); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke()
    c.move_to(x+105,y+170); c.line_to(ax,ay); c.set_source_rgb(*shirt); c.set_line_width(18); c.stroke()
    ell(c,ax,ay,26,26); fill_out(c,skin,6)
    # head
    ell(c,x,y-30,150,140); fill_out(c,skin)
    # hair (messy tuft, own design)
    c.move_to(x-150,y-40); c.curve_to(x-160,y-200,x+140,y-210,x+150,y-50)
    c.curve_to(x+110,y-110,x+60,y-90,x+40,y-130); c.curve_to(x+10,y-90,x-40,y-110,x-60,y-140)
    c.curve_to(x-70,y-100,x-120,y-90,x-150,y-40); c.close_path(); fill_out(c,(0.55,0.33,0.16))
    # ears
    # eyes
    if expr=="hurt":
        for sx in (-1,1):
            c.move_to(x+sx*70-22,y-35); c.line_to(x+sx*70+22,y-20 if sx<0 else y-50)
            c.move_to(x+sx*70-22,y-20 if sx<0 else y-50); c.line_to(x+sx*70+22,y-35)
        outline(c,9)
        ell(c,x,y+60,40,24); fill_out(c,(0.45,0.1,0.12),8)
        # sweat
        c.move_to(x+150,y-90); c.curve_to(x+130,y-50,x+160,y-30,x+170,y-60); c.close_path(); fill_out(c,(0.6,0.85,1),5)
    else:
        for sx in (-1,1):
            ell(c,x+sx*60,y-30,24,30); fill_out(c,(1,1,1),7)
            ell(c,x+sx*60+6,y-24,11,14); c.set_source_rgb(*INK); c.fill()
        c.move_to(x-45,y+50); c.curve_to(x-20,y+90,x+20,y+90,x+45,y+50); outline(c,9)
    ell(c,x-95,y+20,22,14); c.set_source_rgba(1,0.5,0.5,0.45); c.fill()
    ell(c,x+95,y+20,22,14); c.fill()

def caption(c,words,hi,y=1560,size=92):
    c.select_font_face("DejaVu Sans",0,1); c.set_font_size(size)
    full=" ".join(words); ext=c.text_extents(full)
    while ext.x_advance>W-100 and size>40:
        size-=6; c.set_font_size(size); ext=c.text_extents(full)
    x=(W-ext.x_advance)/2
    for i,wd in enumerate(words):
        c.move_to(x,y); c.text_path(wd); c.set_source_rgb(*INK); c.set_line_width(18); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source_rgb(*((1,0.85,0.1) if i==hi else (1,1,1))); c.fill()
        x+=c.text_extents(wd+" ").x_advance

for name,expr,arm,words,hi in (("a","hurt",0.0,["MY","KNEE","CRACKS..."],1),("b","happy",1.0,["IS","THAT","BAD?"],2)):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
    room(c); guy(c,540,760,expr,arm); caption(c,words,hi)
    s.write_to_png(f"mascot_{name}.png")
