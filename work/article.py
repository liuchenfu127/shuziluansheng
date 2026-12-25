from pathlib import Path
import re,html,zipfile
p=Path('公众号第一篇.md')
a=[];files=[]
for x in p.read_text('utf8').splitlines():
 if not x:continue
 m=re.fullmatch(r'(!?)\[(.*?)\]\((.*?)\)',x)
 if m:
  typ,alt,path=m.groups()
  assert Path(path).is_file(),path
  files.append(path)
  if typ:a.append(f'<section style="margin:26px 0"><img alt="{alt}" style="display:block;width:100%;height:auto" src="{path}"><p style="font-size:14px;color:#647785;text-align:center;line-height:1.6;margin:9px 0">{alt}</p></section>')
  else:a.append(f'<section class="edit"><video controls preload="none" style="width:100%" src="{path}"></video><p>在此上传 {path}</p></section>')
  continue
 x=re.sub(r'\*\*(.+?)\*\*',r'<strong style="color:#006d73">\1</strong>',html.escape(x))
 if x.startswith('# '):a.append('<h1 style="font-size:28px;line-height:1.5">'+x[2:]+'</h1>')
 elif x.startswith('## '):a.append('<h2 style="font-size:21px;color:#103951;border-left:5px solid #0ca79b;padding-left:13px;line-height:1.55;margin:42px 0 20px">'+x[3:]+'</h2>')
 elif x.startswith('&gt; '):a.append('<section '+('class="edit"' if '待补图' in x else '')+' style="margin:22px 0;padding:15px 20px;background:#edf6f6;color:#19575a">'+x[5:]+'</section>')
 else:a.append('<p style="margin:0 0 19px">'+x+'</p>')
h=Path('公众号第一篇.html')
h.write_text('''<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>我用 Codex，把杭州一个 16 万平方米的园区搬进了电脑</title><style>body{max-width:700px;margin:24px auto;padding:0 18px}aside{background:#eff4fa;padding:16px;line-height:1.75;font:15px/1.8 sans-serif}button{background:#006d73;color:white;border:0;padding:10px 16px;border-radius:6px;cursor:pointer}.edit{background:#fff2d7!important;color:#88521d!important;font-size:14px;padding:10px}</style><aside>建议封面 · 01 园区夜景<br>摘要 · 从三张照片开始，我用 Codex 和 Blender 搭出一座园区，再把它放进浏览器。最费心的一次修改，竟然是挪动一块三角形。<br><button onclick="copyPost(this)">复制排版正文</button>　不含标题、补图提示和视频。粘贴后请在公众号后台上传本地图片、GIF 和视频，并检查预览。</aside><article style="font:17px/1.9 'Microsoft YaHei',sans-serif;letter-spacing:.5px;color:#243743">'''+''.join(a)+'''</article><script>function copyPost(b){let t=document.querySelector("article").cloneNode(true);t.querySelectorAll(".edit,h1").forEach(e=>e.remove());document.body.append(t);let r=document.createRange();r.selectNodeContents(t);let s=getSelection();s.removeAllRanges();s.addRange(r);let ok=document.execCommand("copy");s.removeAllRanges();t.remove();b.innerText=ok?"已复制正文":"请手动选择正文"}</script></html>''','utf8')
with zipfile.ZipFile('公众号第一篇-含素材.zip','w') as z:
 for f in [h,p,'image/01-封面-园区夜景.png',*files]:z.write(f)
print(len(files),len(p.read_text('utf8')),zipfile.ZipFile('公众号第一篇-含素材.zip').testzip())
