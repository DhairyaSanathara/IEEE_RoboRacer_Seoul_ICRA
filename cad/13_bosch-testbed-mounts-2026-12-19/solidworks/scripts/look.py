import sys,glob,os,numpy as np
from PIL import Image,ImageDraw
from stlio import load
rng=np.random.default_rng(0);W=Image.new('RGB',(2000,900),'white')
L=np.array([.4,-.5,.77]);R0=np.array([[np.cos(.75),np.sin(.75),0],[-np.sin(.75),np.cos(.75),0],[0,0,1]])
for n,f in enumerate(sorted(glob.glob(sys.argv[1]+'/*.stl'))):
    t=load(f);N=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);a=np.linalg.norm(N,axis=1);N/=np.maximum(a,1e-12)[:,None];i=rng.choice(len(t),1500000,p=a/a.sum());r=rng.random((len(i),2));s=r.sum(1)>1;r[s]=1-r[s];p=t[i,0]+r[:,:1]*(t[i,1]-t[i,0])+r[:,1:]*(t[i,2]-t[i,0])
    e=.5;v=np.array([[-.707,.707,0],[-np.sin(e)*.707,-np.sin(e)*.707,np.cos(e)],[np.cos(e)*.707,np.cos(e)*.707,np.sin(e)]]).T
    p=p*[1,-1,1];q=p@v;sh=(90+150*np.abs((N[i]*[1,-1,1])@(L/np.linalg.norm(L)))).astype(np.uint8);lo,hi=q.min(0),q.max(0);k=min(460/(hi[0]-lo[0]),390/(hi[1]-lo[1]));x=((q[:,0]-lo[0])*k).astype(int);y=((hi[1]-q[:,1])*k).astype(int);o=np.argsort(q[:,2]);im=np.full((440,490),255,np.uint8);im[y[o],x[o]]=sh[o]
    W.paste(Image.fromarray(im),(n%4*500+5,n//4*450+30));ImageDraw.Draw(W).text((n%4*500+10,n//4*450+8),os.path.basename(f),fill='black')
W.save(sys.argv[2])
