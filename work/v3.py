import bpy as B,bmesh
from mathutils import Vector
from pathlib import Path
B.ops.wm.read_factory_settings(use_empty=True)
s=B.context.scene
exec(Path('work/model.py').read_text(encoding='utf-8-sig').split("group('trees'")[0])
R=random.uniform
pick=random.choice
b(546,488,.32,174,132,.07,'81aa65')
s.preferences if False else None
B.context.preferences.filepaths.save_version=0
b(800,400,-3,17000,17000,.95,'657859')
line(324,950,510,1800,78,'427c88',0)
line(66,-100,110,-950,78,'427c88',0)
for i in range(52):
 b(657,123+i*12,.084,594,1.6,.004,'a7a8a4')
for x in [-721,-408,1700,2280,2890]:
 line(x,-920,x+150,1700,49,'52585b',0)
for z in [-540,1380]:
 line(-1150,z,3300,z,59,'52585b',.03)
for x in range(-1100,3320,210):
 for z in range(-900,1660,195):
  if -380<x<1550 and -125<z<910 or abs(x-100-z*.22)<145 or min(abs(x-v) for v in [-650,-330,1775,2355,2965])<85:continue
  h=pick([13,17,24,36,49,62]) if x<0 or x>1720 or z<0 else 18
  w=R(98,160);d=R(58,114)
  b(x,z,-2,w,d,h+2,pick(['c2b7a6','bfc4c2','969692','b3afaa']))
  b(x,z,h,w*.45,d*.4,3,'939494')
  for j in range(3,h,4):b(x,z,j,w+1,d+1,1.9,'627481')
group('bridge','连廊')
b(609,190,8,60,48,4,'437387');b(609,190,12,60,50,.5,white)
def tower(id,label,x,z,w,d,n):
 group(id,label,n)
 def skin(X,Z,W,D,y,H=4.1):
  b(X,Z,y,W,D,H,'264760')
  b(X,Z,y,W-1,D-1,.16,'737679')
  b(X,Z,y+.12,W-19,D-18,H-.4,'383739')
  b(X,Z,y+H-.51,W-.8,D-.8,.18,'b9b4a6')
  for side in (-1,1):
   for k in range(1,int(W/12)):
    xx=X-W/2+12*k
    b(xx,Z+side*(D/2-5),y,1.1,1.1,H-.32,'aaa99f')
    if random.random()<.52:b(xx,Z+side*(D/2-5),y+H-.57,7,.45,.06,'ffdfab')
    if random.random()<.37:
     drop=R(.6,2.6)
     b(xx,Z+side*(D/2-1),y+H-.55-drop,11,.13,drop,'a49c8e')
   for k in range(1,int(D/11)):
    b(X+side*(W/2-6),Z-D/2+k*11,y,1,1,H-.3,'bdb7a8')
    b(X+side*(W/2-6),Z-D/2+k*11,y+H-.58,.5,6,.06,'ffdfab')
  for side in (-1,1):
   for j in range(round(W/4.8)):
    xx=X-W/2+j*W/round(W/4.8)
    b(xx,Z+side*D/2,y,.23,.46,H,'273944')
    if random.random()<.07:b(xx+2.36,Z+side*D/2,y+.6,4.53,.08,H-.85,pick(['466077','39556b','334d62']))
   for j in range(round(D/4.8)):b(X+side*W/2,Z-D/2+j*D/round(D/4.8),y,.44,.23,H,'273944')
  b(X,Z,y+H-.66,W+.6,D+.6,.58,'213343')
  b(X,Z,y+H-.13,W+5,D+5,.18,'ced4d6')
 for i in range(n):
  y=i*4.1+.2
  if i==0:skin(x,z,w-10,d-9,y)
  elif n>12 and i in [8,9]:
   skin(x+26,z-4,w-55,d-19,y)
   for j in range(3):b(x-w/2+11,z-31+j*29,y,2,2,4.1,'a4a8a9')
  elif n>12 and i in [n-5,n-4]:
   skin(x+28,z-7,w-56,d-18,y)
   if i==n-5:
    skin(x-w/2+13,z-11,81,d-24,y,8.2)
    for j in range(25):
     b(x-w/2-26+j*3.25,z-11,y-.15,.34,d-24,.15,'77624b')
    b(x-w/2+24,z+d/2-9,y,51,17,.24,'92928c')
    b(x-w/2+25,z+d/2-1,y+.22,52,.28,1,'264760')
    b(x-w/2+5,z+d/2-6,y,3,3,8.2,white)
  elif n>12 and 2<=i<=7:
   skin(x-w*.235-5,z+2,w*.53-10,d+4,y)
   skin(x+w*.265+5,z,w*.47-10,d-3,y)
   b(x+6,z,y,18,d-16,4.1,'213343')
  elif i==n-1 and n<=9:skin(x,z,w-16,d-14,y)
  else:skin(x,z,w,d,y)
 y=n*4.1+.3
 b(x,z,y,w-4,d-4,.19,'c2c3bc')
 b(x+8,z,y+.2,w*.37,d*.26,2.6,'d2d2cc')
 for j in range(6):
  b(x-w*.35+j*6,z+10,y+.2,5,7,.9,'858989')
  b(x-w*.35+j*6,z+10,y+1.1,4,5,.1,'454f56')
 for sign in (-1,1):
  b(x,z+sign*d/2,y,w,.6,1.15,'526575');b(x+sign*w/2,z,y,.6,d,1.15,'526575')
 for side in [-1,1]:
  f=z+side*(d/2-5)
  b(x,f+side*5,3.62,49,13,.23,'30363b')
  for j in range(-22,23):
   b(x+j,f+side*5,3.51,.52,12,.11,'976543')
  for j in [-18,-9,0,9,18]:b(x+j,f+side*6,3.48,.22,9,.04,'ffdfab')
  for j in [-6,-3,0,3,6]:
   b(x+j,f+side*.68,.2,.33,.46,3.3,'342f29')
   b(x+j+.53,f+side*1.15,1,.12,.12,1.34,'c4ab83')
  b(x,f+side*.64,3.1,13,.7,.34,'343737')
  for j in [-19,19]:
   b(x+j,f+side*10,.18,11,3,.54,'999994')
   for k in range(11):b(x+j-5+k,f+side*10,.72,1.05,2.85,R(.34,.62),'384f25')
  for j in range(3):b(x,f+side*(9+j*1.55),.09,23,1.55,.18-j*.05,'adaaa2')
  for k in range(16):
   for sign in [-1,1]:b(x+sign*(11+k*.78),f+side*.6,.28,.28,.86,3.2,'73543a')
 for j in range(-3,4):b(x+j*10,z+d/2-1,.2,1,1,4,white)
