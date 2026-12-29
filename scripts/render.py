# Adds titles, end card and music. Usage: python3 scripts/render.py [output.mp4] (run cut.sh first)
import subprocess,sys
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from PIL import Image, ImageDraw, ImageFont
NAME=""; CONTACT=""; PRICE=""          # fill in to personalise the end card
OUT=sys.argv[1] if len(sys.argv)>1 else "output/trainer-ad.mp4"
GOLD=(236,192,96,255); W=(255,255,255,255); BK=(0,0,0,255); FW,FH=1080,1920; N=540
def K(sz,w=700):
    f=ImageFont.truetype("fonts/kantumruypro.ttf",sz,layout_engine=ImageFont.Layout.RAQM); f.set_variation_by_axes([w]); return f
A=lambda s:ImageFont.truetype("fonts/Anton.ttf",s)
new=lambda:Image.new("RGBA",(FW,FH),(0,0,0,0))
def fit(d,t,mk,sz,mx):
    while d.textlength(t,font=mk(sz))>mx: sz-=4
    return mk(sz)
def text(im,y,t,mk,sz,col,mx=900,s=6):
    d=ImageDraw.Draw(im); d.text((FW/2,y),t,font=fit(d,t,mk,sz,mx),fill=col,anchor="ms",stroke_width=s,stroke_fill=BK)
def cap(kh,en):
    im=new(); text(im,1330,kh,K,150,GOLD); text(im,1445,en,A,84,W,s=4); return im
# (start frame, end frame, layer, vertical centre for the pop)
L=[(0,60,cap("រាងនេះ បានមកពីការហាត់","THIS BODY WAS BUILT"),1340),(66,150,cap("មិនមែនសំណាងទេ","NOT LUCK"),1340),
(150,210,cap("សាច់ដុំពោះ","CORE"),1340),(210,270,cap("ស្មា និងដៃ","SHOULDERS + ARMS"),1340),(270,345,cap("ជើងរឹងមាំ","STRONG LEGS"),1340),
(360,435,cap("ដល់វេនអ្នកហើយ","YOUR TURN"),1340)]
a=new(); text(a,560,"ហាត់ជាមួយ"+(NAME or "ខ្ញុំ"),K,170,GOLD,960); text(a,690,"TRAIN WITH "+(NAME.upper() or "ME"),A,110,W,s=4)
b=new(); d=ImageDraw.Draw(b); d.line((390,765,690,765),fill=GOLD,width=6); text(b,870,"គ្រូបង្វឹកផ្ទាល់ខ្លួន",K,88,W,s=4); text(b,965,"PERSONAL TRAINER  ·  ELITE FITNESS",A,50,W,s=3)
c=new(); d=ImageDraw.Draw(c); d.rounded_rectangle((130,1050,950,1210),24,outline=GOLD,width=6,fill=(0,0,0,150)); text(c,1155,"តម្លៃពិសេស សិស្សថ្មី"+(f" {PRICE}" if PRICE else ""),K,78,GOLD,760,3)
e=new(); d=ImageDraw.Draw(e); d.rounded_rectangle((130,1265,950,1425),80,fill=GOLD); d.text((FW/2,1375),"ឆាតមកខ្ញុំឥឡូវនេះ",font=fit(d,"ឆាតមកខ្ញុំឥឡូវនេះ",K,80,720),fill=(12,12,14,255),anchor="ms"); text(e,1515,CONTACT or "MESSAGE ME NOW",A,62,W,s=4)
L+=[(435,N,a,600),(450,N,b,870),(465,N,c,1130),(480,N,e,1345)]
def pop(im,k,cy):
    if k>=5: return im
    z=[1.30,1.16,1.07,1.02,.99][k]; al=[.45,.8,1,1,1][k]
    r=im.resize((int(FW*z),int(FH*z)),Image.BILINEAR); o=new(); x=int(FW/2*(z-1)); y=int(cy*(z-1))
    if z>=1: o=r.crop((x,y,x+FW,y+FH))
    else: o.paste(r,(-x,-y))
    if al<1: o.putalpha(o.getchannel("A").point(lambda v:int(v*al)))
    return o
order=["1a","1b","2","3a","3b","4","5a","5b","5c","6","7a","7b"]
inp=[]; [inp.extend(["-i",f"build/{n}.mp4"]) for n in order]
n=len(order)
cuts=[60,150,180,210,270,293,315,345,435,480]      # frames
flash="+".join(f"between(n,{c},{c+2})*(0.42-0.16*(n-{c}))" for c in cuts)
fc="".join(f"[{i}:v]settb=1/30,setpts=N[s{i}];" for i in range(n))+"".join(f"[s{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0,fps=30,setpts=N/30/TB,"
fc+=f"eq=brightness='{flash}':eval=frame,"
fc+="gblur=sigma=9:enable='gte(n,435)',eq=brightness=-0.17:saturation=0.75:enable='gte(n,435)',noise=alls=5:allf=t[base];"
fc+=f"[base][{n}:v]overlay=0:0:format=auto,fade=t=out:st=17.75:d=0.25,format=yuv420p[v];"
fc+=f"[{n+1}:a]atrim=0.05:18.05,asetpts=PTS-STARTPTS,afade=t=out:st=17.3:d=0.7,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]"
p=subprocess.Popen(["ffmpeg","-v","error","-y",*inp,"-f","rawvideo","-pix_fmt","rgba","-s",f"{FW}x{FH}","-r","30","-i","-","-i","media/music.mp3","-filter_complex",fc,"-map","[v]","-map","[a]","-frames:v",str(N),"-c:v","libx264","-preset","veryfast","-crf","18","-maxrate","14M","-bufsize","28M","-profile:v","high","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
last=None
for f in range(N):
    act=[(i,min(f-s0,5)) for i,(s0,e0,_,_) in enumerate(L) if s0<=f<e0]
    if act!=last:
        o=new()
        for i,k in act: o=Image.alpha_composite(o,pop(L[i][2],k,L[i][3]))
        buf=o.tobytes(); last=act
    p.stdin.write(buf)
p.stdin.close(); sys.exit(p.wait())
