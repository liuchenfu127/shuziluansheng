import bpy as b,bmesh,math,numpy as np,random
from pathlib import Path
from mathutils import Vector
s=b.context.scene;b.context.preferences.filepaths.save_version=0
exec(Path('work/life.py').read_text(encoding='utf-8-sig').split('pi=math.pi;')[1].split('font=')[0])
glass='163349';blue='1553b2';stone='a09a92';dark='1a2026';pi=math.pi
s.frame_set(235)
layer('21 / Styling')
def part(parent,p,d,c,r=0):
 o=box(p,d,c,r);o.parent=parent;return o
def orb(parent,p,d,c):
 key=(d,c,'sphere')
 if key not in cache:
  bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=16,radius=1)
  for v in bm.verts:v.co=Vector([v.co[i]*d[i]*.5 for i in range(3)])
  m=b.data.meshes.new(c);bm.to_mesh(m);bm.free();m.materials.append(mat(c))
  for f in m.polygons:f.use_smooth=True
  cache[key]=m
 o=add('Trim',cache[key],p);o.parent=parent;return o
actors=[o for o in s.objects if o.name.startswith('Actor ')]
mesh=actors[0].data
bm=bmesh.new();bm.from_mesh(mesh)
for i in range(14):
 bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if .65<v.co.z<1.51],factor=.7,use_axis_x=True,use_axis_y=True,use_axis_z=True)
bm.to_mesh(mesh);bm.free()
# Blend the influence of adjoining joints across contiguous mesh edges
v=np.zeros((len(mesh.vertices),len(actors[0].vertex_groups)))
for vert in mesh.vertices:
 for group in vert.groups:v[vert.index,group.group]=group.weight
e=np.asarray([tuple(edge.vertices) for edge in mesh.edges]);ix=np.r_[e[:,0],e[:,1]];jx=np.r_[e[:,1],e[:,0]]
for _ in range(12):
 w=v.copy();np.add.at(w,ix,v[jx]);v=w/w.sum(axis=1,keepdims=True)
for j,group in enumerate(actors[0].vertex_groups):
 vals=np.round(v[:,j]*50).astype(int)
 for h in np.unique(vals):group.add(np.where(vals==h)[0].tolist(),h/50,'REPLACE')
for i,o in enumerate(actors):
 root=o.parent;sport=root.location.x<-81
 head=next(k for k in root.children if k.name.startswith('Head'))
 shirt=['264368','c66230','d7e3e7','1c6958'][i%4] if sport else ['324054','77645b','435161','204455','778589','55504a'][i%6]
 o.material_slots[1].material=mat(shirt)
 orb(head,(-.011,0,.103),(.218,.188,.125),'251e1d')
 orb(head,(-.075,0,.064),(.108,.179,.168),'251e1d')
 if i%4==0:orb(head,(-.121,0,-.011),(.095,.106,.24),'251e1d')
 for side in [-1,1]:
  orb(head,(.105,side*.036,.016),(.015,.021,.01),'302327')
  orb(head,(.098,side*.037,.036),(.023,.035,.009),'332822')
  orb(head,(-.003,side*.09,.0),(.03,.017,.053),'ba8967')
  for hip in [k for k in root.children if k.name.startswith('Hip') and k.location.y*side>0]:
   knee=next(k for k in hip.children if k.name.startswith('Knee'))
   part(knee,(.055,0,-.439),(.252,.111,.084),'e1dfd6' if sport else '212630',.038)
   part(knee,(.055,0,-.478),(.256,.114,.021),'696965',.009)
  arm=next(k for k in root.children if k.name.startswith('Shoulder') and k.location.y*side>0)
  orb(arm,(0,0,-.103),(.147,.133,.328),shirt)
  if not sport:
   part(root,(.143,side*.071,1.304),(.025,.077,.27),shirt,.008).rotation_euler.x=side*-.25
 part(root,(0,0,1.17),(.283,.394,.528),shirt,.089)
 if not sport:part(root,(.144,0,1.355),(.02,.064,.178),'e9e9dd',.006)
