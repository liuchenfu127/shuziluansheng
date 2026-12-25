from pathlib import Path
import json,base64,zipfile
p=Path('outputs')
D={'version':5,'date':'2026-12-14','demo':True,'buildings':[]}
for i,r in enumerate(json.loads((p/'Twin-data.json').read_text())['buildings']):
 a=i+1;k=r['id'];b={'id':k};D['buildings'].append(b)
 b['leases']=[[f'{j+2}01',('云杉','湖畔','青石','新桥')[j]+f'科技 {a:02}' if j!=3 or i%3==0 else '',320+j*60+10*i,'2027-06-30' if j!=3 or i%3==0 else '','在租' if j!=3 or i%3==0 else '空置'] for j in range(4)]
 b['jobs']=[[f'WO-{a:02}','维修','大堂照明','工程组','2026-12-14',['待派单','处理中','已完成'][i%3]],[f'IN-{a:02}','巡检','公共区域巡查','物业组','2026-12-14','待巡检' if i%4==0 else '已完成']]
 b['meters']=[[f'E-{a:02}','电表',70000,70000+r['kwh'],'在线'],[f'W-{a:02}','水表',4200,4230+a*3,'离线' if a==3 else '在线']]
 b['parking']=[[f'B1-{a:02}',80+a*3,45+(i*7)%39,2,'开放'],[f'B2-{a:02}',40,26+i,1,'开放']]
 b['cams']=[[f'CAM-{a:02}-{j+1}',t,-.32+j*.64,.43,3,'离线' if i==1 and j==0 else '在线'] for j,t in enumerate(['一层大厅','商业入口'])]
 b['fire']=[[f'FS-{a:02}-{j+1}',t,'首层' if j==0 else '二层','2026-12-12',.24-j*.48,-.33,3+j*4,'待检' if i==3 and j==0 else '故障' if i==9 and j==1 else '正常'] for j,t in enumerate(['烟感','消火栓'])]
 b['people']=[[f'S-{a:02}','员工','办公区',120+13*i,30+i],[f'V-{a:02}','访客','接待区',18+i,15]]
P=p/'Park-data.json'
P.write_text(json.dumps(D,ensure_ascii=False,indent=2),encoding='utf8')
h=Path('work/twin.html').read_text(encoding='utf-8-sig')
extra=Path('work/panel.txt').read_text(encoding='utf-8-sig')
h=h.replace('<script>',extra+'<script>').replace('园区数字孪生','园区运营中心').replace('id="tags"></div>','id="tags"></div><div id="pins"></div>')
h=h.replace('<span id="badge">','<button id="toggle">明细</button><span id="badge">')
h=h[:h.index('const palette')]+Path('work/ops.js').read_text(encoding='utf-8-sig')+'\n'+h[h.index('function draw(hit'):]
h=h[:h.rindex("$('file').onchange")]+h[h.rindex("$('download').onclick"):]
h=h.replace('left=mobile()?0:148','left=offset()').replace('top<145||l<left*2+32','top<166||l<(mobile()?30:310)').replace('function resize(){','function resize(){').replace(' }}\n}\nfunction resize',' }}\n if(!hit)markers(scale,left)\n}\nfunction resize')
assert 'markers(scale,left)' in h
h=h.replace('SAMPLE_DATA',P.read_text(encoding='utf8')).replace('GLBDATA',base64.b64encode((p/'Twin.glb').read_bytes()).decode())
(p/'Park.html').write_text(h,encoding='utf8')
with zipfile.ZipFile(p/'Park-V5.zip','w',8) as z:
 for f in ['Park.html','Park-data.json','Twin.glb','运营说明.md']:z.write(p/f,f)


