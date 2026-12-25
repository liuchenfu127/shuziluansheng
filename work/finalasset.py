import bpy as b
from pathlib import Path
s=b.context.scene;b.context.preferences.filepaths.save_version=0
text=b.data.texts.new('CREDITS');text.write(Path('outputs/Assets-Credits.md').read_text(encoding='utf-8-sig'))
for actor in [o for o in s.objects if o.name.startswith('Actor ')]:
 for shoulder in actor.parent.children:
  if not shoulder.name.startswith('Shoulder'):continue
  elbow=next(c for c in shoulder.children if c.name.startswith('Elbow'))
  sleeve=next(c for c in shoulder.children if c.name.startswith('Trim'))
  cuff=sleeve.copy();sleeve.users_collection[0].objects.link(cuff);cuff.parent=elbow;cuff.location=(0,0,-.122);cuff.scale=(.73,.78,.97)
  hand=sleeve.copy();hand.data=sleeve.data.copy();hand.data.materials[0]=actor.material_slots[0].material;sleeve.users_collection[0].objects.link(hand);hand.parent=elbow;hand.location=(0,0,-.3);hand.scale=(.58,.56,.42)
print('counts',len([o for o in s.objects if o.name.startswith('Actor ')]),len([o for o in s.objects if o.name.startswith(('jacaranda_tree','tree_small_02'))]),[i.name for i in b.data.images if i.source=='FILE' and not i.packed_file],flush=True)
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
s.cycles.samples=9;s.render.resolution_percentage=100
for i in [185,92,340]:
 s.frame_set(i);s.render.filepath='//Assets-%d.png'%i;b.ops.render.render(write_still=True)
