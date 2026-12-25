import bpy as b, pathlib, numpy as np
for p in pathlib.Path('work').glob('*.blend'):
 with b.data.libraries.load(str(p.resolve()),link=False) as (a,d):
  print(p,a.objects[:10]);d.objects=a.objects
 for o in d.objects[:4]:print(o.name,o.type,o.dimensions[:])
v=[];f=[]
for l in open('work/human.obj'):
 if l.startswith('v '):v.append(list(map(float,l.split()[1:])))
 if l.startswith('g '):grp=l.strip()[2:]
 if l.startswith('f ') and grp=='body':f.extend(int(i.split('/')[0])-1 for i in l.split()[1:])
v=np.array(v)[np.unique(f)]
print(len(v),v.min(0),v.max(0))
for h in range(-8,9):
 q=v[abs(v[:,1]-h)<.25]
 if len(q):print(h,q[:,0].max().round(2),q[:,2].min().round(2),q[:,2].max().round(2))
