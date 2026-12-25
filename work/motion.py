import bpy as b,math
from mathutils import Vector
s=b.context.scene;b.context.preferences.filepaths.save_version=0
for o in s.objects:
 if o.name.startswith('09 ') and o.parent==None and o.location.y<36.2:o.location.y-=2.2
 if o.name=='5':o.location.y-=2.2
 if o.parent and o.parent.name=='接驳车 1' and abs(o.location.z-.7)<.01:
  o.animation_data_clear();o.rotation_euler.y=0
  for t,a in [(135,0),(179,4.95),(211,6)]:
   o.rotation_euler.z=-a/.565;o.keyframe_insert('rotation_euler',frame=t)
for o in list(s.objects):
 if o.parent and o.name.startswith('11 ') and abs(o.dimensions.x-.048)<.001:
  w=min([w for w in s.objects if w.parent==o.parent and abs(w.location.z-.7)<.01 and w.name.startswith('09 ')],key=lambda w:(w.location-o.location).length)
  pos=o.location.copy();o.parent=w;o.location=Vector((pos.x-w.location.x,pos.z-w.location.z,w.location.y-pos.y))
for name in ['Film ff4c19+','Film fff4db+']:
 m=b.data.materials.get(name)
 if m:next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=2.4
for t in range(10,135):
 s.frame_set(t);c=s.camera
 if 60.5<c.location.y<61.4:print('passage',t,c.location[:],flush=True)
s.frame_start=10;s.frame_set(10)
s.render.use_persistent_data=True
b.ops.wm.save_as_mainfile(filepath=b.data.filepath)
s.render.resolution_percentage=32;s.cycles.samples=2
for t in range(10,260,5):
 s.frame_set(t);s.render.filepath='//../work/m%03d.png'%t;b.ops.render.render(write_still=True)
