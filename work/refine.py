import bpy as B,random,math,bmesh
from pathlib import Path
from mathutils import Vector
s=B.context.scene
B.context.preferences.filepaths.save_version=0
B.ops.object.select_all(action='DESELECT')
src=Path('work/v3.py').read_text(encoding='utf-8-sig')
exec(Path('work/model.py').read_text(encoding='utf-8-sig').split("group('site'")[0])
pick=random.choice;R=random.uniform
exec(src[src.index('def tower'):src.index('exec("tower')].replace('skin(x-w/2+13,z-11,81,d-24','skin(x-w/2+21,z-11,63,d-24').replace('range(25)','range(19)').replace('x-w/2-26','x-w/2-10'))
for o in list(s.objects):
 if o.name.startswith(('P1_','bridge','西投','Cube','Meadow')):B.data.objects.remove(o,do_unlink=True)
tower('P1_1','一期 1#',754,197,220,92,23)
tower('P1_2_1','一期 2-1#',498,186,162,68,9)
for i in range(2):tower('P1_2_2'+('E' if i else 'W'),'一期 2-2#'+('东' if i else '西'),458+i*82,284,80,67,4)
def mat(c):
 m=B.data.materials.get(c)
 if not m:
  m=B.data.materials.new(c);m.use_nodes=True
  bs=next(t for t in m.node_tree.nodes if t.type=='BSDF_PRINCIPLED')
  bs.inputs[0].default_value=[(i/255)**2.2 for i in bytes.fromhex(c)]+[1]
 return m
def box(x,y,z,w,d,h,c):b(650+3*x,430-3*y,z,w*3,d*3,h,c)
group('bridge','西园七路 · 连廊')
box(-13,80,8.4,23,16,4,'264760')
for z in [8,8.6,12.3]:box(-13,80,z,23,16.6,.28,'ced4d6')
for i in range(16):box(-24+i*1.44,80,8.6,.08,16.1,3.8,'273944')
for j in range(110):box(-24+j*.2,80,7.85,.075,16,.16,'526575')
group('Plaza','入口与轴线')
for j in range(9):box(-24+j*2.7,66,.165,1.08,77,.04,'797e81' if j%2 else 'b3b6b4')
for j in range(6):box(25,-.5+j*2,.21,178,.82,.04,'899193')
box(-13,103,.23,18,2,.54,'262d31')
box(-13,104.7,.17,21,1.45,.16,'12232b')
box(-13,102,.23,20,2.5,.5,'81aa65')
group('Court','蓝色篮球场')
box(-90,47,.48,16,29,.055,'216aab')
for a in [-1,1]:
 box(-90+a*7.45,47,.54,.08,28,.02,white)
 box(-90,47+a*14,.54,15,.08,.02,white)
 box(-90,47+a*11,.54,5,5.9,.02,'549fcb')
 box(-90,47+a*14,.56,.14,.14,3.7,white)
 box(-90,47+a*13.2,3.34,1.85,.12,1.12,'e2edf5')
box(-90,47,.54,15,.08,.02,white)
group('Roof','机电格栅')
for X,Y,H in [(34.66,77.66,96.25),(-50.66,81.33,39.7),(33.75,-85.33,74.3)]:
 for side in [-1,1]:
  for j in range(10):box(X+side*17,Y-5+j*.99,H+.25,6,.72,.59,'808e96')
exec(src[src.index('for id,(label'):src.index('bm=bmesh')])
for o in s.objects:
 if o.name.startswith('P1_'):
  h={23:96.25,9:39.7,4:17.95}[o['estimated_levels']]
  o['plan_height_m']=h;k=(h-.2)/(o['estimated_levels']*4.1);o.scale.z=k;o.location.z=.2+(o.location.z-.2)*k
def obj(name,c):
 o=B.context.object;o.name=name;o.data.materials.append(mat(c));return o
for x in [-23,-3.5]:
 for y in [73,80,87]:
  B.ops.mesh.primitive_cylinder_add(vertices=32,radius=.47,depth=8,location=(x,y,4));obj('连廊圆柱','bfc4c2')
for y in [47,60,-1+35]:
 B.ops.mesh.primitive_torus_add(major_radius=1.8 if y==47 else .25,minor_radius=.04,location=(-90,y,.56 if y==47 else 3.48));obj('球场','dae5eb')
def poly(name,points,z,c):
 m=B.data.meshes.new(name);m.from_pydata([(x,y,z) for x,y in points],[],[tuple(range(len(points)))]);m.materials.append(mat(c));o=B.data.objects.new(name,m);s.collection.objects.link(o)
poly('花岗岩步道',[(-70,-43),(0,-43),(0,15),(-70,15)],.43,'c9c9bf')
poly('梯形草坪',[(-65,-39),(-9,-39),(-33,1),(-65,-13)],.46,'81aa65')
poly('三角镜池',[(-6,-39),(-6,9),(-31,2)],.465,'091727')
bs=next(n for n in mat('091727').node_tree.nodes if n.type=='BSDF_PRINCIPLED');bs.inputs['Metallic'].default_value=.91;bs.inputs['Roughness'].default_value=.033
for j in range(4):
 x=-69-j*6
 poly('花岛',[(x,-14),(x+4,-8),(x+1,19),(x-3,14)],.47,'81aa65')
font=B.data.fonts.load('C:/Windows/Fonts/msyhbd.ttc')
def sign(t,p,w,ang):
 B.ops.object.text_add(location=p,rotation=(math.pi/2,0,ang));o=B.context.object;o.data.font=font;o.data.body=t;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.extrude=.024;B.context.view_layer.update();o.scale*=w/o.dimensions.x;o.data.materials.append(mat('dae5eb'));B.ops.object.convert(target='MESH');o.name=t
sign('THE ORIGIN    西投·云城犀谷',(-13,103.5,1.37),15,math.pi)
sign('西投·云城犀谷',(-2.28,77.67,94.1),22,-math.pi/2)
sign('西投·云城犀谷',(34.7,93.24,94.1),23,math.pi)
sign('MANNER',(2,62,3.2),4,0)
s.frame_end=6
for i,name,p,t,l,shift in [(4,'镜池',(-27,-1,1.48),(25,77,35),23,.055),(5,'主入口',(-13,122,3.2),(-13,80,5),33,.022),(6,'鸟瞰',(-220,-203,240),(0,0,23),43,0)]:
 cam=B.data.cameras.new(name);o=B.data.objects.new(name,cam);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler();cam.lens=l;cam.shift_y=shift;cam.clip_end=3000;s.timeline_markers.new(name,frame=i).camera=o
s['项目定位']='AI+文化 | 西湖AI影视谷实体载体';s['资料口径']='用户提供：约16.56万平方米，68.45亩。服务平台：云ZONE、崋雲堂。'
s.frame_set(6);s.render.filepath='//Origin-'
B.ops.wm.save_as_mainfile(filepath=str(Path('outputs/Origin-Campus.blend').resolve()))
s.render.resolution_percentage=40;s.cycles.samples=4
for i in [4,5,6]:
 s.frame_set(i);s.render.filepath=str(Path('work/c%d.png'%i).resolve());B.ops.render.render(write_still=True)
