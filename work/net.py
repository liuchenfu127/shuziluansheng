import urllib.request as u,concurrent.futures as f
def get(t):
 try:
  a=u.urlopen(t[1],timeout=12).read();open('work/'+t[0],'wb').write(a);print(t[0],len(a))
 except Exception as e:print(t[0],e)
if __name__=='__main__':
 list(f.ThreadPoolExecutor().map(get,[('models.json','https://api.polyhaven.com/assets?t=models'),('human.obj','https://raw.githubusercontent.com/makehumancommunity/makehuman/master/makehuman/data/3dobjs/base.obj'),('bus.json','https://api.sketchfab.com/v3/search?type=models&q=city%20bus&downloadable=true'),('people.json','https://api.sketchfab.com/v3/search?type=models&q=businessman&downloadable=true')]))
