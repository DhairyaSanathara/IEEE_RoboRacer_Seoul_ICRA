import numpy as np, scipy.linalg as sl
E=2000.0  # MPa PETG
def I_sec(h,plate_w,with_webs=True):
    parts=[(plate_w,2.75,1.375)]
    if with_webs: parts+= [(5.0,h,h/2)]  # two 2.5 webs
    A=sum(b*t for b,t,c in parts); yb=sum(b*t*c for b,t,c in parts)/A
    return sum(b*t**3/12+b*t*(c-yb)**2 for b,t,c in parts)
def web_h(y):
    return np.interp(y,[-42,-30,-12,42],[19.6,19.6,8,8])
def freq(webs):
    L=80.6; n=80; le=L/n; K=np.zeros((2*n+2,)*2); M=np.zeros_like(K)
    for e in range(n):
        s=(e+.5)*le; y=-38.6+s
        pw=45 if 8<s<75 else 80
        I=I_sec(web_h(y) if webs else 0,pw,webs)
        k=E*I/le**3*np.array([[12,6*le,-12,6*le],[6*le,4*le**2,-6*le,2*le**2],[-12,-6*le,12,-6*le],[6*le,2*le**2,-6*le,4*le**2]])
        m_struct=(25e-3 if webs else 19e-3)/n  # kg per element (tray)
        m_board=75e-3*le/57 if -26<=y<=31 else 0
        me=(m_struct+m_board)*1e-3  # tonne (N-mm-s units)
        mm=me/420*np.array([[156,22*le,54,-13*le],[22*le,4*le**2,13*le,-3*le**2],[54,13*le,156,-22*le],[-13*le,-3*le**2,-22*le,4*le**2]])
        i=2*e; K[i:i+4,i:i+4]+=k; M[i:i+4,i:i+4]+=mm
    K=K[2:,2:]; M=M[2:,2:]
    w2=sl.eigh(K,M,eigvals_only=True,subset_by_index=[0,0])[0]
    return np.sqrt(w2)/2/np.pi
print('old (plate only, fixed root): %.0f Hz'%freq(False))
print('new (with cheeks): %.0f Hz'%freq(True))
