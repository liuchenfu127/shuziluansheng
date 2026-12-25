exec(open('work/net2.py').read().split('list(')[0])
import json,pathlib,hashlib
pathlib.Path('work/textures').mkdir(exist_ok=True)
def dl(t):
 p,a=t
 try:
  d=net.u.urlopen(a['url'],timeout=70).read()
  assert hashlib.md5(d).hexdigest()==a['md5']
  pathlib.Path('work/'+p).write_bytes(d);print(p,len(d))
 except Exception as e:print(p,e)
l=[]
for k in ['tree_small_02','jacaranda_tree']:
 a=json.load(open('work/'+k+'.json'))['blend']['1k']['blend'];l.extend([(k+'.blend',a),*a['include'].items()])
list(net.f.ThreadPoolExecutor(8).map(dl,l))
