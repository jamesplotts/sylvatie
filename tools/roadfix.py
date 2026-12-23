# Drop sy-chipper-curve's point c and move dg and ew north of the tie, at track height,
# and stretch sy-cross-road's north end to meet it. Prints the merge-patch objects.
import sys, json, math
sys.path.insert(0, 'tools')
from roadgeo import *

OFF = float(sys.argv[1]) if len(sys.argv) > 1 else 9.0     # road centerline north of tie centerline
RISE = 0.0                                                # road at rail node height (yOffset=-0.05 puts roadbed just below)

def tie_at_x(x):
    i = min(range(len(tie)), key=lambda k: abs(tie[k][0] - x))
    a, b = tie[max(i-1, 0)], tie[min(i+1, len(tie)-1)]
    if b[0] < a[0]: a, b = b, a                           # eastward
    h = math.atan2(b[0]-a[0], b[2]-a[2])                  # yaw, radians
    return tie[i], h

road = O['sy-chipper-curve']; base = road['position']
pts = road['params']['points']
newpts = {}
for key, x in (('dg', 24995.0), ('ew', 25048.0)):
    p, h = tie_at_x(x)
    nx, nz = -math.cos(h), math.sin(h)                    # left of eastward heading = north
    q = [p[0] + nx*OFF, p[1] + RISE, p[2] + nz*OFF]
    newpts[key] = {'q': q, 'yaw': math.degrees(h) % 360}
# pitch from the neighbours' heights (positive pitch = going down along the heading)
order = ['bq', 'dg', 'ew', 'gn']
W = {k: world(road, pts[k]['position']) for k in ('bq', 'gn')}
W.update({k: v['q'] for k, v in newpts.items()})
out = {}
for i, k in enumerate(order[1:-1], 1):
    a, b = W[order[i-1]], W[order[i+1]]
    pitch = -math.degrees(math.atan2(b[1]-a[1], math.dist([a[0], a[2]], [b[0], b[2]])))
    q = W[k]
    out[k] = {'position': [round(q[i2] - base[i2], 4) for i2 in range(3)],
              'rotation': [round(pitch % 360, 4), round(newpts[k]['yaw'], 4), 0.0],
              'width': 6.70560026}
out['c'] = None                                          # bq -> dg is one smooth curve
patch = {'sy-chipper-curve': {'params': {'points': out}}}

# Cross road: move r onto the new road, along the line n -> r.
cr = O['sy-cross-road']; cb = cr['position']
n_w = world(cr, cr['params']['points']['n']['position'])
r_w = world(cr, cr['params']['points']['r']['position'])
tmp = json.loads(json.dumps(road)); tmp['params']['points'].update(out)
tmp['params']['points'] = {k: v for k, v in tmp['params']['points'].items() if v is not None}
curve = [p for _, _, seg, _, _ in road_curves(tmp, 60) for p in seg]
d = [r_w[0]-n_w[0], r_w[2]-n_w[2]]; L = math.hypot(*d); d = [d[0]/L, d[1]/L]
best = None
for t in [k*0.1 for k in range(0, 400)]:
    q = [n_w[0] + d[0]*t, n_w[2] + d[1]*t]
    c = min(curve, key=lambda p: math.dist([p[0], p[2]], q))
    dd = math.dist([c[0], c[2]], q)
    if best is None or dd < best[0]: best = (dd, q, c)
_, q, c = best
yaw = math.degrees(math.atan2(d[0], d[1])) % 360
# Intermediate point p on sy-cross-road where tie-2 crosses (0.097 m below railhead, matching n on Stvw).
t2_pts = bez(N['jamesplotts/sylvatie/curve'], N['Nxjz'], 4000) if 'jamesplotts/sylvatie/curve' in N else tie
best_p = None
for tp in t2_pts:
    t = (tp[0] - n_w[0]) * d[0] + (tp[2] - n_w[2]) * d[1]
    perp = abs((tp[0] - n_w[0]) * (-d[1]) + (tp[2] - n_w[2]) * d[0])
    if 0 <= t <= 20.0 and (best_p is None or perp < best_p[0]):
        best_p = (perp, tp)
_, tp = best_p
patch['sy-cross-road'] = {'params': {'points': {
    'p': {
        'position': [round(tp[0]-cb[0], 4), round(tp[1] - 0.097 - cb[1], 4), round(tp[2]-cb[2], 4)],
        'rotation': [0.0, round(yaw, 4), 0.0]},
    'r': {
        'position': [round(q[0]-cb[0], 4), round(c[1] + 0.05 - cb[1], 4), round(q[1]-cb[2], 4)],
        'rotation': [0.0, round(yaw, 4), 0.0]}}}}
print(json.dumps(patch, indent=1))   # goes in Data/Map.json under "objects"

# Report: closest approach of the moved road to the tie and main, and heights.
tmp_curves = road_curves(tmp, 60)
for ka, kb, seg, *_ in tmp_curves:
    if ka not in ('bq', 'dg', 'ew'): continue
    dmin = min(dist_tie(p)[0] for p in seg)
    print(f"{ka}->{kb}: min centerline gap to tie {dmin:.1f} m, road y {seg[0][1]:.2f}..{seg[-1][1]:.2f}")
