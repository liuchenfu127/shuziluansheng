src=open('work/court.py',encoding='utf-8-sig').read()
exec(src[:src.index('stone=mat')].replace('24 | 庭院精修','28 | 新庭园与坡道'))
wood=mat('烟熏橡木',(.24,.096,.035));slate=mat('砾灰',(.17,.19,.21));pale=mat('浅麻石',(.61,.62,.59));lamp=d.materials['暖白'];brass=mat('黄铜',(.45,.24,.08),.28,.72)
def hide(o):o.hide_render=True;o.hide_set(True)


for pts in [[(-68,-11),(-45,-1),(-54,4),(-65,4),(-68,2)],[(-68,6),(-55,6),(-41,-.5),(-36,2),(-49,13),(-68,13)]]:
 mesh('缓坡草岛',[(x,y,.486) for x,y in pts],[tuple(range(len(pts)))],[d.materials['81aa65']])
def path(pts,w):
 a=[Vector(p) for p in pts]
 for j in range(4):a=[a[0]]+[x*t+y*(1-t) for x,y in zip(a,a[1:]) for t in [.75,.25]]+[a[-1]]
 v=[]
 for i,p in enumerate(a):
  n=(a[min(i+1,len(a)-1)]-a[max(i-1,0)]).normalized()
  for t in [-.5,.5]:v.append((p.x-n.y*w*t,p.y+n.x*w*t,.509+random.random()*.0001))
 mesh('白麻步道',v,[(i,i+2,i+3,i+1) for i in range(0,len(v)-2,2)],[pale])

path([(-76,1),(-68,5),(-55,5),(-43,-.6),(-38,0),(-34,2)],2.3)
path([(-68,14),(-55,14),(-47,14),(-34,3)],2.25)
s.frame_set(330);b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
s.render.resolution_percentage=40;s.cycles.samples=3;s.render.filepath='//ArcadeGarden.png';b.ops.render.render(write_still=True)
