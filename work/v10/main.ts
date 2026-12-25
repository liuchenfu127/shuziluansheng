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
import './style.css'
import {createApp,ref,computed,watch,onMounted,nextTick} from 'vue/dist/vue.esm-bundler.js'
import data from './data.json'
import * as ec from 'echarts'
import {scene} from './scene'
type Building={name:string,extras:{label:string}}
const db=ref(data), build:Building[]=data.buildings.map(b=>({name:b.id,extras:{label:b.id.replace('P1_','一期 ').replace('P2_','二期 ').replaceAll('_','-').replace('E','东').replace('W','西')}}))
const row=o=>db.value.buildings.find(t=>t.id===o.name)
const selected=ref<Building|null>(null),mode=ref(0),inside=ref(false),drawer=ref(false),draft=ref(null),theme=ref(2),tour=ref(false),panels=ref(true),time=ref(''),q=ref('')
setInterval(()=>time.value=new Date().toTimeString().slice(0,8),500)
const list=computed(()=> (mode.value?records(mode.value,selected.value):[6,5,3,2,4].flatMap(i=>records(i,selected.value).filter(t=>issue(i,t.r)))).filter(t=>[t.o.extras.label,...t.r].join(' ').toLowerCase().includes(q.value.toLowerCase())))
const quality=ref(0),fps=ref(0),level=ref(2);const scale=ref(''),photo=ref(false)
function fit(){document.documentElement.style.setProperty('--ratio',String(Math.min(innerWidth/1920,innerHeight/1080)));scale.value='scale('+Math.min(innerWidth/1920,innerHeight/1080)+')'}
fit();addEventListener('resize',fit)
function jobs(k){return records(2,selected.value).filter(({r})=>k===2?r[5]==='已完成':r[5]!=='已完成'&&r[1]===(k?'巡检':'维修')).length}
function switchPhoto(){if(photo.value){photo.value=false;home()}else{home();photo.value=true}}
let fly=()=>{}
function open(i){mode.value=i;drawer.value=true;q.value=''}
function focus(o,i=mode.value){photo.value=false;tour.value=false;drawer.value=false;inside.value=false;selected.value=o;mode.value=i;fly()}
function view(x){focus(null,0);fly(x)}
function home(){focus(null,0)}
function lobby(){focus(build[0]);inside.value=true;fly()}
function edit(t={i:mode.value,o:selected.value||build[0],r:null}){draft.value={i:t.i,o:t.o,old:t.r,r:t.r?.slice()||specs[t.i].map(f=>f.split('|')[1]||'')}}
function save(){
 const {i,o,old,r}=draft.value,a=row(o)[keys[i]]
 if(!valid(i,r)||a.some(t=>t!==old&&t[0]===r[0]))return alert('请检查编号重复、必填项、读数或数量范围')
 if(old)a.splice(a.indexOf(old),1,r);else a.push(r)
 draft.value=null;q.value=''
}
function download(){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(db.value,null,2)]));a.download='Park-data.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}
async function upload(e){try{const d=JSON.parse(await e.target.files[0].text());if(!check(d))throw Error();if(confirm('替换当前页面中的全部台账？'))db.value=d}catch{alert('数据格式不匹配')}e.target.value=''}

function charts(){
 for(const i of [3,7]){
 const el=document.querySelector('#c'+i);if(!el.clientWidth)continue
 const c=ec.getInstanceByDom(el)||ec.init(el);c.resize()
 const os=selected.value?[selected.value]:build
 const names=os.map(o=>o.extras.label.replace('一期 ','A').replace('二期 ','B'))
 const series=[0,1].map(j=>{
 const color=j?'#51f5d0':'#b78aff'
 return {type:i===7||os.length===1?'bar':'line',smooth:true,name:stats(i,selected.value)[j][0],yAxisIndex:i===3?j:0,data:os.map(o=>stats(i,o)[j][1]),barMaxWidth:24,symbolSize:6,lineStyle:{color,width:3,shadowBlur:8,shadowColor:color},itemStyle:{color,borderRadius:[4,4,0,0]},areaStyle:{color:new ec.graphic.LinearGradient(0,0,0,1,[{offset:0,color:color+'90'},{offset:1,color:color+'05'}])}}
 })
 c.setOption({animationDuration:450,tooltip:{trigger:'axis',confine:true},grid:{left:20,right:20,top:14,bottom:30},xAxis:{type:'category',data:names,axisLabel:{color:'#adcfed',fontSize:12},axisTick:{show:false}},yAxis:[0,1].map(j=>({type:'value',show:!j,axisLabel:{show:false},splitLine:{lineStyle:{color:'#1c3959'}}})),series},true)
 }}
createApp({setup(){
 onMounted(()=>{
 fly=scene({quality,level,fps,selected,inside,photo,theme,focus,tour,mode,build,records,open,q,db})
 watch([selected,db,panels],()=>nextTick(charts),{deep:true});charts();window.addEventListener('resize',charts)
 })
 return {quality,level,fps,scale,photo,jobs,switchPhoto,fmt,modules,stats,records,selected,mode,drawer,theme,panels,inside,tour,view,home,lobby,focus,open,q,db,list,draft,save,edit,specs,notes,build,upload,download,time,field:f=>f.split('|')[0].replace(/[?#@+]/g,'')}
}}).mount('#app')
