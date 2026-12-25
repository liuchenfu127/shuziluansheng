import bpy as b,bmesh,numpy as np,math,random
from pathlib import Path
from mathutils import Vector
s=b.context.scene;s.frame_end=259;s.render.fps=25
B=b.data.objects['P1_1'];m=B.data
v=np.empty(len(m.vertices)*3,dtype='f');m.vertices.foreach_get('co',v);arr=v.reshape(-1,8,3)*np.array(B.scale)+np.array(B.location)
vs=[];fs=[];ids=[]
for j,q in enumerate(arr):
 lo=q.min(0);hi=q.max(0)
 boxes=[q]
 if lo[2]<8.73 and hi[0]>19.45 and lo[0]<49.9:
  boxes=[]
  for a,d in [(lo[0],min(hi[0],19.45)),(max(lo[0],49.9),hi[0])]:
   if d>a+.0001:
    t=q.copy();t[:,0]=np.clip(q[:,0],a,d);boxes.append(t)
 for t in boxes:
  k=len(vs);vs.extend((t-np.array(B.location))/np.array(B.scale))
  for p in m.polygons[j*6:j*6+6]:fs.append(tuple(k+i-8*j for i in p.vertices));ids.append(p.material_index)
new=b.data.meshes.new('P1 Atrium');new.from_pydata(vs,[],fs)
for ma in m.materials:new.materials.append(ma)
new.polygons.foreach_set('material_index',ids);B.data=new
for o in list(b.data.collections['08 大堂独立内景'].objects):
 o.location=(34.67+o.location.x,76+o.location.y,.30+(o.location.z+55)*.9)
 if o.type=='MESH':o.scale.z*=.9
 if o.type=='LIGHT':o.data.energy*=.62
b.data.collections['08 大堂独立内景'].name='08 主楼双层大堂'
exec("cache={};M={}\n"+Path('work/life.py').read_text(encoding='utf-8-sig').split('cache={};M={}')[1].split("layer('07")[0].replace("def layer","pi=math.pi\ndef layer"))
layer('10 首层通廊')
x=34.67
def key(o,t,p):
 o.location=p;o.keyframe_insert('location',frame=t)
def cam(i,name,p,q,l):
 camera(i,name,p,q,l);return s.timeline_markers.get(name) if False else next(m.camera for m in s.timeline_markers if m.frame==i)
def shot(a,d,name,p,end,q,l):
 o=cam(a,name,p,q,l);key(o,a,p);key(o,d,end);return o
