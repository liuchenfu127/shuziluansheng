import struct,json,random,math,base64,pathlib
random.seed(9)
out=pathlib.Path('outputs')
groups={}
def group(id,label,n=0):
 global parts
 parts=[]
 groups[id]=(label,n,parts)
def b(x,z,y,w,d,h,c,a=0):
 parts.append(((x-650)/3,(z-430)/3,y,w/3,d/3,h,c,a))
def line(x,z,X,Z,w,c,y=.1,h=.04):
 b((x+X)/2,(z+Z)/2,y,math.hypot(X-x,Z-z),w,h,c,math.atan2(Z-z,X-x))
white='dae5eb';green='81aa65'
group('site','园区与城市')
b(750,430,-2,1700,1040,1.9,'91ac86')
b(656,435,-.1,616,646,.18,'c9c9bf')
for x,z,w,d in [(670,95,970,38),(797,779,1000,39),(986,420,40,1000),(734,366,470,20),(790,440,26,518),(630,427,20,533),(1300,406,580,29)]:
 b(x,z,.09,w,d,.04,'65747a' if max(w,d)>580 else 'a6aaa7')
 for i in range(0,max(w,d)-12,23):
  b(x+(i-w/2+7 if w>d else 0),z+(i-d/2+7 if d>w else 0),.14,10 if w>d else 1,1 if w>d else 10,.02,white)
line(66,-100,324,950,78,'427c88',0)
for x,z,w,d in [(1150,505,173,140),(1150,664,155,75),(1410,505,240,120),(1410,636,242,75),(1130,231,180,270),(1410,307,250,120),(1330,128,140,125),(299,180,141,65),(360,613,48,307)]:
 a=-.25 if x==360 else 0
 b(x,z,0,w,d,10,'a39e90',a);b(x,z,10,w+3,d+3,.6,'dddacf',a)
 if not a:
  for i in range(9):b(x-w*.45+i*w/9,z,10.6,2,d,.2,'b6bdba')
for x,z,w,d in [(545,490,173,132),(464,406,116,61),(717,421,102,61),(880,416,109,57),(392,289,60,88)]:
 b(x,z,.17,w,d,.12,green)
line(482,363,643,561,10,'eee6d1',.3)
line(374,489,620,359,10,'eee6d1',.31)
b(381,288,.32,50,86,.1,'618e9d')
for z in (249,288,327):b(381,z,.43,44,1,.04,white)
for x in (359,403):b(x,288,.43,1,78,.04,white)
group('trees','绿化')
def tree(x,z):
 r=random.uniform(5,10)
 b(x,z,0,1.5,1.5,3,'786550')
 c=random.choice(['407556','568455','689550','387562'])
 b(x,z,2,r*1.6,r*1.6,r*.41,c,.5);b(x,z,2+r*.41,r,r,r*.18,c,.8)
for i in range(53):
 z=i*18-32
 for x in [16+z*.246,151+z*.246,954,1019]:tree(x+random.uniform(-4,4),z)
for z in [65,811,345,744]:
 for x in range(422,947,19):tree(x,z)
for x in [438,651,923]:
 for z in range(395,561,20):tree(x,z)
group('bridge','一期连廊')
b(609,190,8,60,48,4,'437387');b(609,190,12,60,50,.5,white)
def tower(id,label,x,z,w,d,n):
 group(id,label,n)
 for i in range(n):
  cut= n>10 and (i in [n-5,n-6] or 2<=i<8)
  W=w-(24 if cut else 0)-(6 if i==0 else 0)
  D=d-(9 if cut else 0)
  X=x-(10 if cut else 0)
  y=i*4.1+.2
  b(X,z,y,W,D,4.1,random.choice(['225067','25596e','275569']) if not cut else '15354a')
  b(X,z,y+3.34,W+.5,D+.5,.65,'16394d')
  b(X,z,y+3.98,W+4,D+4,.24,white)
  for s in [-1,1]:
   for j in range(1,int(W/6)):
    b(X-W/2+j*W/int(W/6),z+s*D/2,y,.36,.52,3.38,'63909e')
   for j in range(1,int(D/6)):
    b(X+s*W/2,z-D/2+j*D/int(D/6),y,.52,.36,3.38,'63909e')
  if cut and i==2:
   b(x+w/2-11,z,y,22,d,23,'29536a')
   for k in range(6):b(x+w/2-11,z,y+k*4.1+3.98,25,d+3,.24,white)
 y=n*4.1+.5
 b(x,z,y,w-6,d-6,.2,'86968a' if n<6 else 'a3b2b9')
 b(x,z,y+.2,w*.46,d*.28,2.5,'d8dad5')
 for k in range(5):b(x-w*.18+k*w*.09,z,y+2.7,7,10,.4,'74848c')
 for s in [-1,1]:
  b(x,z+s*(d-1)/2,y,w,1,1.25,'76909c');b(x+s*(w-1)/2,z,y,1,d,1.25,'76909c')
 b(x,z+d/2+3,4,40,12,.36,white)
