# Makes output/storyboard-khmer.png. Needs originals/footage.mp4 (not in git) and the Inter font.
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
GOLD=(226,184,92); W=(255,255,255); G=(175,175,180); BG=(12,12,14)
A=lambda s:ImageFont.truetype("fonts/Anton.ttf",s)
I=lambda s,w="Medium":ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf",s)
def K(sz,w=700):
    f=ImageFont.truetype("fonts/kantumruypro.ttf",sz,layout_engine=ImageFont.Layout.RAQM); f.set_variation_by_axes([w]); return f
def fitK(q,t,sz,mx,w=700):
    while q.textlength(t,font=K(sz,w))>mx: sz-=2
    return K(sz,w)
PW,PH=540,960
def crop(im,cx,cy,w):
    h=w*16/9; W0,H0=im.size
    x=min(max(cx*W0-w/2,0),W0-w); y=min(max(cy*H0-h/2,0),H0-h)
    return im.crop((int(x),int(y),int(x+w),int(y+h))).resize((PW,PH),Image.LANCZOS)
def grade(im):
    im=ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(.88)).enhance(1.2)
    r,g,b=im.split(); r=r.point(lambda v:min(255,int(v*1.04))); b=b.point(lambda v:int(v*.93))
    im=Image.merge("RGB",(r,g,b))
    m=Image.new("L",(1,PH)); [m.putpixel((0,y),int(max(0,(y/PH-.5))*2*200)) for y in range(PH)]
    return Image.composite(Image.new("RGB",im.size,(0,0,0)),im,m.resize(im.size))
def f(t):
    os.makedirs("build",exist_ok=True); p=f"build/t{t}.jpg"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",t,"-i","originals/footage.mp4","-frames:v","1","-q:v","2",p],check=True); return Image.open(p).convert("RGB")
