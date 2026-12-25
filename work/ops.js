const modules=['全园概览','招商租赁','工单巡检','智能水电','停车管理','视频点位','消防设备','人员访客'],keys=['','leases','jobs','meters','parking','cams','fire','people']
const specs=[[],['房号','企业?','面积 m²#','到期日?@','状态|空置|在租|意向'],['单号','类型|维修|巡检','事项','负责人','计划日@','进度|待派单|待巡检|处理中|已完成'],['表号','类型|水表|电表','期初读数#','期末读数#','状态|在线|离线'],['分区','总车位+','在场车辆+','保留车位+','状态|开放|关闭'],['点位编号','安装位置','横向偏移%','纵向偏移%','高度 m#','状态|在线|离线|维护'],['设备编号','设备类型','所在位置','上次检查@','横向偏移%','纵向偏移%','高度 m#','状态|正常|待检|故障'],['批次编号','类别|员工|访客','区域','进入人数+','离开人数+']]
const notes=['点击条目定位待关注的楼栋。拖动旋转，右键平移，滚轮缩放。','按已登记房源面积计算出租率。空置房可编辑企业和租期办理入驻。','按计划日登记巡检或维修。编辑负责人即可派单。','按期末减期初计算本期用量，离线表保留已报读数。','可用车位扣除在场、保留及关闭分区。','选楼后显示点位，点击标记查看台账。未接视频流。','仅展示台账快照。状态修改仅更新本页，不能用于现场报警或控制。','按批次统计进出人次。在场数为进入减离开，未做身份去重。']
const compact=()=>innerWidth<=1120,offset=()=>mobile()?0:compact()?135:-24,last=r=>r[r.length-1],fmt=v=>Number(v.toFixed(2)).toLocaleString('zh-CN')
let critical=false,dirty=false
function issue(i,r){return [false,r[4]!=='在租',r[5]!=='已完成',r[4]==='离线',r[4]==='关闭'||r[1]-r[2]-r[3]<=0,last(r)!=='在线',last(r)!=='正常',false][i]}
function records(i,n=sel){return (n?[n]:build).flatMap(o=>row(o)[keys[i]].map(r=>({o,r,i})))}
function stats(i,n=sel){
 let arr=j=>records(j,n).map(t=>t.r),v=i?arr(i):[],sum=(f,a=v)=>a.reduce((s,r)=>s+f(r),0),cnt=f=>v.filter(f).length,bad=cnt(r=>issue(i,r))
 switch(i){
 case 0:return [['设备待关注',stats(3,n)[2][1]+stats(5,n)[1][1]+stats(6,n)[1][1]],['未完工单',stats(2,n)[0][1]],['在场人数',stats(7,n)[0][1]]]
 case 1:let leased=sum(r=>r[4]==='在租'?r[2]:0);return [['面积出租率',sum(r=>r[2])?fmt(100*leased/sum(r=>r[2]))+'%':'—'],['入驻企业',new Set(v.filter(r=>r[4]==='在租').map(r=>r[1])).size],['可租面积 m²',sum(r=>r[2])-leased]]
 case 2:return [['未完工单',bad],['待完成巡检',cnt(r=>r[1]==='巡检'&&issue(i,r))],['已完成',v.length-bad]]
 case 3:return [['用电 kWh',sum(r=>r[1]==='电表'?r[3]-r[2]:0)],['用水 m³',sum(r=>r[1]==='水表'?r[3]-r[2]:0)],['离线表计',bad]]
 case 4:return [['可用车位',sum(r=>r[4]==='开放'?r[1]-r[2]-r[3]:0)],['在场车辆',sum(r=>r[2])],['总车位',sum(r=>r[1])]]
 case 5:return [['在线点位',v.length-bad],['离线或维护',bad],['点位总数',v.length]]
 case 6:return [['正常设备',v.length-bad],['待检或故障',bad],['设备总数',v.length]]
 case 7:return [['在场人数',sum(r=>r[3]-r[4])],['在场访客',sum(r=>r[1]==='访客'?r[3]-r[4]:0)],['累计进入',sum(r=>r[3])]]
 }}