exec("tower('P1_1'"+Path('work/model.py').read_text(encoding='utf-8-sig').split("tower('P1_1'")[1].split('G=dict')[0].replace('105,23','105,21').replace('83,17','83,18'))
group('Landscape','园林')
trees=[]
def tree(x,z,r):
 b(x,z,.12,.39,.39,r*1.56,'524437')
 trees.append(((x-650)/3,(430-z)/3,r))
for j in range(106):
 z=j*14-332
 for x in [11+z*.246,152+z*.246,954,1019,1540]:
  tree(x+R(-5,5),z,R(2.6,5))
for z in [63,811,344,749]:
 for x in range(422,947,16):tree(x,z,R(2,3.8))
for x in [425,645,919]:
 for z in range(394,559,22):tree(x,z,R(1.6,2.5))
for j in range(650):
 x=R(-950,2600);z=R(-840,1600)
 if x<-350 or x>1560 or z<-120 or z>955:tree(x,z,R(4,7))
mats={}
def mat(c):
 if c in mats:return mats[c]
 m=B.data.materials.new(c);mats[c]=m;m.use_nodes=True
 nt=m.node_tree;bs=next(t for t in nt.nodes if t.type=='BSDF_PRINCIPLED')
 color=[(i/255)**2.2 for i in bytes.fromhex(c)]+[1]
 m.diffuse_color=color;bs.inputs[0].default_value=color
 if c=='264760':
  bs.inputs['Metallic'].default_value=.57;bs.inputs['Roughness'].default_value=.077
  bs.inputs['Alpha'].default_value=.57
  bs.inputs[0].default_value=(.095,.152,.214,1)
  m.surface_render_method='DITHERED'
 elif c=='ffdfab':
  bs.inputs['Emission Color'].default_value=(1,.74,.45,1);bs.inputs['Emission Strength'].default_value=5
 elif c in ['466077','39556b','334d62','437387','427c88','526575']:
  bs.inputs['Metallic'].default_value=.68;bs.inputs['Roughness'].default_value=.102
 elif c in ['ced4d6','273944','213343']:
  bs.inputs['Metallic'].default_value=.45;bs.inputs['Roughness'].default_value=.29
 elif c in ['81aa65','91ac86','657859','c9c9bf']:
  noise=nt.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=145
  ramp=nt.nodes.new('ShaderNodeValToRGB')
  if c=='81aa65':
   color=[.13,.26,.045,1]
   uv=nt.nodes.new('ShaderNodeTexCoord')
   nt.links.new(uv.outputs['Object'],noise.inputs[0]);noise.inputs['Scale'].default_value=1.5
   noise.inputs['Detail'].default_value=8
   bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.1
   nt.links.new(noise.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs[0],bs.inputs['Normal'])
  for el,v in zip(ramp.color_ramp.elements,[.29,.94]):el.color=[q*v for q in color[:3]]+[1]
  nt.links.new(noise.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],bs.inputs[0])
 return m
