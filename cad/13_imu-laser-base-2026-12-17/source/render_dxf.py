import sys, ezdxf, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
doc = ezdxf.readfile(sys.argv[1])
fig = plt.figure(figsize=(16, 6)); ax = fig.add_axes([0.02, 0.02, 0.96, 0.96]); ax.set_facecolor('white')
Frontend(RenderContext(doc), MatplotlibBackend(ax)).draw_layout(doc.modelspace())
ax.set_aspect('equal'); fig.savefig(sys.argv[2], dpi=110, facecolor='white')
