import bpy as b
s=b.context.scene
c=s.camera;c.data.type='ORTHO';c.data.ortho_scale=410;c.data.shift_y=0;c.location=(0,0,240);c.rotation_euler=(0,0,0)
print([(o.name,tuple(round(x,1) for x in o.location)) for o in s.objects if o.type=='LIGHT'][:5])
print([o.name for o in s.objects if o.name.startswith('P')][:15])
s.render.resolution_percentage=50;s.cycles.samples=2;s.render.filepath='//../work/top.png';b.ops.render.render(write_still=True)
