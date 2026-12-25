import bpy as b
from mathutils import Vector
from pathlib import Path
b.context.preferences.filepaths.save_version=0
s=b.context.scene
a=b.data.objects['04 池畔望主楼'];a.name='04 商业外摆'
c=a.copy();c.data=a.data.copy();s.collection.objects.link(c);c.name='05 镜池倒影'
c.location=(-17,-22,1.6);c.rotation_euler=(Vector((3,55,6))-c.location).to_track_quat('-Z','Y').to_euler()
c.data.shift_y=.012;c.data.lens=24
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
for m in s.timeline_markers:
 if m.frame==330:m.camera=c
s.camera=c;s.cycles.samples=10;s.render.resolution_percentage=75;s.render.filepath='//Reflection.png'
b.ops.render.render(write_still=True)
