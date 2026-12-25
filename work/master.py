import bpy as b,math,random,sys
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi
random.seed(362)
s=b.context.scene;s.frame_set(330);d=b.data
out=Path('outputs').resolve()
b.context.preferences.filepaths.save_version=0
cl=d.collections.new('23 | MASTER · 日景精修');s.collection.children.link(cl)
def mat(name,rgb,rough=.53,metal=0):
 m=d.materials.new(name);m.use_nodes=True
 p=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
 p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 return m
def mesh(n,v,f,ms,ix=None):
 m=d.meshes.new(n);m.from_pydata(v,[],f)
 for a in ms:m.materials.append(a)
 if ix:m.polygons.foreach_set('material_index',ix)
 o=d.objects.new(n,m);cl.objects.link(o);return o
def box(n,loc,size,m,ang=0,bevel=0):
 v=[(i*size[0]/2,j*size[1]/2,k*size[2]/2) for k in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 o=mesh(n,v,[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)],[m]);o.location=loc;o.rotation_euler.z=ang
 if bevel:
  mod=o.modifiers.new('倒角','BEVEL');mod.width=bevel;mod.segments=2
 return o
def shader(k,**kw):
 m=d.materials.get(k)
 if not m:return
 p=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
 if not p:return
 for name,val in kw.items():
  pin=p.inputs.get(name.replace('_',' '))
  if pin is not None:pin.default_value=val
shader('264760',Base_Color=(.089,.185,.267,1),Roughness=.115,Coat_Weight=.28,Coat_Roughness=.085)
shader('ced4d6',Metallic=.52,Roughness=.28)
shader('273944',Metallic=.64,Roughness=.29)
shader('091727',Base_Color=(.008,.024,.029,1),Roughness=.046,Metallic=.6,Coat_Weight=.4)
shader('c9c9bf',Roughness=.56)
for k in ['81aa65','c9c9bf','091727']:
 nt=d.materials[k].node_tree
 p=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED')
 t=nt.nodes.new('ShaderNodeTexCoord');noise=nt.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value={'81aa65':.32,'c9c9bf':19,'091727':1.9}[k]
 nt.links.new(t.outputs['Object'],noise.inputs['Vector'])
 if k=='091727':
  bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.062;bump.inputs['Distance'].default_value=.009;nt.links.new(noise.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs[0],p.inputs['Normal']);continue
 link=p.inputs[0].links
 if link:
  prev=link[0].from_socket;mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.38 if k=='81aa65' else .17
  nt.links.new(prev,mix.inputs[1]);nt.links.new(noise.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],p.inputs[0])
stone=mat('池沿 | 深灰烧面花岗岩',(.105,.121,.126))
steel=mat('金属收边 | 拉丝不锈钢',(.43,.46,.5),.29,.78)
coal=mat('缝隙 | 炭灰',(.032,.038,.043))
wood=mat('座凳 | 柚木',(.34,.145,.054))
pool=[(-6,9),(-6,-39),(-31,2)]
for i,(x,y) in enumerate(pool):
 a,h=pool[(i+1)%3];length=math.hypot(a-x,h-y);angle=math.atan2(h-y,a-x);cnt=round(length/1.3)
 for j in range(cnt):
  t=(j+.5)/cnt
  box('镜池 / 分块压顶',(x+(a-x)*t,y+(h-y)*t,.461),(length/cnt-.008,.22,.063),stone,angle,.005)
grass=[mat('早熟禾 '+str(i),c) for i,c in enumerate([(.063,.14,.019),(.096,.21,.028),(.144,.25,.041),(.21,.32,.055)])]
v=[];f=[];ix=[]
for i in range(138000):
 x=random.uniform(-65,-9);y=random.uniform(-39,1)
 if y>min(1+(x+33)*.4375,1-(x+33)*1.667)-.1:continue
 for j in range(2):
  a=random.random()*6.28;dx=.009*cos(a);dy=.009*sin(a);z=.457;h=random.uniform(.027,.068);k=len(v)
  v.extend([(x-dx,y-dy,z),(x+dx,y+dy,z),(x-2*dy,y+2*dx,z+h)])
  f.append((k,k+1,k+2));ix.append(random.randrange(4))
mesh('中央草坪 | 立体草叶',v,f,grass,ix)
leaf=[mat('林下地被 '+str(i),c) for i,c in enumerate([(.025,.066,.009),(.076,.137,.014),(.145,.23,.038),(.044,.112,.014)])]
v=[];f=[];ix=[]
for x,y in [(-61,20),(-49,20),(-37,20),(-25,20),(-12,20),(1,20),(10,20),(23,20),(36,20),(49,20),(0,-7),(0,-18),(0,-29),(0,-40)]:
 for j in range(2700):
  u=random.uniform(-2.2,2.2);w=random.uniform(-.68,.68);z=.49+.34*(1-(u/2.3)**4)*(1-(w/.7)**4)+random.uniform(-.05,.05)
  a=random.random()*6.28;dx=.055*cos(a);dy=.055*sin(a);k=len(v);X=x+u;Y=y+w
  v.extend([(X-dx,Y-dy,z),(X+dy*.5,Y-dx*.5,z+.016),(X+dx,Y+dy,z+.08),(X-dy*.5,Y+dx*.5,z+.034)]);f.append((k,k+1,k+2,k+3));ix.append(random.randrange(4))
mesh('庭院 | 林下灌木叶簇',v,f,leaf,ix)
for x in [-55,-43,-31,-19,5,18,31,44]:
 for i in [-.88,.88]:box('长凳支架',(x+i,18.6,.64),(.12,.52,.42),coal)
 for i in range(5):box('长凳木条',(x,18.35+i*.125,.885),(2.24,.113,.065),wood,0,.01)
for x in [-2.8,-1.3,.2]:
 box('入口金属导向柱',(x,12,.94),(.105,.105,1.02),steel,0,.012)
for i in range(7):
 x=-68+i*9
 box('庭院 / 不锈钢排水缝',(x,15,.438),(8.99,.045,.012),coal)
for o in list(s.objects):
 if o.type=='MESH' and o.name.startswith('Grove') and not o.hide_render:
  o.scale.z*=.81
def camera(name,pos,target,lens,shift):
 data=d.cameras.new(name);ob=d.objects.new(name,data);cl.objects.link(ob);ob.location=pos
 ob.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler();data.lens=lens;data.shift_y=shift;data.clip_end=3500;data.clip_start=.08
 return ob
cams=[camera('01 中央庭院',(-63,-5,2.12),(22,1,3.8),15.5,.066),camera('02 园区航拍',(-294,184,221),(0,0,18),42,0),camera('03 主楼近景',(-26,-4,2.1),(25,75,23),18,.114)]
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.use_motion_blur=False
s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.transparent_max_bounces=10
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.cycles.samples=32
s.view_settings.exposure=.1
for i,cam in enumerate(cams):s.timeline_markers.new(cam.name,frame=330+i).camera=cam
s.timeline_markers.new('恢复原运镜',frame=333).camera=d.objects['庭院行进']
s.camera=cams[0];s.render.filepath='//Master-Day-'
b.ops.wm.save_as_mainfile(filepath=str(out/'Origin-Master.blend'),compress=True)
s.render.resolution_percentage=40;s.cycles.samples=4;s.render.use_persistent_data=True
for i,cam in enumerate(cams):
 s.frame_set(330+i);s.camera=cam;s.render.filepath=str(Path('work').resolve()/('m%d.png'%i));b.ops.render.render(write_still=True)

