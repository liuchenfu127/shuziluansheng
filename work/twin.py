exec(open('work/read.py',encoding='utf-8-sig').read().split("for n in g")[0])
import math,random,base64
out=P('outputs');random.seed(44)
def read(i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0)
 f={5126:'3f',5123:'H',5125:'I',5121:'B'}[a['componentType']]
 return list(struct.iter_unpack('<'+f,d[o:o+a['count']*struct.calcsize('<'+f)]))
G=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[dict(pbrMetallicRoughness=dict(metallicFactor=.25,roughnessFactor=.42))])
data=bytearray()
def acc(raw,n,t,ct=5126,**kw):
 j=len(G['accessors']);G['bufferViews'].append(dict(buffer=0,byteOffset=len(data),byteLength=len(raw)));data.extend(raw)
 G['accessors'].append(dict(bufferView=j,componentType=ct,count=n,type=t,**kw));return j
rows=[]
for n in g['nodes']:
 name=n['name']
 if name not in ['site','bridge','Landscape'] and not name.startswith('P'):continue
 pts=[];N=bytearray();C=bytearray();I=bytearray()
 def add(p,norm,ix,c):
  k=len(pts);pts.extend(p)
  N.extend(b''.join(struct.pack('<3f',*q) for q in norm))
  C.extend((bytes(max(1,round(255*(q/255)**2.2)) for q in bytes.fromhex(c))+bytes([255]))*len(p))
  I.extend(struct.pack('<%dI'%len(ix),*(k+j for j in ix)))
 for prim in g['meshes'][n['mesh']]['primitives']:
  c=g['materials'][prim['material']]['name']
  if c in '737679 383739 b9b4a6 aaa99f ffdfab a49c8e bdb7a8 273944 39556b 466077 334d62 77624b 976543 73543a 546d2e 6c863a 819744 364d24 384f25 627481 b6bdba a7a8a4'.split():continue
  p=read(prim['attributes']['POSITION']);ns=read(prim['attributes']['NORMAL']);ix=[v[0] for v in read(prim['indices'])]
  if name=='Landscape':
   for t in range(0,len(p),24):
    q=p[t:t+24];x,y,z=[sum(a)/24 for a in zip(*q)]
    if abs(x)>190 or abs(z)>165:continue
    r=y*.95;v=[(x,y*2+2*r,z),(x,y,z)]+[(x+r*math.cos(i*math.pi/3),y*2.1,z+r*math.sin(i*math.pi/3)) for i in range(6)]
    add(v,[(0,1,0),(0,-1,0)]+[(math.cos(i*math.pi/3),0,math.sin(i*math.pi/3)) for i in range(6)],[j for i in range(6) for j in (0,2+(i+1)%6,2+i,1,2+i,2+(i+1)%6)],random.choice(['327768','468b73','548d72']))
   continue
  add(p,ns,ix,{'264760':'357699','213343':'214867','ced4d6':'bfdfee','427c88':'278795','81aa65':'68ac83'}.get(c,c))
 k=len(G['nodes']);G['scenes'][0]['nodes'].append(k)
 lo=list(map(min,zip(*pts)));hi=list(map(max,zip(*pts)))
 j=acc(b''.join(struct.pack('<3f',*q) for q in pts),len(pts),'VEC3',min=lo,max=hi)
 acc(N,len(pts),'VEC3');acc(C,len(pts),'VEC4',5121,normalized=True);acc(I,len(I)//4,'SCALAR',5125)
 n['mesh']=k;G['nodes'].append(n)
 G['meshes'].append(dict(primitives=[dict(attributes=dict(POSITION=j,NORMAL=j+1,COLOR_0=j+2),indices=j+3,material=0)]))
 if name.startswith('P'):
  print(name,n['extras'])
  rows.append(dict(id=name,occupancy=random.randint(61,98),kwh=random.randint(500,1000)*n['extras']['estimated_levels'],alerts=int(name in ['P1_2_1','P2_3'])))
G['buffers']=[dict(byteLength=len(data))]
s=json.dumps(G).encode();s+=b' '*(-len(s)%4)
glb=struct.pack('<4s4I',b'glTF',2,28+len(s)+len(data),len(s),0x4e4f534a)+s+struct.pack('<II',len(data),0x004e4942)+data
(out/'Twin.glb').write_bytes(glb)
sample=json.dumps(dict(date='2026-12-14',demo=True,buildings=rows),indent=2)
(out/'Twin-data.json').write_text(sample)
print(len(glb))
if P('work/twin.html').exists():(out/'Twin.html').write_text(P('work/twin.html').read_text(encoding='utf-8-sig').replace('GLBDATA',base64.b64encode(glb).decode()).replace('SAMPLE_DATA',sample),encoding='utf8')
