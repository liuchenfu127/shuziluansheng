import net
net.u.install_opener(net.u.build_opener())
net.u._opener.addheaders=[('User-Agent','Origin-Cinematic/1.0 (Blender asset research)')]
list(net.f.ThreadPoolExecutor().map(net.get,[('ph.json','https://api.polyhaven.com/assets?t=models'),('trees.json','https://api.polyhaven.com/files/Tree_Small_02'),('cars.json','https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/model-index.json'),('lic','https://raw.githubusercontent.com/makehumancommunity/makehuman/master/LICENSE.md'),('mh.json','https://api.github.com/repos/makehumancommunity/makehuman-assets/git/trees/master?recursive=1'),('base.json','https://api.github.com/repos/makehumancommunity/makehuman/git/trees/master?recursive=1')]))
