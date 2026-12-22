from PIL import Image,ImageDraw
import sys
fs=sys.argv[2:]; w=800; n=2 if len(fs)<=4 else 3 if len(fs)<=9 else 4
ims=[Image.open(f).convert('RGB') for f in fs]; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]; h=max(i.height for i in ims); s=Image.new('RGB',(w*n,h*(-(-len(ims)//n))))
for k,i in enumerate(ims): s.paste(i,(w*(k%n),h*(k//n))); ImageDraw.Draw(s).text((w*(k%n)+8,h*(k//n)+8),fs[k].split('/')[-1],fill=(200,0,0))
s.save(sys.argv[1])