g1=Image.open("media/glam-mirror.png").convert("RGB"); g2=Image.open("media/glam-mural.png").convert("RGB")
P=[
 (crop(f("13.4"),.45,.45,640),"0:00 – 0:02","HOOK","REAL FOOTAGE",("រាងនេះ បានមកពីការហាត់","THIS BODY WAS BUILT"),"Hard cut in mid-rep on the bass hit.","Slow-mo, then snaps to full speed."),
 (crop(g2,.5,.5,1100),"0:02 – 0:05","THE LOOK","HIGGSFIELD (photo 2 + glam)",("មិនមែនសំណាងទេ","NOT LUCK"),"Styled hair, makeup, glowing skin.","Camera glides in, she turns to us."),
 (crop(f("1.5"),.5,.5,600),"0:05 – 0:07","CORE","REAL FOOTAGE",("សាច់ដុំពោះ","CORE"),"Elbow meets knee. Each rep lands","on the beat, whip-pan out."),
 (crop(f("11.5"),.62,.42,560),"0:07 – 0:09","ARMS","REAL FOOTAGE",("ស្មា និងដៃ","SHOULDERS + ARMS"),"Slow push-in on shoulders and arms","with gold light sweep."),
 (crop(f("8.5"),.55,.6,640),"0:09 – 0:11.5","LEGS","REAL FOOTAGE",("ជើងរឹងមាំ","STRONG LEGS"),"Full-body knee drives, three fast","cuts, speed ramp on the last one."),
 (crop(g1,.5,.5,1152),"0:11.5 – 0:14.5","THE INVITE","HIGGSFIELD (photo 1 + glam)",("ដល់វេនអ្នកហើយ","YOUR TURN"),"Styled hair, makeup, warm light.","She looks back and smiles."),
]
MW,GAP,TOP,CAP=60,40,230,215
S=Image.new("RGB",(MW*2+4*PW+3*GAP,TOP+2*(PH+CAP)+40),BG); d=ImageDraw.Draw(S)
d.text((MW,45),"STORYBOARD",font=A(92),fill=GOLD)
d.text((MW+490,62),"Personal trainer ad  ·  18 seconds  ·  vertical 9:16",font=I(36,"SemiBold"),fill=W)
d.text((MW+490,112),"Khmer first, English second  ·  Facebook, TikTok, Instagram  ·  black and gold, bass-heavy beat",font=I(30),fill=G)
def panel(i,im,time,name,src,l1,l2):
    x=MW+(i%4)*(PW+GAP); y=TOP+(i//4)*(PH+CAP)
    S.paste(im,(x,y)); d.rectangle((x,y,x+PW-1,y+PH-1),outline=(60,60,64),width=2)
    d.rectangle((x,y,x+70,y+74),fill=GOLD); d.text((x+35,y+36),str(i+1),font=A(46),fill=BG,anchor="mm")
    cy=y+PH+16
    d.text((x,cy),name,font=A(36),fill=W); d.text((x+PW,cy+10),time,font=I(26,"SemiBold"),fill=GOLD,anchor="ra")
    d.text((x,cy+54),src,font=I(22,"Bold"),fill=GOLD if src.startswith("H") else (130,200,150))
    d.text((x,cy+88),l1,font=I(27),fill=G); d.text((x,cy+122),l2,font=I(27),fill=G)
for i,(im,t,n,s,txt,l1,l2) in enumerate(P):
    im=grade(im) if i not in (1,5) else ImageEnhance.Brightness(im).enhance(1.12); q=ImageDraw.Draw(im)
    q.text((PW/2,PH-150),txt[0],font=fitK(q,txt[0],76,PW-50),fill=GOLD,anchor="ms",stroke_width=3,stroke_fill=(0,0,0))
    q.text((PW/2,PH-55),txt[1],font=A(44),fill=W,anchor="ms",stroke_width=2,stroke_fill=(0,0,0))
    panel(i,im,t,n,s,l1,l2)
e=crop(f("5.0"),.5,.5,640).filter(ImageFilter.GaussianBlur(14)); e=ImageEnhance.Brightness(e).enhance(.28); q=ImageDraw.Draw(e)
c=lambda y,t,f,col=W:q.text((PW/2,y),t,font=f,fill=col,anchor="ms")
c(215,"ហាត់ជាមួយ",K(62)); c(325,"[ឈ្មោះ / NAME]",K(62),GOLD)
q.line((150,372,390,372),fill=GOLD,width=4)
c(430,"គ្រូបង្វឹកផ្ទាល់ខ្លួន",K(42)); c(478,"1-on-1 Personal Trainer",I(28,"SemiBold")); c(522,"Elite Fitness",I(28,"SemiBold"))
q.rectangle((50,560,490,700),outline=GOLD,width=3)
c(615,"តម្លៃពិសេស សិស្សថ្មី",K(40),GOLD); c(675,"[$ __ ]  INTRO PRICE",A(36))
q.rounded_rectangle((60,735,480,825),45,fill=GOLD); c(793,"ឆាតតាម Telegram",K(38),BG)
c(880,"[@telegram / phone]",I(30))
panel(6,e,"0:14.5 – 0:18","CALL TO ACTION","TITLE CARD","Name, trainer, intro price and","Telegram. Held 3.5 sec to read.")
x=MW+3*(PW+GAP); y=TOP+PH+CAP
d.rectangle((x,y,x+PW-1,y+PH-1),outline=GOLD,width=2)
d.text((x+40,y+45),"STILL NEEDED",font=A(56),fill=GOLD)
yy=y+150
for h,b in [("Her name","in Khmer and English"),("Telegram or phone","where customers message her"),("Intro price","the number new clients pay"),("Khmer check","she reads every line once"),("Her OK","on the board and the AI edits")]:
    d.text((x+40,yy),h,font=I(34,"Bold"),fill=W); d.text((x+40,yy+46),b,font=I(28),fill=G); yy+=135
S.save("output/storyboard-khmer.png"); print(S.size)
