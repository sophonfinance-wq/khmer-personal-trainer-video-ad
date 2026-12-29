# Makes output/thumbnail.jpg
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
GOLD=(232,188,92); W=(255,255,255)
def K(sz,w=700):
    f=ImageFont.truetype("fonts/kantumruypro.ttf",sz,layout_engine=ImageFont.Layout.RAQM); f.set_variation_by_axes([w]); return f
A=lambda s:ImageFont.truetype("fonts/Anton.ttf",s)
im=Image.open("media/glam-mirror.png").convert("RGB"); W0,H0=1080,1920
# frame head to mid-thigh, subject centred
w=1040; h=w*16/9; x=20; y=30
im=im.crop((x,y,int(x+w),int(y+h))).resize((W0,H0),Image.LANCZOS)
im=ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.2)).enhance(1.06).filter(ImageFilter.UnsharpMask(2,60,3))
m=Image.new("L",(1,H0)); [m.putpixel((0,j),int(235*min(1,max(0,(j-1230)/330)))) for j in range(H0)]
im=Image.composite(Image.new("RGB",im.size,(6,6,8)),im,m.resize(im.size)); d=ImageDraw.Draw(im)
def c(y,t,f,col,s=0): d.text((W0/2,y),t,font=f,fill=col,anchor="ms",stroke_width=s,stroke_fill=(0,0,0))
c(1430,"ហាត់ជាមួយខ្ញុំ",K(136),GOLD,5)
c(1548,"TRAIN WITH ME",A(84),W,4)
d.rounded_rectangle((190,1575,890,1667),50,fill=GOLD); c(1640,"តម្លៃពិសេស សិស្សថ្មី",K(56),(12,12,14))
im.save("output/thumbnail.jpg",quality=95)
