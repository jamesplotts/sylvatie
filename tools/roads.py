# World-space road points near the tie, and their distance to the new track.
import sys, json, math
sys.path.insert(0, 'tools')
from track import *
MOD = json.load(open('Data/Map.json'))['graph']
N.update(MOD['nodes'])
O = m['objects']

def yaw_rot(rot, p):
    # Unity rotation Y-X-Z; map objects here only use yaw (pitch/roll ~0)
    y = math.radians(rot[1])
    return [p[0]*math.cos(y) + p[2]*math.sin(y), p[1], -p[0]*math.sin(y) + p[2]*math.cos(y)]

def world(obj, p):
    r = yaw_rot(obj['rotation'], p)
    return [obj['position'][i] + r[i] for i in range(3)]

tie = bez(N['jamesplotts/sylvatie/switch'], N['jamesplotts/sylvatie/curve'], 80) + bez(N['jamesplotts/sylvatie/curve'], N['Nxjz'], 80)
def dist_tie(q):
    i = min(range(len(tie)), key=lambda k: math.dist([q[0], q[2]], [tie[k][0], tie[k][2]]))
    return math.dist([q[0], q[2]], [tie[i][0], tie[i][2]]), tie[i][1]

if __name__ == '__main__':
    for k, v in O.items():
        if v['kind'] != 'Builtin' or v.get('builtinId') != 'road':
            continue
        pts = {pk: world(v, pv['position']) for pk, pv in v['params']['points'].items()}
        near = {pk: dist_tie(q) for pk, q in pts.items()}
        if min(d for d, _ in near.values()) < 40:
            print(k, json.dumps({kk: vv for kk, vv in v.items() if kk != 'params'}))
            print('  params keys', [kk for kk in v['params'] if kk != 'points'], {kk: v['params'][kk] for kk in v['params'] if kk not in ('points',)})
            for pk, q in pts.items():
                d, ty = near[pk]
                print(f"   {pk:4} world {q[0]:9.2f} {q[1]:7.2f} {q[2]:8.2f}  to tie {d:6.1f} m (track y {ty:.2f})  local {v['params']['points'][pk]}")