layer('22 / Electric shuttle')
for j,y in enumerate([38,41.55]):
 root=b.data.objects['接驳车 '+str(j+1)]
 for o in list(root.children):
  if abs(o.dimensions.x-10.6)<.001 or abs(o.dimensions.x-10.67)<.001:o.hide_render=True;o.hide_viewport=True
 def bus(x,Y,z,l,w,h,c,r=0):return part(root,(x,Y+y,z),(l,w,h),c,r)
 bus(91,0,1.01,10.6,2.62,1.26,blue,.2)
 bus(91,0,2.49,10.64,2.64,1.83,glass,.14)
 bs=next(n for n in mat(glass).node_tree.nodes if n.type=='BSDF_PRINCIPLED');bs.inputs['Alpha'].default_value=.38;bs.inputs['Roughness'].default_value=.048
 bus(91,0,3.27,10.62,2.63,.24,dark,.087)
 bus(91,0,1.52,10.65,2.65,.16,dark,.075)
 bus(96.31,0,3.02,.10,2.58,.39,dark,.046)
 bus(96.03,0,1.74,.49,2.48,.23,'252931',.08)
 bus(95.99,0,1.89,.28,2.31,.045,'657886',.018)
 bus(96.37,0,1.27,.06,2.36,.07,'aebac3',.025)
 bus(96.355,0,1.16,.095,1.05,.18,dark,.045)
 bus(96.409,0,1.165,.018,.13,.145,'b6c2c9',.008)
 for k in [-1,1]:
  bus(96.23,k*1.21,2.28,.16,.15,1.49,dark,.034)
  bus(91,k*1.304,2.87,10.43,.03,.054,'586879')
  bus(91,k*.71,3.07,9.84,.043,.045,'f1e5cf+')
  for a in range(9):
   x=86.32+a*1.03
   bus(x,k*.76,1.84,.23,.72,.76,'345471',.086)
   bus(x+.07,k*.76,2.21,.24,.51,.22,'536377',.081)
   bus(x+.26,k*.76,1.52,.6,.72,.12,'203857',.055)
   if a%2==0:bus(x,k*.39,2.3,.042,.042,1.83,'e4ac43')
  for a in range(12):
   bus(96.39,k*(.55+a*.05),.87,.025,.032,.069,'a9cbd6')
  for x in [88,94.3]:
   for a in range(17):
    u=pi*a/16
    bus(x+.604*math.cos(u),k*1.345,.7+.604*math.sin(u),.141,.084,.068,dark,.016).rotation_euler.y=pi/2-u
   for a in range(10):
    u=2*pi*a/10
    orb(root,(x+.225*math.cos(u),y+k*1.426,.7+.225*math.sin(u)),(.064,.045,.064),'171c24')
 bus(95.41,.72,1.73,.38,.65,.98,'222834',.105)
 orb(root,(95.52,y+.72,2.23),(.23,.207,.282),'ab7f65')
 orb(root,(95.52,y+.72,2.326),(.243,.212,.121),'211f1b')
 orb(root,(95.51,y+.72,1.903),(.307,.456,.477),'2b4965')
 for k in [-1,1]:
  bus(95.7,.72+k*.18,1.936,.39,.097,.11,'435069',.04)
car=b.data.objects['CarConcept | Eric Chadwick'];car.location.y=32.9
for o in b.data.objects:
 if any(n in o.name.lower() for n in ['khronos','3dcommerce','license plate','emblem']):o.hide_render=True;o.hide_viewport=True
s.frame_set(185)
s.render.filepath='//Assets-'
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
s.render.resolution_percentage=40;s.cycles.samples=5
for i in [185,92,234,340]:
 s.frame_set(i);s.render.filepath='//../work/test%d.png'%i;b.ops.render.render(write_still=True)
