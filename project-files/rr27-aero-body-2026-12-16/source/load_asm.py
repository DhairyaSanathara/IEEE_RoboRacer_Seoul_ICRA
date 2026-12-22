import cadquery as cq, numpy as np, pickle, sys, time
t=time.time()
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDF import TDF_LabelSequence
from OCP.TDataStd import TDataStd_Name
s=cq.importers.importStep(sys.argv[1])
solids=s.solids().vals()
print(len(solids), time.time()-t, flush=True)
out=[]
for so in solids:
    bb=so.BoundingBox()
    try:
        v,f=so.tessellate(1.5,0.5)
        out.append((np.array([[p.x,p.y,p.z] for p in v],np.float32),np.array(f,np.int32),(bb.xmin,bb.ymin,bb.zmin,bb.xmax,bb.ymax,bb.zmax)))
    except Exception as e: pass
pickle.dump(out,open(sys.argv[2],'wb'))
print('done',time.time()-t)
