import sys; sys.path.insert(0,'.'); from lib import *
which=sys.argv[1]; q=len(sys.argv)>2; N=260 if q else 520
def go(name,tgt,loc=(0,-14,5.2),lens=90,k=.62): lights(k,tgt); cam(loc,tgt,lens); shot(f'/home/claude/b3d/{name}.png')
if which=='box':
    reset(N,N,24 if q else 130); K=mat('#E8A15C',.6,0,.1); K2=mat('#F6BE80',.6,0,.1); W=mat('#FFFFFF',.35); G=mat('#22C27A',.35); P=mat('#FF3D8B',.3); B=mat('#2B4BFF',.3); I=mat('#17133F',.35)
    r=(0,0,.32)
    E=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(E)
    O=[box(0,-1,.8,2.6,.1,1.6,K,.04),box(0,1,.8,2.6,.1,1.6,K,.04),box(-1.27,0,.8,.1,2.05,1.6,K,.04),box(1.27,0,.8,.1,2.05,1.6,K,.04),box(0,0,.08,2.5,2,.1,K,.03),
     box(0,-1.32,1.58,2.6,.75,.08,K2,.03,(.5,0,0)),box(0,1.3,1.75,2.6,.7,.08,K2,.03,(.5,0,0)),box(-1.6,0,1.55,.75,2,.08,K2,.03,(0,-.45,0)),box(1.6,0,1.55,.75,2,.08,K2,.03,(0,.45,0)),
     box(0,-1.07,.95,.9,.03,.5,W,.02),box(-.55,.2,1.75,.85,.12,1.2,B,.06,(-.1,.12,0)),box(-.55,.12,1.78,.62,.12,.92,W,.03,(-.1,.12,0)),
     cyl(.55,.1,1.65,.34,.6,P,bev=.06),box(-.05,-.5,1.6,.9,.1,1.0,W,.03,(.12,-.2,.1))]
    for i in range(7):
        a=i*.9; O.append(sph(.55+.33*math.cos(a),.1+.33*math.sin(a),2.35+.12*(i%3),.42,G,(.32,.13,1),(math.sin(a)*-.6,math.cos(a)*.6,a)))
    O.append(sph(.55,.1,2.5,.45,G,(.3,.3,1)))
    for o in O: o.parent=E
    E.rotation_euler=(0,0,.42); go('box',(0,0,1.42),lens=106)
if which=='clock':
    reset(N,N,24 if q else 130); R=mat('#FF3D8B',.22); Y=mat('#FFD11A',.25); W=mat('#FFFFFF',.35); I=mat('#17133F',.3); B=mat('#2B4BFF',.25)
    E=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(E); X=(math.pi/2,0,0)
    O=[cyl(0,0,1.75,1.45,.95,R,X,.2,96),tor(0,-.47,1.75,1.27,.15,R,X),cyl(0,-.44,1.75,1.2,.1,W,X,.02,96)]
    for i in range(12):
        a=i*math.pi/6; O.append(box(.98*math.sin(a),-.52,1.75+.98*math.cos(a),.09 if i%3 else .14,.06,.2 if i%3 else .28,I,.03,(0,a,0)))
    for ang,L,w in((-1.0,.62,.15),(.75,.85,.11)): O.append(box(L/2*math.sin(ang),-.58,1.75+L/2*math.cos(ang),w,.07,L,I if w<.14 else B,.05,(0,ang,0)))
    O.append(sph(0,-.6,1.75,.13,Y))
    for x in(-1,1):
        b=sph(x*.92,0,3.18,.56,Y,(1,1,.72),(0,x*.55,0)); O.append(b); O.append(sph(x*1.18,0,3.62,.12,I)); O.append(cyl(x*.8,0,.36,.15,.75,I,(0,-x*.45,0),.06))
    O+= [box(0,0,3.42,.14,.14,.6,I,.05),box(0,0,3.75,.6,.18,.16,I,.07)]
    for o in O: o.parent=E
    E.rotation_euler=(0,0,.38); E.rotation_euler[1]=.1; go('clock',(0,0,1.95),(0,-14,4.2),112)
if which=='pig':
    reset(N,N,24 if q else 130); P=mat('#FF8CC6',.22,sss=.08); D=mat('#FF4FA0',.25); I=mat('#17133F',.2); G=mat('#7A2BFF',.25)
    E=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(E)
    O=[sph(0,0,1.65,1.4,P,(1.2,1,.98)),cyl(-1.62,0,1.6,.5,.5,P,(0,math.pi/2,0),.14),sph(-1.87,-.18,1.62,.1,D,(.5,1,1.4)),sph(-1.87,.18,1.62,.1,D,(.5,1,1.4)),
       sph(-1.22,-.62,2.12,.19,I),sph(-1.22,.62,2.12,.19,I),box(.15,0,3.0,1.0,.2,.1,I,.04),tor(1.72,0,1.85,.2,.07,P,(math.pi/2,.4,0))]
    for y in(-1,1):
        O.append(sph(-.72,y*.72,2.85,.42,P,(.55,.8,1),(y*-.35,-.3,0))); O.append(sph(-.8,y*.72,2.83,.3,D,(.4,.72,.95),(y*-.35,-.3,0)))
        for x in(-.8,.8): O.append(cyl(x,y*.6,.4,.33,.8,P,bev=.12))
    c=coinmesh(.62,.13); c.location=(.15,0,3.45); c.rotation_euler=(math.pi/2,0,0); O.append(c)
    for o in O: o.parent=E
    E.rotation_euler=(0,0,.62); go('pig',(0,0,2.0),lens=104)
if which=='coin':
    n=12; s=reset(128,128,40); c=coinmesh(1,.2); lights(.6,(0,0,0)); cam((0,-12,1.2),(0,0,0),185)
    for i in range(n):
        c.rotation_euler=(math.pi/2,0,0); c.rotation_mode='XYZ'; c.rotation_euler=(math.pi/2,.18,i*math.pi/n); shot(f'/home/claude/b3d/coin{i:02d}.png')
