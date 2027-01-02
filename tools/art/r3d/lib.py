# 영화 같은 조명의 3D 장면 도구 (Blender Cycles). 모양은 모두 직접 계산해서 만들어요
import bpy,math,random,json,base64,numpy as np
from mathutils import Vector
rnd=random.Random(7)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=5;s.cycles.volume_bounces=0;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.04;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - High Contrast';return s
def mat(name,col,rough=.6,metal=0,nodes=None,emit=None,es=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=es
    if nodes: nodes(m.node_tree,b)
    return m
def N(t,k,**kw):
    n=t.nodes.new(k)
    for a,v in kw.items():
        if a in n.inputs: n.inputs[a].default_value=v
        else: setattr(n,a,v)
    return n
def bump(t,b,src,st=.3,dist=.02):
    n=N(t,'ShaderNodeBump');n.inputs['Strength'].default_value=st;n.inputs['Distance'].default_value=dist;t.links.new(src,n.inputs['Height']);
    o=b.inputs['Normal'];
    if o.is_linked: t.links.new(o.links[0].from_socket,n.inputs['Normal'])
    t.links.new(n.outputs[0],o)
def coord(t,sc=(1,1,1),k='Object'):
    c=N(t,'ShaderNodeTexCoord');m=N(t,'ShaderNodeMapping');m.inputs['Scale'].default_value=sc;t.links.new(c.outputs[k],m.inputs[0]);return m.outputs[0]
def weather(a,b2,sc=3,br=.12,st=.35,d=.02,rr=(.45,.85)):
    def f(t,b):
        c=coord(t);n=N(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.62;t.links.new(c,n.inputs['Vector']);r=N(t,'ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b2,1);r.color_ramp.elements[0].position=.34;r.color_ramp.elements[1].position=.66;f0=n.outputs[0];t.links.new(f0,r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);q=N(t,'ShaderNodeMapRange');q.inputs[3].default_value=rr[0];q.inputs[4].default_value=rr[1];t.links.new(f0,q.inputs[0]);t.links.new(q.outputs[0],b.inputs['Roughness']);n2=N(t,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=sc*9;n2.inputs['Detail'].default_value=6;t.links.new(c,n2.inputs['Vector']);bump(t,b,n2.outputs[0],st,d)
    return f
def mesh(name,V,F,m,smooth=False,uv=None,loc=(0,0,0),rot=(0,0,0),sc=1,mi=None):
    d=bpy.data.meshes.new(name);d.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F])
    for x in (m if isinstance(m,list) else [m]): d.materials.append(x)
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    if mi is not None: d.polygons.foreach_set('material_index',mi)
    if uv is not None:
        u=d.uv_layers.new();
        for l in d.loops: u.data[l.index].uv=uv[l.vertex_index]
    o=bpy.data.objects.new(name,d);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=(sc,)*3 if not hasattr(sc,'__len__') else sc;return o
class B: # 여러 상자·기둥을 한 덩어리로
    def __init__(s): s.V=[];s.F=[]
    def box(s,x,y,z,a,b,c,rz=0,rx=0,ry=0,taper=1):
        k=len(s.V);from mathutils import Euler;R=Euler((rx,ry,rz)).to_matrix()
        for i in(-1,1):
            for j in(-1,1):
                for l in(-1,1):
                    t=taper if l>0 else 1;v=R@Vector((i*a/2*t,j*b/2*t,l*c/2));s.V.append((v.x+x,v.y+y,v.z+z))
        for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)): s.F.append([k+q for q in f])
    def cyl(s,x,y,z,r,h,n=14,r2=None):
        k=len(s.V);r2=r if r2 is None else r2
        for i in range(n):
            a=i/n*6.2832;s.V.append((x+math.cos(a)*r,y+math.sin(a)*r,z));s.V.append((x+math.cos(a)*r2,y+math.sin(a)*r2,z+h))
        for i in range(n): j=(i+1)%n;s.F.append((k+2*i,k+2*j,k+2*j+1,k+2*i+1))
        s.F.append([k+2*i+1 for i in range(n)])
    def tube(s,P,r,n=7):
        k=len(s.V);P=[Vector(p) for p in P]
        for i,p in enumerate(P):
            d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();u=d.orthogonal().normalized();w=d.cross(u);q=r(i/(len(P)-1)) if callable(r) else r
            for j in range(n): a=j/n*6.2832;v=p+u*math.cos(a)*q+w*math.sin(a)*q;s.V.append(tuple(v))
        for i in range(len(P)-1):
            for j in range(n): a=k+i*n+j;b=k+i*n+(j+1)%n;s.F.append((a,b,b+n,a+n))
    def done(s,name,m,**k): return mesh(name,s.V,s.F,m,**k)
def grid(f,nu,nv):
    V=[];UV=[];F=[]
    for j in range(nv+1):
        for i in range(nu+1): u,v=i/nu,j/nv;V.append(f(u,v));UV.append((u,v))
    for j in range(nv):
        for i in range(nu): a=j*(nu+1)+i;F.append((a,a+1,a+nu+2,a+nu+1))
    return V,F,UV
