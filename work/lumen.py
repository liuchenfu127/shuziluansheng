src=open('work/court.py',encoding='utf-8-sig').read()
exec(src[:src.index('stone=mat')].replace('24 | 庭院精修','26 | 雨霁 · 灯光及空间'))
def bs(m):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def keys(q,values):
 for i,v in enumerate(values):q.default_value=v;q.keyframe_insert('default_value',frame=330+i)
def lit(n,c,v):
 m=mat(n,tuple(x*.28 for x in c));p=bs(m);p.inputs['Emission Color'].default_value=(*c,1);keys(p.inputs['Emission Strength'],[.03,v*.43,v]);return m
keys(bs(d.materials['冰蓝']).inputs['Emission Strength'],[0,.62,1.65])
keys(bs(d.materials['暖白']).inputs['Emission Strength'],[.03,1.3,2.2])
m=d.materials['264760'];nt=m.node_tree;p=bs(m);mix=nt.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.36
nt.links.new(p.outputs[0],mix.inputs[1]);nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL').inputs[0])
ms=[mat('窗间墙',(.038,.06,.09)),mat('远景蓝灰玻璃',(.056,.11,.16),.21,.54),lit('城市灯火',(1,.67,.34),.65),lit('办公暖光',(1,.61,.29),3.3),lit('会议室',(1,.86,.62),2.2),lit('吊灯',(1,.82,.54),6),mat('立柱',(.27,.24,.21)),mat('百叶',(.16,.17,.19))]
v=[];f=[];ids=[]
for o in list(s.objects):
 city=o.name=='site'
 if not city and not o.name.startswith(('P1_','P2_')):continue
 for face in o.data.polygons:
  if abs(face.normal.z)>.01 or face.area<36 or len(face.vertices)!=4:continue
  if not city and o.data.materials[face.material_index].name!='264760':continue
  pts=[o.matrix_world@o.data.vertices[j].co for j in face.vertices];lo=min(a.z for a in pts);H=max(a.z for a in pts)-lo;W=face.area/H
  if H<3 or W<8 or (city and W>125):continue
  n=(o.matrix_world.to_3x3()@face.normal).normalized();u=Vector((-n.y,n.x,0));c=o.matrix_world@face.center
  def rect(x,z,w,h,dist,i):
   j=len(v);v.extend([c+u*(x+a*w)+Vector((0,0,z+t*h))+dist*n for a,t in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]]);f.append((j,j+1,j+2,j+3));ids.append(i)
  if city:
   for row in range(max(1,int(H/4))):
    for col in range(int(W/3.6)):rect(-W/2+2+3.6*col,-H/2+2+4*row,2.86,1.96,.075,2 if random.random()<.075 else 1)
  else:
   for j in range(int(W/5)):
    x=-W/2+2.5+5*j
    if random.random()<.31:
     ix=random.choice([3,3,4])
     for t in [-1.6,0,1.6]:
      rect(x+t,0,1.51,H*.66,-1.28,ix)
      rect(x+t,H*.28,1.46,.072,-.83,5)
      if random.random()<.45:rect(x+t,H*.19,1.5,.68,-.48,7)
     rect(x,-.65,3.8,.21,-.73,0);rect(x,-.36,.8,.48,-.81,0)
    rect(x-2.38,0,.17,H*.87,-.36,6)
mesh('室内隔断 · 卷帘及城市窗洞',v,f,ms,ids);print('panels',collections.Counter(ids) if False else [ids.count(i) for i in range(8)])
cloth=[mat('精纺',c,.78) for c in [(.12,.18,.23),(.38,.24,.14),(.46,.45,.4),(.08,.13,.11),(.24,.085,.059)]]
for o in list(s.objects):
 if o.type!='MESH':continue
 if len(o.material_slots)>=5 and any(a.type=='ARMATURE' for a in o.modifiers):
  o.material_slots[1].link='OBJECT';o.material_slots[1].material=random.choice(cloth)
  o.material_slots[2].link='OBJECT';o.material_slots[2].material=random.choice(cloth[:3])
  o.modifiers.new('服装平滑','SUBSURF').render_levels=1
 if o.name.startswith(('tree_small_02','jacaranda_tree')) and not o.hide_render:
  x,y,z=o.location
  if 85<x<99 and abs(y-3)<10:o.hide_render=True;o.hide_set(True)
  else:o.scale.z*=random.uniform(.92,1.23);o.scale.x*=random.uniform(.83,1.12)
for m in d.materials:
 if 'leaves' in m.name and m.node_tree:
  for a in m.node_tree.nodes:
   if a.type=='BSDF_PRINCIPLED':a.inputs['Roughness'].default_value=.65
for j,(x,y) in enumerate([(x,y) for x in range(-74,88,17) for y in [16,35]]+[(x,-43) for x in range(-77,70,17)]+[(-68,y) for y in range(-34,13,13)]+[(0,y) for y in range(-28,9,12)]+[(x,103) for x in range(-75,80,18)]+[(x,-14) for x in range(14,95,18)]):
 a=d.lights.new('步道洗光','POINT');a.color=(1,.69,.39) if j%4 else (.62,.81,1);a.shadow_soft_size=1.3
 for i,w in enumerate([0,360,1250]):a.energy=w;a.keyframe_insert('energy',frame=330+i)
 ob=d.objects.new('庭院照明',a);cl.objects.link(ob);ob.location=x,y,4.2
s.frame_set(332);s.render.filepath='//Lumen-';s.cycles.samples=32
b.ops.wm.save_as_mainfile(filepath=str(out/'Origin-Lumen.blend'),compress=True)
s.render.resolution_percentage=55;s.cycles.samples=6;s.render.use_persistent_data=True
for i in [332,330,331]:
 s.frame_set(i);s.render.filepath='//Lumen%d.png'%i;b.ops.render.render(write_still=True)
