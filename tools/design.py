from track import *
import sys
OFF=float(sys.argv[1]) if len(sys.argv)>1 else 4.6   # M's spacing north of the main at Ntbb
L=float(sys.argv[2]) if len(sys.argv)>2 else 90      # switch distance west of Ntbb
D=float(sys.argv[3]) if len(sys.argv)>3 else 0       # M distance west of Ntbb
EH=float(sys.argv[4]) if len(sys.argv)>4 else N['Nxjz']['rotation'][1]  # new heading at the old siding end
T=N['Ntbb']['position']; Cc=N['N11c']['position']
hd=269.26; dx,dz=math.sin(math.radians(hd)),math.cos(math.radians(hd)); nx,nz=-dz,dx
nx,nz=(nx,nz) if nz>0 else (-nx,-nz)   # north side
def main_y(x): return T[1]+(Cc[1]-T[1])*(T[0]-x)/(T[0]-Cc[0])
W=[T[0]+dx*L, 0, T[2]+dz*L]; W[1]=main_y(W[0])
M=[T[0]+dx*D+nx*OFF, 0, T[2]+dz*D+nz*OFF]; M[1]=main_y(M[0])+1
E=N['Nxjz']['position']
mainpitch=math.degrees(math.atan((T[1]-Cc[1])/math.dist([T[0],T[2]],[Cc[0],Cc[2]])))  # westbound descent, deg
def node(p,h,pitch): return {'position':[round(p[0],3),round(p[1],3),round(p[2],3)],'rotation':[round(pitch,4),round(h,4),0.0]}
# lengths for grade
Wn=node(W,269.26,mainpitch); Mn=node(M,269.26,0)
l1=length(bez(node(E,EH,0),Mn)); l2=length(bez(Mn,Wn))
grade=(E[1]-W[1])/(l1+l2); gdeg=math.degrees(math.atan(grade))
M[1]=E[1]-grade*l1
Mn=node(M,269.26,gdeg); En=dict(N['Nxjz']); En=node(E,EH,gdeg)
c1=bez(En,Mn,80); c2=bez(Mn,Wn,80)
mp=[p for sid in ['S377','Stvw'] for p in bez(N[S[sid]['a']],N[S[sid]['b']],120)]
def radius(pts):
    r=1e9
    for i in range(1,len(pts)-1):
        a,b,c=[(p[0],p[2]) for p in pts[i-1:i+2]]
        A=math.dist(a,b);B=math.dist(b,c);C=math.dist(a,c)
        area=abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2
        if area>1e-9: r=min(r,A*B*C/(4*area))
    return r
sp=[min(math.dist([q[0],q[2]],[r[0],r[2]]) for r in mp) for q in c1]
print(f"OFF={OFF} L={L}: lengths {l1:.1f}+{l2:.1f} m, grade {grade*100:.2f}% ({E[1]-W[1]:.2f} m drop), main grade {math.tan(math.radians(mainpitch))*100:.2f}%")
print(f"  min radius: E->M {radius(c1):.0f} m, M->W {radius(c2):.0f} m; spacing to main along E->M min {min(sp):.2f} max {max(sp):.2f}")
sw=bez(N["Nj7z"],En,80); print(f"  Swd2 radius now {radius(sw):.0f} m (was {radius(bez(N['Nj7z'],N['Nxjz'],80)):.0f})")
print(f"  W={Wn} M={Mn} Nxjz={En}")
json.dump({'W':Wn,'M':Mn,'E':En},open('nodes.json','w'))
