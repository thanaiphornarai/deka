import sys; sys.path.insert(0,'.'); from lib import *; from bpy_extras.object_utils import world_to_camera_view as wc
q=len(sys.argv)>1
s=reset(600 if q else 1100,630 if q else 1155,24 if q else 160); random.seed(7)
Y=mat('#FFD11A',.25); PK=mat('#FF3D8B',.25); IK=mat('#17133F',.3); WH=mat('#FFFFFF',.3); BL=mat('#2B4BFF',.25); LT=mat('#FF3D8B',.3,emit=1.2); GL=mat('#FFFFFF',.02,0,0,1)
# ตัวตู้
box(0,0,1.55,4.7,2.5,2.7,Y,.5,seg=12); box(0,0,.2,5.0,2.75,.42,PK,.18)
box(0,-1.22,1.78,3.95,.22,1.72,IK,.24,seg=10); scr=box(0,-1.31,1.78,3.6,.1,1.38,mat('#0C0A2B',.6,0,0),.14)
box(0,-1.42,.52,3.7,.36,.3,IK,.12)                 # ปากสลิป
for x in(-2.42,2.42): cyl(x,0,1.55,.62,.34,PK,(0,math.pi/2,0),.12); sph(x*1.09,0,1.55,.3,WH)
# คอและโดม
cyl(0,0,2.98,1.72,.32,PK,bev=.12); tor(0,0,3.16,1.62,.12,WH)
g=sph(0,0,3.95,1.62,GL); g.modifiers.new('s','SOLIDIFY').thickness=-.05
g.visible_shadow=False
cyl(0,0,5.6,.42,.2,PK,bev=.08); sph(0,0,5.85,.24,Y)
co=coinmesh(.44,.1); co.location=(0,0,-30); n=0
for k in range(12):
    z=3.2+k*.17; R=math.sqrt(max(0,1.5**2-(z-3.95)**2))-.4
    if R<=0: continue
    pts=[]
    for _ in range(400):
        a=random.uniform(0,2*math.pi); r=R*math.sqrt(random.random()); p=(r*math.cos(a),r*math.sin(a))
        if all((p[0]-u)**2+(p[1]-v)**2>.62**2 for u,v in pts): pts.append(p)
    for p in pts:
        fr=p[1]<-.15; t=random.uniform(.75,1.35) if fr else random.uniform(.2,.9)
        dup(co,(p[0],p[1],z+random.uniform(-.04,.04)),(t,random.uniform(-.5,.5),random.uniform(-.5,.5)))
# ไฟดวงเล็กรอบจอ
for i in range(9):
    x=-1.92+i*.48; sph(x,-1.2,2.82,.075,LT if i%2 else WH)
lights(.6,(0,0,2.4))
c=cam((0,-19,5.0),(0,0,2.98),104)
bpy.context.view_layer.update()
for nm,pt in(('tl',(-1.8,-1.37,2.47)),('br',(1.8,-1.37,1.09)),('slotL',(-1.75,-1.6,.42)),('slotR',(1.75,-1.6,.42)),('dome',(0,0,4.6))):
    v=wc(s,c,Vector(pt)); print('XY',nm,round(v.x*100,2),round((1-v.y)*100,2))
shot('/home/claude/b3d/machine%s.png'%('_q' if q else ''))
