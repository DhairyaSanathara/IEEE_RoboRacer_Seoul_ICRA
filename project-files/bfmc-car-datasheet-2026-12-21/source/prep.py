# load STL, convert to CAR frame: X forward, Y left, Z up, origin = ground under front-axle? -> origin: rear axle centre on ground? use midpoint between axles on ground, Y centred
import trimesh, numpy as np, pickle
m=trimesh.load('/mnt/project-files/Final+Assembly.stl')
v=m.vertices
# Fusion: Y up, front = -X. car X = -x ; car Z = y ; car Y = ? right-handed: X=-x, Z=y -> Y = Z x X = y_hat x (-x_hat) = z_hat. So car Y = z (left).
V=np.c_[-v[:,0], v[:,2], v[:,1]]
# wheel centres from components found: x lo -207.3 / 24 (fusion) width 63.9 -> centres -175.3, 56 ; car X = 175.3 (front), -56 (rear)
xf, xr = 175.35, -56.0
zc=(167.7+361.3)/2
V[:,0]-= (xf+xr)/2; V[:,1]-=zc; V[:,2]-= v[:,1].min()
V[:,0]*=-1; V[:,1]*=-1
print(V.min(0),V.max(0))
np.save('/tmp/ds/V.npy',V.astype(np.float32)); np.save('/tmp/ds/F.npy',m.faces.astype(np.int32))
