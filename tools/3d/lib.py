import bpy,math,random
from mathutils import Vector
C=bpy.context
def reset(w,h,samples=96):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=samples; s.cycles.use_denoising=True
    s.cycles.max_bounces=10; s.cycles.transparent_max_bounces=12; s.cycles.caustics_refractive=False; s.cycles.caustics_reflective=False
    s.render.film_transparent=True; s.cycles.film_transparent_glass=True; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.view_settings.view_transform='Standard'; s.view_settings.look='None'
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.85,.88,1,1); bg.inputs[1].default_value=.55
    return s
def lin(h):
    h=h.lstrip('#'); f=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def mat(c,rough=.28,metal=0,coat=.6,trans=0,emit=0,sss=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs
    I['Base Color'].default_value=lin(c); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08
    I['Transmission Weight'].default_value=trans; I['Subsurface Weight'].default_value=sss
    if emit: I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=emit
    return m
def fin(o,m,bev=0,seg=6,smooth=True):
    if m: o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'
    if smooth and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
        if bev: n=o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def box(x,y,z,sx,sy,sz,m,bev=.1,rot=(0,0,0),seg=8):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,bev,seg)
def cyl(x,y,z,r,d,m,rot=(0,0,0),bev=.04,v=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=(x,y,z),rotation=rot); return fin(bpy.context.object,m,bev,4)
def sph(x,y,z,r,m,scale=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=(x,y,z),rotation=rot); o=bpy.context.object; o.scale=scale; return fin(o,m)
def tor(x,y,z,R,r,m,rot=(0,0,0),scale=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=24,location=(x,y,z),rotation=rot); o=bpy.context.object; o.scale=scale; return fin(o,m)
def area(loc,to,size,power,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o)
def lights(k=1,t=(0,0,1)):
    area((-5,-6,8),t,4,900*k); area((6,-5,4),t,5,420*k,(1,.93,.98)); area((0,5,7),t,5,700*k,(.8,.86,1)); area((0,-8,1),t,6,160*k)
def cam(loc,to,lens=85):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o; return o
GOLD=lambda:mat('#FFCB2E',.3,.35,.7)
def coinmesh(r=.42,t=.085,g=None,g2=None):
    "เหรียญบาท รวมเป็นชิ้นเดียว แกนเหรียญ = Z"
    g=g or GOLD(); g2=g2 or mat('#F08A00',.35,.2,.5); P=[]
    P.append(cyl(0,0,0,r,t,g,bev=.018,v=72)); P.append(tor(0,0,t/2,r*.86,.022,g)); P.append(tor(0,0,-t/2,r*.86,.022,g))
    f=bpy.data.fonts.load('/home/claude/b3d/baht.ttf')
    for s in(1,-1):
        cu=bpy.data.curves.new('t','FONT'); cu.body='\u0e3f'; cu.font=f; cu.size=r*1.75; cu.extrude=.022; cu.bevel_depth=.006; cu.align_x='CENTER'; cu.align_y='CENTER'
        o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); o.location=(0,0,s*(t/2+.008)); o.rotation_euler=(0,0 if s>0 else math.pi,0); o.data.materials.append(g2); P.append(o)
    bpy.context.view_layer.update()
    for o in P:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH')
    bpy.ops.object.select_all(action='DESELECT')
    for o in P: o.select_set(True)
    bpy.context.view_layer.objects.active=P[0]; bpy.ops.object.join(); return bpy.context.object
def dup(o,loc,rot,s=1):
    n=bpy.data.objects.new('d',o.data); n.location=loc; n.rotation_euler=rot; n.scale=(s,s,s); bpy.context.collection.objects.link(n); return n
def catcher(z=0):
    bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,z)); o=bpy.context.object; o.is_shadow_catcher=True; return o
def shot(path): 
    s=bpy.context.scene; s.render.filepath=path; bpy.ops.render.render(write_still=True)
