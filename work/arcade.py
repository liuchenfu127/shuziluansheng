src=open('work/court.py',encoding='utf-8-sig').read()
exec(src[:src.index('stone=mat')].replace('24 | 庭院精修','28 | 新庭园与坡道'))
wood=mat('烟熏橡木',(.24,.096,.035));slate=mat('砾灰',(.17,.19,.21));pale=mat('浅麻石',(.61,.62,.59));lamp=d.materials['暖白'];brass=mat('黄铜',(.45,.24,.08),.28,.72)
def hide(o):o.hide_render=True;o.hide_set(True)

import bmesh
black=mat('石墨',(.041,.048,.053))
for o in list(s.objects):
 x,y,z=o.location
 if o.name.startswith(('碎石庭','玄武岩砾石','车道','坡道侧墙')) or (o.name.startswith('细部') and 57<x<81 and abs(z-.61)<.06):hide(o)
 if o.name.startswith('tree_small') and 55<x<82 and min(abs(y+.6),abs(y-20.6))<3:hide(o)

A=Vector((-44,14,.48));B=Vector((-33,5.65,.48));C=Vector((-10,12.8,.48))
mesh('碎石庭',[A,B,C],[(0,1,2)],[black])
v=[];f=[]
for i in range(17000):
 a=random.random();h=random.random()
 if a+h>1:a,h=1-a,1-h
 x,y,z=A+a*(B-A)+h*(C-A);r=random.uniform(.025,.074);l=len(v)
 v.extend([(x-r,y,z),(x,y-r,z),(x+r,y,z),(x,y+r,z),(x,y,z+r*.65)])
 for j in range(4):f.append((l+j,l+(j+1)%4,l+4))
mesh('玄武岩砾石',v,f,[mat('岩粒',(.056,.061,.068))])

tree=next(o for o in s.objects if o.name.startswith('tree_small') and o.type=='MESH' and len(o.data.polygons)>1000000)
def sap(x,y):
 o=tree.copy();cl.objects.link(o);o.hide_render=False;o.hide_viewport=False;o.location=x,y,.52;o.rotation_euler.z=random.random()*6
 k=random.uniform(6,8)/max(.1,max(v.co.z for v in tree.data.vertices));o.scale=(k*.54,k*.54,k)
 box('树篦',(x,y,.53),(1.36,1.36,.02),slate)

for x in range(-31,-8,4):sap(x,4.06+(x+31)*.28)
for x,y in [(-57,6),(-48,1),(-73,-3),(-90,-6),(-61,-2),(-76,6)]:sap(x,y)
leaf=[mat('绿篱'+str(i),c) for i,c in enumerate([(.032,.086,.015),(.096,.16,.028),(.18,.22,.036),(.32,.09,.026)])]
v=[];f=[];ids=[]
for X,Y in [(-56,5),(-47,1),(-74,-3),(-90,-6),(-61,-2),(-76,6),(-51,9),(-67,2),(-80,-11),(-37,10)]:
 if X==-37:continue
 box('复层花境',(X,Y,.466),(5,2,.1),leaf[0])
 for j in range(5000):
  u=random.uniform(-2.45,2.45);w=random.uniform(-.98,.98);z=.52+(.46+.17*sin(u*3))*(1-w*w)*(1-(u/2.5)**4)+random.uniform(-.05,.09)
  x=X+u;y=Y+w;k=len(v);a=random.random()*6.28;dx=.084*cos(a);dy=.084*sin(a)
  v.extend([(x-dx,y-dy,z),(x+dy*.45,y-dx*.45,z+.04),(x+dx,y+dy,z+.115),(x-dy*.45,y+dx*.45,z+.04)]);f.append((k,k+1,k+2,k+3));ids.append(random.choice([0,1,1,2,3 if u>1 else 0]))
mesh('花境叶丛',v,f,leaf,ids)
for key in ['site','Plaza']:
 o=d.objects[key];bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
 for axis,t in [(0,57),(0,81),(1,-3.4),(1,2.2),(1,17.8),(1,23.4)]:
  n=Vector((0,0,0));n[axis]=1
  bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=n*t,plane_no=n,dist=.0001)
 kill=[]
 for p in bm.faces:
  x,y,z=p.calc_center_median()
  if 57<x<81 and min(abs(y+.6),abs(y-20.6))<2.8 and z<1:kill.append(p)
 print(key,len(kill));bmesh.ops.delete(bm,geom=kill,context='FACES');bm.transform(o.matrix_world.inverted());bm.to_mesh(o.data);bm.free()
for y in [-.6,20.6]:
 box('下沉车道',(69,y,-1.05),(24.21,5.6,.1),black).rotation_euler.y=-math.atan(3.2/24)
 box('接坡',(87,y,.55),(12,5.6,.1),black)
 for sign in [-1,1]:
  box('挡墙',(69,y+sign*2.82,-.85),(24,.23,3.96),slate)
  box('压顶',(69,y+sign*2.82,1.14),(24,.26,.06),pale)
  for i in range(13):
   x=79-i*1.58
   a=Vector((x,y,.64+(x-81)/7.5));h=a+Vector((-1.1,sign*2.61,-1.1/7.5))
   q=box('反光漆',(a+h)/2,(.072,.072,(h-a).length),brass);q.rotation_euler=(h-a).to_track_quat('Z','Y').to_euler()
 box('地库暗门',(57,y,-1.2),(.2,5.6,3.1),black)
 box('入口过梁',(57,y,.56),(.6,5.8,.46),slate)
 box('地库灯',(57.35,y,.31),(.12,5,.07),lamp)
for x in [63,70,77,84]:
 for i in range(22):
  for z in [1.66,2.16,2.66]:
   box('陈列罐',(x-2.68+i*.25,-16.59,z),(.15,.17,.24),random.choice([wood,slate,brass,pale]))
 for j in [-2,0,2]:
  box('灯箱',(x+j,-16.5,3.28),(1.78,.14,.65),black)
  for i in range(4):box('菜单',(x+j,-16.42,3.1+i*.1),(random.uniform(.65,1.46),.01,.016),lamp)
  box('吧椅',(x+j,-13.7,1.05),(.46,.42,.09),wood)
  box('椅脚',(x+j,-13.7,.75),(.08,.08,.6),brass)
exec(src[src.index('def camera('):src.index('cam=camera(')])
cam=camera('09 坡道核查',(106,26,22),(69,9,0),33,0)
s.frame_set(330);s.camera=d.objects['06 园林']
b.ops.wm.save_as_mainfile(filepath=str(out/'Origin-Arcade.blend'),compress=True)
s.render.resolution_percentage=40;s.cycles.samples=3;s.render.use_persistent_data=True
for i,c in enumerate([s.camera,cam]):
 next(m for m in s.timeline_markers if m.frame==330).camera=c;s.camera=c;s.render.filepath='//Arcade%d.png'%i;b.ops.render.render(write_still=True)
