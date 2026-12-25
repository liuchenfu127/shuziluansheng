import bpy as b
from collections import Counter
s=b.context.scene
c=Counter()
for o in s.objects:
 x,y,z=o.matrix_world.translation
 if o.type=='MESH' and -70<x<15 and 7<y<65 and z<6:c[o.name.split('.')[0],o.active_material.name if o.active_material else '',round(y),round(z,1)]+=1
print(c.most_common(32))
print([o.name for o in s.objects if o.type=='ARMATURE'][:5])
