# Road splines (RiverPath/BezierCurve.Create, tangent 0.41) and a top-down plot of the tie area.
import sys, json, math
sys.path.insert(0, 'tools')
from roads import *

def fwd3(rot):
    p, y = math.radians(rot[0]), math.radians(rot[1])
    return [math.sin(y)*math.cos(p), -math.sin(p), math.cos(y)*math.cos(p)]

def road_curves(obj, n=30):
    pts = sorted(obj['params']['points'].items(), key=lambda kv: kv[0].encode())
    out = []
    for (ka, a), (kb, b) in zip(pts, pts[1:]):
        pa, pb = world(obj, a['position']), world(obj, b['position'])
        mag = math.dist(pa, pb) * 0.41
        fa, fb = fwd3(a['rotation']), fwd3(b['rotation'])
        p1 = [pa[i] + fa[i]*mag for i in range(3)]
        p2 = [pb[i] - fb[i]*mag for i in range(3)]
        seg = []
        for k in range(n + 1):
            u = k / n
            w = [(1-u)**3, 3*u*(1-u)**2, 3*u*u*(1-u), u**3]
            seg.append([sum(w[j]*q[i] for j, q in enumerate([pa, p1, p2, pb])) + (obj['params'].get('yOffset', -1.0) if i == 1 else 0) for i in range(3)])
        out.append((ka, kb, seg, a.get('width', 8.0), b.get('width', 8.0)))
    return out
