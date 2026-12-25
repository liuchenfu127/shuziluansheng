import bpy as b
from pathlib import Path
from mathutils import Vector
s=b.context.scene
b.context.preferences.filepaths.save_version=0
s.frame_set(1);o=s.camera;o.location=(-70,-5,1.75);o.rotation_euler=(Vector((55,0,1.75))-o.location).to_track_quat('-Z','Y').to_euler();o.data.lens=12.6;o.data.shift_y=.202
b.ops.mesh.primitive_cube_add(location=(-38,-19,.267));t=b.context.object;t.dimensions=(69,46,.225);t.data.materials.append(b.data.materials['81aa65'])
for o in s.objects:
 if o.name.startswith('THE  ORIGIN'):o.scale*=.48;o.location.y=-12.64
 if o.name.startswith('西投'):o.scale*=.82
b.ops.object.light_add(type='AREA',location=(22,-10,3.2));o=b.context.object;o.data.energy=330;o.data.size=6;o.data.color=(1,.78,.57);o.rotation_euler=(Vector((25,-17,1))-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.select_all(action='DESELECT')
s.frame_set(2);s.camera.data.lens=40
s.frame_set(1)
s.cycles.samples=12
s.render.filepath='//Studio-'
b.ops.wm.save_as_mainfile(filepath=b.data.filepath)
for i in [1,3,2]:
 s.frame_set(i);print(i,s.camera.name,flush=True)
 s.render.filepath=str(Path('outputs/Studio-%d.png'%i).resolve());b.ops.render.render(write_still=True)