for side in [-1,1]:
 box((x+side*9,60.95,4.37),(12.55,.06,8.22),'182c39')
 box((x+side*9,91,4.37),(12.55,.15,8.3),'354859')
 box((x+side*1.65,92,4.3),(3.3,.15,8.4),white)
 for k in range(8):
  box((x+side*(2.8+1.76*k),60.86,4.37),(.065,.12,8.2),dark)
 for y in [64,69,74]:
  box((x+side*14.82,y,3.95),(.1,.09,7.2),led)
 for dx in [0,1.5,2.95]:
  o=box((x+side*dx,60.86,2.12),(.055,.1,3.62),dark)
  for t,delta in [(1,3),(10,0),(24,0),(54,3),(135,3)]:key(o,t,(x+side*(dx+delta),60.86,2.12))
 pane=box((x+side*1.5,60.92,2.12),(2.94,.022,3.6),'82b9c8')
 bs=next(n for n in pane.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');bs.inputs['Alpha'].default_value=.21
 for t,delta in [(1,3),(10,0),(24,0),(54,3),(135,3)]:key(pane,t,(x+side*(1.5+delta),60.92,2.12))
box((x,60.95,6.23),(5.6,.12,4.46),'354859')
box((x,59.35,4.05),(12,3.55,.3),dark,.05)
word('THE ORIGIN',(x,57.55,4.1),.37,led)
box((x,59,.23),(12,4,.14),'adaaa2')
for j in [-4,0,4]:box((x+j,59.4,3.88),(.05,3,.035),led)
for y in [66,74]:light((x,y,7.7),6,800)
for dx in [-11,-7,0,7,11]:
 box((x+dx,61.2,8.53),(8,.36,.35),white)
box((x,77,8.65),(31,32,.2),white)
for dx in [1,3,8,10]:
 box((x+dx,91.7,1.7),(1.83,.1,2.8),'839096')
 box((x+dx,91.61,1.7),(.023,.06,2.8),dark)
layer('11 接驳车细节')
for j,y in enumerate([38,41.55]):
 root=add('接驳车 '+str(j+1),None,(0,0,0));wheels=[]
 for o in list(b.data.collections['09 接驳区'].objects):
  if abs(o.location.y-y)<1.72 and o.location.x>84:
   o.parent=root
   if abs(o.location.z-.7)<.01:wheels.append(o)
 def detail(p,d,c,r=0):
  o=box(p,d,c,r);o.parent=root
 for k in [-1,1]:
  for i in range(11):detail((91+i*.23,y+k*.73,3.74),(.08,.21,.034),dark)
  detail((96.37,y+k*.76,1.12),(.06,.89,.058),'acb7bc')
  detail((91,y+k*1.327,1.48),(9.7,.024,.048),white)
  for i in range(6):detail((96.386,y+k*.52,.83+i*.05),(.03,.7,.021),dark)
  for i in [87,92]:
   detail((i,y+k*1.351,1.52),(1.23,.03,2.12),glass)
   detail((i,y+k*1.375,1.52),(.05,.02,2.1),'939ea2')
  for i in [88,94.3]:
   for a in range(8):
    t=a*math.pi/4;detail((i+.22*math.cos(t),y+k*1.432,.7+.22*math.sin(t)),(.048,.04,.048),'d2d3d0')
  for a in range(8):
   detail((96.393,y+k*(.66+a*.06),.98),(.04,.025,.073),led)
 if j==0:
  for t in [1,135,179,211,259]:
   distance=-6 if t<=135 else -1.05 if t==179 else 0
   key(root,t,(distance,0,0))
   for o in wheels:
    o.rotation_euler.y=-distance/.565;o.keyframe_insert('rotation_euler',frame=t)
layer('12 球场视觉')
cyl((-90,47,.59),3.43,.022,'134b91')
for j,ch in enumerate('西投云城犀谷'):
 a=(j-2.5)*.405
 o=word(ch,(-90+1.29*math.cos(a),47-1.29*math.sin(a),.61),.39,white)
 o.rotation_euler=(0,0,-pi/2-a)
for i in [-1,0,1]:
 o=box((-90+i*.37,47,.62),(.21,1.15,.013),white);o.rotation_euler.z=.51
for name in ['Film 1452ac','Film 152839','216aab','Film b4afa7','Film 134b91']:
 m=b.data.materials.get(name)
 if not m:continue
 nt=m.node_tree;bs=next(t for t in nt.nodes if t.type=='BSDF_PRINCIPLED')
 n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=132
 bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Distance'].default_value=.001 if 'Film' in name else .007
 nt.links.new(n.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],bs.inputs['Normal'])
 if name=='Film 152839':bs.inputs['Roughness'].default_value=.067
layer('13 运镜')
shot(10,134,'自动门至前台',(x,50,1.91),(x,72,1.91),(x,83,3.6),22)
shot(135,209,'车辆入站',(111,34,1.65),(109,33,1.65),(92,40,3.05),32)
shot(210,259,'球场横移',(-97,45.4,2.54),(-97,48,2.54),(-70,46,4.7),20)
s.frame_set(8);s.camera.location=(x,63,1.82)
s.frame_set(100);s.render.filepath='//Tour-';s.cycles.samples=10
b.ops.file.pack_all();b.ops.wm.save_as_mainfile(filepath=str(Path('outputs/Origin-Tour.blend').resolve()))
s.cycles.samples=3;s.render.resolution_percentage=31
for i in [15,71,103,202,235]:
 s.frame_set(i);s.render.filepath='//../work/t%d.png'%i;b.ops.render.render(write_still=True)
