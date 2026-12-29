import sys; sys.path.insert(0,'.'); from lib import *
which=sys.argv[1]; q=len(sys.argv)>2
if which=='cal':
    W_,H_=(400,420) if q else (900,945); reset(W_,H_,24 if q else 110)
    R=mat('#FF3D2E',.22); W=mat('#FFFFFF',.4); W2=mat('#E9E6FF',.45); I=mat('#17133F',.25); Y=mat('#FFD11A',.22); B=mat('#2B4BFF',.25); P=mat('#FF6FC4',.25)
    E=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(E)
    O=[box(0,.28,2.0,3.5,.5,3.7,B,.22),box(0,-.02,1.78,3.12,.16,3.0,W2,.05),box(0,-.08,1.82,3.12,.12,3.0,W,.05),box(0,-.14,1.88,3.12,.1,3.0,W,.06),
       box(0,-.17,3.33,3.3,.3,.92,R,.16)]
    for x in(-1.0,-.34,.34,1.0): O+= [cyl(x,-.33,3.33,.15,.05,I,(math.pi/2,0,0),.01),tor(x,-.18,3.7,.3,.075,Y,(0,math.pi/2,0),(1,1,1.15))]
    O+= [box(-1.25,.1,.12,.7,1.5,.24,I,.1),box(1.25,.1,.12,.7,1.5,.24,I,.1),sph(1.95,-.75,.42,.42,Y),sph(-2.0,-.6,.3,.3,P)]
    for o in O: o.parent=E
    lights(.62,(0,0,1.9)); cam((0,-15,3.1),(0,0,2.02),100); shot('/home/claude/b3d/cal.png')
if which=='mega':
    N=360 if q else 900; reset(N,N,24 if q else 110); R=mat('#FF3D2E',.22); W=mat('#FFFFFF',.35); I=mat('#17133F',.28); Y=mat('#FFD11A',.22); B=mat('#2B4BFF',.25); P=mat('#FF6FC4',.25); G=mat('#7FE7F5',.25)
    E=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(E); X=(0,math.pi/2,0)
    bpy.ops.mesh.primitive_cone_add(vertices=96,radius1=1.45,radius2=.5,depth=2.3,location=(-.75,0,2.1),rotation=X); c=fin(bpy.context.object,R,.05,4)
    O=[c,tor(-1.9,0,2.1,1.42,.16,W,X),cyl(-1.86,0,2.1,1.28,.06,I,X,.01,96),sph(-1.8,0,2.1,.5,Y,(.5,1,1)),cyl(.85,0,2.1,.56,1.0,W,X,.1,96),cyl(1.42,0,2.1,.5,.24,I,X,.08,96),
       box(.55,0,1.05,.5,.42,1.5,I,.16,(0,-.28,0)),box(.2,-.02,1.3,.16,.2,.4,Y,.06,(0,-.28,0))]
    for a,l,m in((.55,.95,Y),(0,1.15,P),(-.55,.95,G)): O.append(box(-2.75-.1*math.cos(a),0,2.1+1.25*math.sin(a)*1.1,l,.22,.22,m,.1,(0,a,0)))
    for o in O: o.parent=E
    E.rotation_euler=(0,.2,.52); lights(.62,(0,0,2)); cam((0,-15,3.6),(-.45,0,2.05),88); shot('/home/claude/b3d/mega.png')