tower('P1_1','一期 1#',755,197,252,105,23)
tower('P1_2_1','一期 2-1#',502,186,170,78,9)
for i in range(2):tower('P1_2_2'+('E' if i else 'W'),'一期 2-2#'+('东' if i else '西'),468+i*93,284,87,68,3)
tower('P2_1','二期 1#',765,686,215,83,17)
tower('P2_2','二期 2#',546,686,212,81,8)
tower('P2_3','二期 3#',726,518,127,85,9)
tower('P2_1_1','二期 1-1#',867,526,90,108,3)
for i in range(2):tower('P2_2_1'+('E' if i else 'W'),'二期 2-1#'+('东' if i else '西'),496+i*86,601,80,43,3)
G=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=list(range(len(groups))))],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[dict(pbrMetallicRoughness=dict(metallicFactor=.12,roughnessFactor=.43))])
data=bytearray()
def acc(raw,n,t,ct=5126,**kw):
 j=len(G['accessors']);G['bufferViews'].append(dict(buffer=0,byteOffset=len(data),byteLength=len(raw)));data.extend(raw)
 G['accessors'].append(dict(bufferView=j,componentType=ct,count=n,type=t,**kw));return j
for k,(id,(label,n,parts)) in enumerate(groups.items()):
 p=[];norm=bytearray();col=bytearray();idx=bytearray()
 for x,z,y,w,d,h,c,a in parts:
  C,S=math.cos(a),math.sin(a)
  for axis in range(3):
   for sign in [-1,1]:
    m=len(p)
    for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]:
     f=[0]*3;f[axis]=sign;f[(axis+1)%3]=u;f[(axis+2)%3]=v*sign
     X,Y,Z=f
     p.append((x+(X*w*C-Z*d*S)/2,y+(1+Y)*h/2,z+(X*w*S+Z*d*C)/2))
    norm.extend(struct.pack('<3f',*[(C,0,S),(0,1,0),(-S,0,C)][axis] if sign==1 else [-q for q in [(C,0,S),(0,1,0),(-S,0,C)][axis]])*4)
    col.extend((bytes(round(255*(q/255)**2.2) for q in bytes.fromhex(c))+bytes([255]))*4)
    idx.extend(struct.pack('<6I',m,m+1,m+2,m,m+2,m+3))
 l=len(p);j=acc(b''.join(struct.pack('<3f',*q) for q in p),l,'VEC3',min=list(map(min,zip(*p))),max=list(map(max,zip(*p))))
 acc(norm,l,'VEC3');acc(col,l,'VEC4',5121,normalized=True);acc(idx,len(idx)//4,'SCALAR',5125)
 G['nodes'].append(dict(name=id,mesh=k,extras=dict(label=label,estimatedFloors=n,estimated=True)))
 G['meshes'].append(dict(primitives=[dict(attributes=dict(POSITION=j,NORMAL=j+1,COLOR_0=j+2),indices=j+3,material=0)]))
G['buffers']=[dict(byteLength=len(data))]
s=json.dumps(G).encode();s+=b' '*(-len(s)%4)
glb=struct.pack('<4s4I',b'glTF',2,28+len(s)+len(data),len(s),0x4e4f534a)+s+struct.pack('<II',len(data),0x004e4942)+data
(out/'Origin.glb').write_bytes(glb)
print(len(glb))
assert len(glb)==struct.unpack_from('<I',glb,8)[0]
for k in range(len(groups)):
 v=G['bufferViews'][4*k+3]
 assert max(i[0] for i in struct.iter_unpack('<I',data[v['byteOffset']:v['byteOffset']+v['byteLength']]))<G['accessors'][4*k]['count']
html=pathlib.Path('work/view.html').read_text(encoding='utf-8-sig')
(out/'Preview.html').write_text(html.replace('PAYLOAD',base64.b64encode(glb).decode()),encoding='utf8')
pathlib.Path('work/check.js').write_text(html.split('<script>')[1].split('</script>')[0],encoding='utf8')
print(len(groups),'nodes verified')
