"""Crops the step pictures and joins front/rear halves.  -> renders/step_N.png"""
from PIL import Image,ImageChops,ImageDraw,ImageFont
import os
R='../renders/';BG=(255,255,255)
def crop(f):
    i=Image.open(f).convert('RGB');c=i.getpixel((2,2));x=ImageChops.difference(i,Image.new('RGB',i.size,c)).getbbox();return i.crop((max(x[0]-20,0),max(x[1]-20,0),min(x[2]+20,i.width),min(x[3]+20,i.height)))
for s in range(1,8):
    i=crop(R+f'step_{s}.png');i.save(R+f'step_{s}.png')
for s in(8,9):
    a,b=crop(R+f'step_{s}a.png'),crop(R+f'step_{s}b.png');h=max(a.height,b.height);W=Image.new('RGB',(a.width+b.width+30,h+40),a.getpixel((2,2)));d=ImageDraw.Draw(W);f=ImageFont.truetype('arial.ttf',24)
    for x,p,t in((0,a,'FRONT'),(a.width+30,b,'REAR')):W.paste(p,(x,40+(h-p.height)//2));d.text((x+15,8),t,fill=(20,20,20),font=f)
    W.save(R+f'step_{s}.png');os.remove(R+f'step_{s}a.png');os.remove(R+f'step_{s}b.png')