for id,(label,n,parts) in groups.items():
 vs=[];fs=[];mi=[];cs=list(dict.fromkeys(q[-2] for q in parts))
 for x,z,y,w,d,h,c,a in parts:
  C,S=math.cos(a),math.sin(a);i=len(vs)
  vs.extend((x+u*w*C-v*d*S,-z-u*w*S-v*d*C,y+t) for t in [0,h] for u,v in [(-.5,.5),(.5,.5),(.5,-.5),(-.5,-.5)])
  fs.extend(tuple(i+j for j in face) for face in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
  mi.extend([cs.index(c)]*6)
 mesh=B.data.meshes.new(id);mesh.from_pydata(vs,[],fs)
 for c in cs:mesh.materials.append(mat(c))
 mesh.polygons.foreach_set('material_index',mi)
 o=B.data.objects.new(id,mesh);s.collection.objects.link(o);o['label']=label;o['estimated_levels']=n
 if n:
  B.context.view_layer.objects.active=o;o.select_set(True);B.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS');o.select_set(False)
bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1);bm.verts.index_update()
base=[v.co.copy() for v in bm.verts];faces=[tuple(v.index for v in f.verts) for f in bm.faces]
vs=[];fs=[];mi=[]
for x,y,r in trees:
 if -82<x<100 and -56<y<35:continue
 for j in range(23 if abs(x)<118 and abs(y)<145 else 2):
  pos=Vector((x+R(-.69,.69)*r,y+R(-.69,.69)*r,r*R(1.45,2.38)));i=len(vs)
  vs.extend(pos+v*r*R(.21,.54) if abs(x)<118 and abs(y)<145 else pos+v*r*R(.47,.93) for v in base)
  fs.extend(tuple(i+k for k in f) for f in faces);mi.extend([pick(range(5))]*len(faces))
mesh=B.data.meshes.new('Canopy');mesh.from_pydata(vs,[],fs)
for c in ['42652e','54783a','789449','315532','587244']:mesh.materials.append(mat(c))
mesh.polygons.foreach_set('material_index',mi);mesh.polygons.foreach_set('use_smooth',[True]*len(fs))
s.collection.objects.link(B.data.objects.new('Canopy',mesh))
exec(Path('work/plants.py').read_text(encoding='utf-8-sig'))
s.world=B.data.worlds.new('Day');s.world.use_nodes=True
nt=s.world.node_tree;bg=next(t for t in nt.nodes if t.type=='BACKGROUND')
sky=nt.nodes.new('ShaderNodeTexSky');sky.sun_elevation=.53;sky.sun_rotation=4.1
nt.links.new(sky.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.27
s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=True;s.cycles.max_bounces=3
s.render.resolution_x=1600;s.render.resolution_y=960;s.render.resolution_percentage=100
s.view_settings.exposure=-.55
def cam(name,p,t,l):
 c=B.data.cameras.new(name);o=B.data.objects.new(name,c);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=l;c.clip_end=3000;return o
s.camera=cam('Aerial',(-273,187,156),(2,0,28),44)
court=cam('Garden',(-76,-9,2.25),(45,0,31),19)
entry=cam('Arcade',(8,-7,2.15),(25,-15,3.75),31)
B.ops.wm.save_as_mainfile(filepath=str(out.resolve()/'Origin-V3.blend'))
s.render.filepath=str(out.resolve()/'V3-Aerial.png');B.ops.render.render(write_still=True)
s.camera=court;s.render.filepath=str(out.resolve()/'V3-Garden.png');B.ops.render.render(write_still=True)
s.camera=entry;s.render.filepath=str(out.resolve()/'V3-Entry.png');B.ops.render.render(write_still=True)
B.ops.export_scene.gltf(filepath=str(out.resolve()/'Origin-V3.glb'),export_extras=True)

