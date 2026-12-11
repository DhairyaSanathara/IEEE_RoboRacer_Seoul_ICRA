import slash_model as S
REMOVED = {'CH6822', 'TB6823F', 'TB6823R', 'MM6860', 'CV6841', 'GC6877', 'HD5827', 'ESC3355R', 'RX3924'}
def ref_keep(key, R_, t, g):
    if key in REMOVED or g.startswith('RR27'): return False
    if key == 'S2579' and abs(t[2] - 90) < 1: return False          # old tie-bar screws (deck uses its own)
    if key in ('S2550',) or (key == 'S2577' and abs(t[2] - 23) < 1): return False   # stock motor mount screws
    if key == 'S3937' and abs(t[2] - (S.FLOOR_Z + 9)) < 1: return False                # clip screws now M4 FCS from below
    if key == 'S2575' and abs(t[2] - 74) < 1: return False          # gear cover screw
    if key in ('S2575', 'S2577') and abs(t[1] + 55.5) < 1.5: return False   # stock ESC / receiver screws (removed)
    return True
REF = [(k, Rm, t, g) for k, Rm, t, g in S.INST if ref_keep(k, Rm, t, g)]