function warn(n){return mode?records(mode,n).some(t=>issue(mode,t.r)):stats(0,n)[0][1]>0}
function color(n){return warn(n)?'#ff9862':mode===7?'#418ee3':'#32bcac'}
function rgb(c){return c.slice(1).match(/../g).map(t=>parseInt(t,16)/255)}
function el(parent,tag,text,cls){let e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;(typeof parent==='string'?$(parent):parent).append(e);return e}
function btn(parent,name,f,on=false){let b=el(parent,'button',name);b.onclick=f;b.classList.toggle('on',on);return b}
function clearSearch(){$('filter').value='';critical=false;$('desk').scrollTop=0}
function focusB(n){sel=n;only=false;center=n.translation.slice();z=Math.max(76,n.translation[1]*1.95);if(mobile()){z*=1.4;$('panel').hidden=true}if(compact())$('desk').hidden=true;clearSearch();update()}
function home(){sel=null;only=false;center=[0,20,0];x=-2.45;y=.72;z=Math.max(165,177*innerHeight/Math.max(250,innerWidth-(mobile()?0:compact()?300:590)));clearSearch();update()}
function change(i){mode=i;clearSearch();if(compact()){$('desk').hidden=false;if(mobile())$('panel').hidden=true}update()}
function update(){
 $('code').textContent=sel?sel.name:'THE ORIGIN / 10'
 $('titleB').textContent=sel?sel.extras.label:modules[mode]
 $('meta').textContent=data.date+'　'+(sel?'约 '+levels(sel)+' 层 · 估算':'一期 4 栋　 二期 6 栋')
 $('badge').textContent=(data.demo?'演示数据':'本地快照')+(dirty?' *':'')
 $('summary').replaceChildren()
 for(let [k,v] of stats(mode))el(el('summary','div',k),'strong',typeof v==='number'?fmt(v):v)
 for(let id of ['modes','list','tags'])$(id).replaceChildren()
 modules.forEach((n,i)=>btn('modes',n,()=>change(i),mode===i))
 for(let n of build){
 let b=btn('list','',()=>focusB(n),sel===n);el(b,'i').style.background=color(n);el(b,'span',n.extras.label).style.marginLeft='0'
 let v=stats(mode,n)[0][1];el(b,'span',typeof v==='number'?fmt(v):v)
 n.tag=btn('tags',n.extras.label,()=>focusB(n),sel===n);n.tag.style.borderColor=color(n)
 }
 $('legend').textContent=mode===7?'蓝色 · 人员统计　楼栋列表显示在场人数':'橙色 · '+['设备待关注','有可租房源','工单未完成','存在离线表','分区关闭或已满','离线或维护','待检或故障'][mode]+'　 青色 · 其余楼栋'
 $('solo').classList.toggle('on',only);$('labels').classList.toggle('on',show)
 $('section').textContent='0'+(mode+1)+' / '+(sel?sel.extras.label:'全园')
 $('sectionName').textContent=mode?modules[mode]+'台账':'待关注事项'
 $('notice').textContent=notes[mode]
 $('add').hidden=!mode;$('critical').hidden=!mode||mode===7
 $('critical').textContent=mode===1?'仅可租':'待关注'
 $('critical').classList.toggle('on',critical)
 renderRows();draw()
}
function renderRows(){
 let a=mode?records(mode):[6,5,3,2,4].flatMap(i=>records(i).filter(t=>issue(i,t.r)))
 let q=$('filter').value.trim().toLowerCase()
 a=a.filter(({o,r,i})=>(!critical||issue(i,r))&&[o.name,o.extras.label,modules[i],...r].join(' ').toLowerCase().includes(q))
 $('count').textContent=a.length+' 条记录';$('rows').replaceChildren()
 if(!a.length)el('rows','p','暂无匹配记录')
 for(let t of a){
 let {i,r,o}=t,d=el('rows','article'),status=i===7?'在场 '+(r[3]-r[4]):last(r)
 let s=el(d,'span',status,'state');if(issue(i,r))s.style.color='#ffad79'
 el(d,'b',o.extras.label+' · '+r[0])
 let text=['',(r[1]||'未入驻')+' · '+r[2]+' m² '+(r[3]||''),r[1]+' · '+r[2]+' / '+r[3]+' '+r[4],r[1]+' · '+fmt(r[3]-r[2])+(r[1]==='水表'?' m³':' kWh')+' / '+r[2]+' → '+r[3],'可用 '+(r[4]==='开放'?r[1]-r[2]-r[3]:0)+' / '+r[1]+' · 在场 '+r[2],r[1]+' · 高度 '+r[4]+' m',r[1]+' · '+r[2]+' / 上次检查 '+r[3],r[1]+' · '+r[2]+' / 进 '+r[3]+' 出 '+r[4]][i]
 el(d,'small',text)
 btn(d,'定位',()=>{mode=i;focusB(o)})
 btn(d,'编辑',()=>edit(t))
 function action(label,j,v){btn(d,label,()=>{r[j]=v;dirty=true;update()})}
 if(i===2&&last(r)==='处理中')action('完结',5,'已完成')
 if(i===2&&last(r).startsWith('待'))action('开始处理',5,'处理中')
 if(i===4&&r[4]==='开放'&&r[2]+r[3]<r[1])action('入场',2,r[2]+1)
 if(i===4&&r[2]>0)action('出场',2,r[2]-1)
 if(i===7){action('登记进入',3,r[3]+1);if(r[4]<r[3])action('离开',4,r[4]+1)}
 }}
