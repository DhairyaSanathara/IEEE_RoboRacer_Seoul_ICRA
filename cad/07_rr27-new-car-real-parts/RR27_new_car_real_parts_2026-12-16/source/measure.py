import sys, json
from OCP.STEPControl import STEPControl_Reader
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
def meas(p):
    r=STEPControl_Reader(); st=r.ReadFile(p)
    if int(st)!=1: return {'error':f'read status {st}'}
    r.TransferRoots(); s=r.OneShape()
    b=Bnd_Box(); BRepBndLib.Add_s(s,b,True) if hasattr(BRepBndLib,'Add_s') else BRepBndLib.Add(s,b,True)
    c0=b.CornerMin(); c1=b.CornerMax(); x0,y0,z0=c0.X(),c0.Y(),c0.Z(); x1,y1,z1=c1.X(),c1.Y(),c1.Z()
    g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g); v=g.Mass()
    n=0; e=TopExp_Explorer(s,TopAbs_SOLID)
    while e.More(): n+=1; e.Next()
    return dict(bbox_mm=[round(x1-x0,2),round(y1-y0,2),round(z1-z0,2)],volume_cm3=round(v/1000,2),solids=n)
out={}
for p in sys.argv[1:]:
    try: out[p]=meas(p)
    except Exception as ex: out[p]={'error':str(ex)}
print(json.dumps(out,indent=1))
