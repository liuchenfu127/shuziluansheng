src0=open('work/isles.py',encoding='utf-8-sig').read()
exec(src0[:src0.index('for pts')].replace('28 | 新庭园与坡道','29 | 林下花园'))
exec(src0[src0.index('def path'):src0.index('path([(')].replace('.509+random.random()*.0001','.515'))
for o in list(s.objects):
 if o.name.startswith(('复层花境','花境叶丛')):hide(o)
path([(-69,14),(-75,14),(-80,11),(-85,9)],2.25)
path([(-65,-12),(-60,-10),(-55,-7.5)],2.6)
path([(-90,-15),(-91,-8),(-93,-1),(-94,4)],2.3)
path([(-67,5),(-69,1),(-73,-9)],2.25)
from mathutils.bvhtree import BVHTree
path([(-70,14),(-68,14),(-65,14)],2.25)
path([(-77,1),(-75,1.5),(-74,2)],2.28)
path([(-68,4),(-68,6),(-69,8)],2.4)
path([(-65,-12),(-63,-11),(-61,-10)],2.65)
path([(-94,4),(-93,3),(-92,2)],2.6)
ink=mat('织物靛蓝',(.016,.029,.052),.84);tan=mat('鞍棕皮革',(.19,.067,.024),.46)
actors=[o for o in s.objects if o.name.startswith('Actor ') and o.parent]
for i,o in enumerate(actors):
 if i%3:continue
 def part(n,p,size,m,bv):
  ob=box(n,p,size,m,0,bv);ob.parent=o.parent
 m=ink if i%2 else tan
 part('通勤背包',(-.161,0,1.255),(.142,.324,.408),m,.055)
 part('外袋',(-.237,0,1.19),(.046,.257,.168),m,.021)
 part('拉链',(-.26,0,1.245),(.006,.226,.009),brass,.002)
 for j in [-1,1]:part('肩带',(-.033,.118*j,1.466),(.24,.048,.035),m,.015)
print('actors',len(actors))
verts=[];faces=[]
for o in list(s.objects):
 if o.name.startswith('白麻步道') and not o.hide_render:
  j=len(verts);verts.extend([o.matrix_world@v.co for v in o.data.vertices]);faces.extend([tuple(j+i for i in p.vertices) for p in o.data.polygons])
tree=BVHTree.FromPolygons(verts,faces)
ms=[mat('花园 '+str(i),c) for i,c in enumerate([(.026,.068,.012),(.068,.15,.024),(.16,.23,.042),(.24,.28,.085),(.72,.55,.28),(.74,.67,.53),(.47,.21,.36)])]
v=[];f=[];ix=[]
for X,Y in [(-54,9),(-60,10),(-65,8),(-60,-3),(-57,1),(-48,5),(-75,6),(-80,-2),(-86,0),(-77,-12),(-88,13),(-85,-5),(-64,-6),(-70,10)]:
 for j in range(22):
  a=random.random()*6.28;x=X+random.uniform(-3,3);y=Y+random.uniform(-1.55,1.55);r=random.uniform(.45,1.36);h=random.uniform(.24,1.12);col=random.randrange(3)
  if tree.find_nearest((x,y,.51))[3]<.6:continue
  for k in range(460):
   t=random.random()*6.28;q=random.random()**.5;u=x+q*r*cos(t);w=y+q*r*sin(t)*.8
   if tree.find_nearest((u,w,.51))[3]<.18:continue
   z=.485+h*(1-q*q)**.55*random.uniform(.78,1.05);t=random.random()*6.28;dx=.099*cos(t);dy=.099*sin(t);i=len(v)
   v.extend([(u-dx,w-dy,z-.09),(u+dy*.49,w-dx*.49,z),(u+dx,w+dy,z+.052),(u-dy*.49,w+dx*.49,z)]);f.append((i,i+1,i+2,i+3));ix.append(4+j%3 if h<.58 and k%9==0 else col+random.randrange(2))
mesh('自然群植',v,f,ms,ix)
s.frame_set(330)
b.ops.wm.save_as_mainfile(filepath=str(out/'Origin-Grove.blend'),compress=True)
s.render.resolution_percentage=45;s.cycles.samples=4;s.render.filepath='//Grove.png';b.ops.render.render(write_still=True)