function validDate(s){return typeof s==='string'&&/^\d{4}-\d\d-\d\d$/.test(s)&&!isNaN(Date.parse(s))&&new Date(s).toISOString().slice(0,10)===s}
function valid(i,r){
 let spec=specs[i]
 if(!Array.isArray(r)||r.length!==spec.length)return false
 if(!spec.every((k,j)=>{let v=r[j];if(k.includes('|'))return k.split('|').slice(1).includes(v)
 if(k.includes('+'))return Number.isSafeInteger(v)&&v>=0
 if(k.includes('#'))return Number.isFinite(v)&&v>=0
 if(k.includes('%'))return Number.isFinite(v)&&Math.abs(v)<=.5
 if(k.includes('?')&&v==='')return true
 return k.includes('@')?validDate(v):typeof v==='string'&&v.trim()&&v.length<100}))return false
 return (i!==1||r[2]>0&&(r[4]!=='在租'||r[1]&&r[3]))&&(i!==3||r[3]>=r[2])&&(i!==4||r[2]+r[3]<=r[1])&&(i!==7||r[3]>=r[4])
}
function check(q){return q.version===5&&validDate(q.date)&&typeof q.demo==='boolean'&&Array.isArray(q.buildings)&&q.buildings.length===10&&build.every(n=>{
 let b=q.buildings.find(t=>t.id===n.name)
 return b&&keys.slice(1).every((k,j)=>Array.isArray(b[k])&&b[k].every(r=>valid(j+1,r))&&new Set(b[k].map(r=>r[0])).size===b[k].length)})}
function edit({i=mode,o=sel||build[0],r=null}={}){
 $('fields').replaceChildren();$('editTitle').textContent=modules[i]+(r?' · 编辑':' · 新增')
 $('tip').textContent=[5,6].includes(i)?'相对楼栋中心偏移 −0.5 至 0.5，高度相对地面。仅本地记录。':'仅修改本页，刷新前请导出数据。'
 let select=el(el('fields','label','楼栋'),'select')
 for(let n of build)el(select,'option',n.extras.label).value=n.name
 select.value=o.name;select.disabled=!!r
 let inputs=specs[i].map((k,j)=>{
 let parts=k.split('|'),l=el('fields','label',parts[0].replace(/[?@#+%]/g,'')),e=el(l,parts.length>1?'select':'input')
 if(parts.length>1)for(let s of parts.slice(1))el(e,'option',s)
 else if(/[+#%]/.test(k)){e.type='number';e.step=k.includes('+')?'1':'any';e.min=k.includes('%')?'-.5':'0';if(k.includes('%'))e.max='.5'}
 else if(k.includes('@'))e.type='date'
 e.required=!k.includes('?');if(r)e.value=r[j];return e})
 $('form').onsubmit=e=>{
 e.preventDefault();let v=inputs.map(e=>e.type==='number'?Number(e.value):e.value.trim()),b=row(build.find(n=>n.name===select.value))[keys[i]]
 if(!valid(i,v)||b.some(t=>t!==r&&t[0]===v[0]))return alert('请检查编号重复、租期与企业、表计读数、车位容量或进出数量。')
 if(r)b[b.indexOf(r)]=v;else b.unshift(v)
 dirty=true;$('dialog').close();clearSearch();update()}
 $('dialog').showModal()
}
function markers(scale,left){
 $('pins').replaceChildren();if(!sel||!show||![5,6].includes(mode))return
 let box=m.accessors[sel.mesh*4],s=Math.sin(x),c=Math.cos(x)
 for(let t of records(mode)){
 let r=t.r,k=mode===5?2:4,X=sel.translation[0]-center[0]+r[k]*(box.max[0]-box.min[0]),Z=sel.translation[2]-center[2]+r[k+1]*(box.max[2]-box.min[2])
 let l=left+innerWidth/2+scale*(X*c-Z*s),top=innerHeight/2-scale*((r[k+2]-center[1])*Math.cos(y)-(X*s+Z*c)*Math.sin(y))-12
 let b=btn('pins',r[0]+' · '+last(r),()=>edit(t));b.style.left=l+'px';b.style.top=top+'px';if(issue(mode,r))b.style.borderColor='#ff9366'
 }}
$('add').onclick=()=>edit();$('cancel').onclick=()=>$('dialog').close();$('critical').onclick=()=>{critical=!critical;update()}
$('filter').oninput=renderRows
$('desk').hidden=compact()
$('toggle').onclick=()=>{$('desk').hidden=!$('desk').hidden;if(mobile())$('panel').hidden=true}
$('file').onchange=async e=>{try{
 let q=JSON.parse(await e.target.files[0].text());if(!check(q))throw Error()
 if(dirty&&!confirm('导入将替换当前未导出的修改，继续吗？'))return
 data=q;dirty=false;home()
 }catch{alert('未替换数据。请按 Park-data.json 检查版本、10 栋楼、编号和字段格式。')}finally{e.target.value=''}}
