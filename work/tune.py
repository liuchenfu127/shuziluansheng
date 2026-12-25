import bpy as b
s=b.context.scene
b.context.preferences.filepaths.save_version=0
for m in ['办公暖光','会议室']:
 p=next(n for n in b.data.materials[m].node_tree.nodes if n.type=='BSDF_PRINCIPLED')
 q=p.inputs['Emission Strength'];q.default_value*=.7;q.keyframe_insert('default_value',frame=332)
for x,y,w in [(-42,-24,22),(22,3,15)]:
 a=b.data.lights.new('景观柔光','AREA');a.size=w;a.color=(.88,.96,1)
 for i,e in enumerate([0,0,2400]):a.energy=e;a.keyframe_insert('energy',frame=330+i)
 o=b.data.objects.new('草坪补光',a);s.collection.objects.link(o);o.location=x,y,13
s.frame_set(332)
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
s.render.resolution_percentage=60;s.cycles.samples=6;s.render.filepath='//Lumen-Night.png';b.ops.render.render(write_still=True)
