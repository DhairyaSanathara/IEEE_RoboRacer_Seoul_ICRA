"""Where each part goes in the exploded view, in build order -> reference/explode.txt   stage|axis|mm|component,component...   (car axes)"""
import os,re,collections
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');C={}
for l in open(H+'/reference/layout_dump.txt'):
    w=l.split();a=[float(v)*1000 for v in w[-3:]];C[w[0]]=(w[2],(a[2],a[0],a[1]))
P={}                                   # key -> (stage,(dx,dy,dz))
def put(s,d,*k):
    for q in k:
        assert q in C and q not in P,q;P[q]=(s,d)
k4=lambda i:i-4 if i>76 else i      # the 4 old Jetson screws are gone, so later numbers moved down by 4
h=lambda *n:['h%d'%k4(i) for i in n]
R=lambda a,b,s=1:['h%d'%k4(i) for i in range(a,b+1,s)]
n=lambda a,b,s=1:['h%d'%i for i in range(a,b+1,s)]
# 1 legs on the bottom plate
put(1,(0,0,-45),*h(42,46));put(1,(0,0,15),*h(43,47));put(1,(0,0,35),'lega','legb');put(1,(0,0,55),*h(44,48))
# 2 IMU on the spine
put(2,(0,0,-25),*h(94,96));put(2,(0,0,25),'imu');put(2,(0,0,40),*h(93,95));put(2,(0,0,36),*R(97,103,2));put(2,(0,0,52),'bno085');put(2,(0,0,66),*R(98,104,2))
# 3 deck
put(3,(0,0,100),'deck');put(3,(0,0,125),*h(35,36,37,39,41,45));put(3,(0,0,-30),*h(38,40));put(3,(0,0,82),*R(50,68,2))
# 4 Nucleo
put(4,(0,0,12),'spc');put(4,(0,0,45),'nuc');put(4,(0,0,75),*h(89,90,91));put(4,(0,0,-30),*h(92));put(4,(0,0,57),*h(83,85,87));put(4,(0,0,100),'nucleo');put(4,(0,0,125),*h(84,86,88))
# 5 trays on the deck
put(5,(0,0,150),'jet','pbt','mod');put(5,(0,0,175),*R(49,67,2));put(5,(0,0,163),*n(69,72),*R(77,81,2));put(5,(0,0,195),'powerboard');put(5,(0,0,225),*R(78,82,2))
put(5,(0,0,185),'upf');put(5,(0,0,197),*n(145,151,2));put(5,(0,0,210),*n(133,142,3));put(5,(0,0,235),'ubrd','ucell','uhold','ucomp');put(5,(0,0,262),'jpf');put(5,(0,0,274),*n(134,143,3));put(5,(0,0,290),*n(146,152,2));put(5,(0,0,320),'jbase','jboard','jports','jheat');put(5,(0,0,345),*n(135,144,3))
# 6 nose and ultrasonic
put(6,(0,0,35),'nose');put(6,(0,0,62),*h(105,108,111,112));put(6,(0,0,-20),*h(106,109));put(6,(0,0,-38),*h(107,110))
put(6,(45,0,62),'urm37');put(6,(0,0,48),*h(129,131));put(6,(0,0,62),'cap');put(6,(0,0,82),*h(130,132))
# 7 rear saddle
put(7,(0,0,45),'sad');put(7,(-35,0,0),*h(133,135));put(7,(25,0,0),*h(134,136))
# 8 posts: nuts into the sockets first, then the post, then the clamp screws
put(8,(0,0,70),*R(114,120,2));put(8,(0,0,80),*R(122,128,2));put(8,(0,0,115),'postf','postr')
for k in h(113,117):put(8,(0,-25,35),k)
for k in h(115,119):put(8,(0,25,35),k)
for k in h(121,125):put(8,(0,-25,45),k)
for k in h(123,127):put(8,(0,25,45),k)
# 9 cameras
for s,p,n0 in((1,'front',0),(-1,'rear',17)):
    i=lambda *q:['h%d'%(v+n0) for v in q];z=185
    put(9,(0,0,z),'carriage'+p);put(9,(-22*s,0,z),*i(9,11));put(9,(0,0,z-38),*i(10,12));put(9,(12*s,0,z),*i(1,3,5,7));put(9,(28*s,0,z),'wedge'+p);put(9,(50*s,0,z),'cradle'+p);put(9,(75*s,0,z),*i(2,4,6,8))
    put(9,(38*s,0,z),*i(13,15));put(9,(30*s,0,z),*i(14,16));put(9,(100*s,0,z),'D435i'+p);put(9,(50*s,0,z-25),*i(17))
left=[k for k in C if k not in P];assert all(C[k][0].startswith('BOSCH') for k in left),left
G=collections.OrderedDict()
for k,(s,d) in P.items():
    for ax,v in zip('XYZ',d):
        if v:G.setdefault((s,ax,v),[]).append(C[k][0])
L=['%d|%s|%g|%s'%(s,a,v,','.join(c)) for (s,a,v),c in sorted(G.items(),key=lambda q:-q[0][0])]   # last built comes off first
open(H+'/reference/explode.txt','w').write('\n'.join(L)+'\n');print(len(P),'parts move,',len(left),'Bosch parts stay,',len(L),'steps')
open(H+'/reference/stages.txt','w').write('\n'.join('%d|%s'%(P[k][0] if k in P else 0,C[k][0]) for k in C)+'\n')
