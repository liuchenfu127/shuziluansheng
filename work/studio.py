import bpy as b, math,random,numpy as np
from mathutils import Vector
from pathlib import Path
s=b.context.scene
print([(o.name,tuple(o.location)) for o in s.objects if o.type=='CAMERA'],flush=True)
random.seed(24);R=random.uniform
def mat(name,col=None):
 m=b.data.materials.get(name) or b.data.materials.new(name)
 m.use_nodes=True
 nt=m.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
 if col:bs.inputs[0].default_value=(*col,1)
 return nt,bs
def noise(nt,scale):
 t=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=5
 nt.links.new(t.outputs['Object'],n.inputs[0]);return n.outputs[0]
def bump(nt,bs,a,d):
 n=nt.nodes.new('ShaderNodeBump');n.inputs['Distance'].default_value=d;nt.links.new(a,n.inputs['Height']);nt.links.new(n.outputs[0],bs.inputs['Normal'])
def ramp(nt,a,col1,col2):
 r=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(a,r.inputs[0])
 for e,c in zip(r.color_ramp.elements,[col1,col2]):e.color=(*c,1)
 return r.outputs[0]
for name in ['c9c9bf','a6aaa7','eee6d1','adaaa2','a7a8a4']:
 nt,bs=mat(name);L=nt.links.new
 brick=nt.nodes.new('ShaderNodeTexBrick');brick.offset=.5
 L(nt.nodes.new('ShaderNodeTexCoord').outputs['Object'],brick.inputs[0])
 for k,v in [('Scale',1.),('Brick Width',1.2),('Row Height',.6),('Mortar Size',.005),('Mortar Smooth',.003),('Color1',(.38,.375,.34,1)),('Color2',(.21,.235,.24,1)),('Mortar',(.043,.05,.055,1))]:brick.inputs[k].default_value=v
 mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.45;L(brick.outputs[0],mix.inputs[1]);L(noise(nt,65),mix.inputs[2]);L(mix.outputs[0],bs.inputs[0]);bump(nt,bs,mix.outputs[0],.012)
nt,bs=mat('264760',(.045,.095,.146));bs.inputs['Metallic'].default_value=.76;bs.inputs['Roughness'].default_value=.045;bs.inputs['Alpha'].default_value=.73
bump(nt,bs,noise(nt,.65),.008)
nt,bs=mat('81aa65');nt.links.new(ramp(nt,noise(nt,2.4),(.012,.04,.005),(.09,.21,.019)),bs.inputs[0])
for name in ['618333','749338','486624','91a749','546d2e','6c863a','819744','364d24']:
 nt,bs=mat(name);bs.inputs[0].default_value=tuple(v*.46 for v in bs.inputs[0].default_value[:3])+(1,);bs.inputs['Roughness'].default_value=.77
for name in ['976543','73543a','524437']:
 nt,bs=mat(name);nt.links.new(ramp(nt,noise(nt,12),(.032,.014,.005),(.32,.15,.048)),bs.inputs[0])
nt=s.world.node_tree;sky=next(t for t in nt.nodes if t.type=='TEX_SKY');sky.sun_rotation=3.45;sky.sun_elevation=.41
bg=next(t for t in nt.nodes if t.type=='BACKGROUND')
tex=nt.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=4.6;tex.inputs['Detail'].default_value=6
nt.links.new(nt.nodes.new('ShaderNodeTexCoord').outputs['Normal'],tex.inputs[0])
mix=nt.nodes.new('ShaderNodeMixRGB');nt.links.new(sky.outputs[0],mix.inputs[1]);mix.inputs[2].default_value=(5,5.6,6,1)
r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.52;r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=(.6,.6,.6,1)
nt.links.new(tex.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],mix.inputs[0]);nt.links.new(mix.outputs[0],bg.inputs[0])
font=b.data.fonts.load('C:/Windows/Fonts/msyhbd.ttc')
def sign(text,loc,angle,w):
 b.ops.object.text_add(location=loc,rotation=(math.pi/2,0,angle))
 o=b.context.object;o.data.font=font;o.data.body=text;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.extrude=.016
 b.context.view_layer.update();o.scale*=w/o.dimensions.x
 nt,bs=mat('Letters',(.9,.92,.96));bs.inputs['Emission Color'].default_value=(1,.95,.84,1);bs.inputs['Emission Strength'].default_value=1.3
 o.data.materials.append(b.data.materials['Letters']);b.ops.object.convert(target='MESH');o.name=text
sign('西投·云城犀谷',(-7.2,77.6,84),-math.pi/2,24)
sign('THE  ORIGIN    /    03',(25.33,-12.75,3.74),math.pi,6.1)
# linked crowns
b.data.objects['Canopy'].hide_render=True;b.data.objects['Canopy'].hide_viewport=True
trees=b.data.objects['Landscape'];v=np.empty(len(trees.data.vertices)*3,dtype='f');trees.data.vertices.foreach_get('co',v);trunks=v.reshape(-1,8,3)
meshes=[]
for j in range(4):
 vs=[];fs=[];mi=[]
 for k in range(110):
  a=k*2.4;h=R(-.68,.94);rad=math.sqrt(1-h*h)*R(.27,.94)
  q=Vector((math.cos(a)*rad,math.sin(a)*rad,h))
  for _ in range(62):
   c=q+Vector([R(-.24,.24) for _ in range(3)]);ang=R(0,6.28)
   u=Vector((math.cos(ang),math.sin(ang),R(-1,1)))*.103;w=Vector((-math.sin(ang),math.cos(ang),.45))*.061
   i=len(vs);vs.extend([c-u,c+w,c+u,c-w]);fs.append((i,i+1,i+2,i+3));mi.append(random.choice([0,1,2,3]))
 mesh=b.data.meshes.new('Leaf cluster');mesh.from_pydata(vs,[],fs)
 for c in ['546d2e','6c863a','819744','364d24']:mesh.materials.append(b.data.materials[c])
 mesh.polygons.foreach_set('material_index',mi);meshes.append(mesh)
for trunk in trunks:
 x,y,z=trunk.mean(axis=0);h=trunk[:,2].max()
 if abs(x)>315 or abs(y)>300:continue
 inner=-82<x<100 and -56<y<35
 if inner and x<-70:continue
 o=b.data.objects.new('Grove',random.choice(meshes));s.collection.objects.link(o);o.location=(x,y,h*1.12);r=h*(.31 if inner else .64);o.scale=(r,r,r*1.18);o.rotation_euler.z=R(0,6.28)
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=40;s.cycles.samples=4;s.cycles.use_denoising=True
s.timeline_markers.clear();s.frame_start=1;s.frame_end=3
for i,(key,label,pos,t,l,sh) in enumerate([('Garden','中央庭院',(-87,-11,1.8),(60,1,1.8),15,.205),('Aerial','园区航拍',(-321,193,184),(0,0,26),44,0),('Arcade','商业入口',(12,-5,1.7),(25,-16,1.7),32,.115)],1):
 o=b.data.objects[key];o.name=str(i)+'  '+label;o.location=pos;o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler();o.data.lens=l;o.data.shift_y=sh
 s.timeline_markers.new(label,frame=i).camera=o
 if i==1:s.camera=o
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA'
for i in [1,3,2]:
 s.frame_set(i);s.render.filepath=str(Path('work/shot%d.png'%i).resolve());b.ops.render.render(write_still=True)
s.frame_set(1);s.render.resolution_percentage=100;s.cycles.samples=16;s.render.filepath='//View-'
b.ops.wm.save_as_mainfile(filepath=str(Path('outputs/Origin-Studio.blend').resolve()))
