import {landscape} from './land'
import {facade} from './facade'
import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {gsap} from 'gsap'
import {watch} from 'vue'
import url from './campus.glb?url'
export function scene({quality,level,fps,selected,inside,photo,theme,focus,tour,mode,build,records,open,q,db}){
const host=document.querySelector('#world'),r=new T.WebGLRenderer({antialias:true}),s=new T.Scene(),cam=new T.PerspectiveCamera(43,1,1,1350)
host.append(r.domElement)
const ctl=new OrbitControls(cam,r.domElement),V=T.Vector3
ctl.maxPolarAngle=1.54;ctl.maxDistance=700;ctl.minDistance=2
let width=0,height=0
function resize(){width=host.clientWidth;height=host.clientHeight;cam.aspect=16/9;cam.updateProjectionMatrix();r.setPixelRatio([1,.82,1,1.18][level.value]);r.setSize(width,height)}
resize();addEventListener('resize',resize)
const sun=new T.DirectionalLight(0xffefdb,2.4),sky=new T.HemisphereLight(0xe0f6ff,0x96bad7,2)
sun.position.set(-100,160,70);s.add(sun,sky)
sun.position.set(-83,153,-49)
Object.assign(sun.shadow.camera,{left:-158,right:158,bottom:-158,top:158,near:1,far:440})
sun.shadow.camera.updateProjectionMatrix()
sun.shadow.mapSize.set(2048,2048);sun.shadow.normalBias=.16;sun.shadow.bias=-.00022
sun.castShadow=true;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.shadowMap.autoUpdate=false
const skyCanvas=document.createElement('canvas');skyCanvas.width=1024;skyCanvas.height=512
const ctx=skyCanvas.getContext('2d'),gradient=ctx.createLinearGradient(0,0,0,285)
gradient.addColorStop(0,'#396995');gradient.addColorStop(.68,'#8db8df');gradient.addColorStop(1,'#eef2f3');ctx.fillStyle=gradient;ctx.fillRect(0,0,1024,512)
for(let j=0;j<120;j++){let x=(Math.sin(j*29)+1)*512,y=115+94*Math.sin(j*9);let g=ctx.createRadialGradient(x,y,1,x,y,46);g.addColorStop(0,'#ffffff1a');g.addColorStop(1,'#ffffff00');ctx.fillStyle=g;ctx.fillRect(x-46,y-46,92,92)}
const skyTex=new T.CanvasTexture(skyCanvas);skyTex.mapping=T.EquirectangularReflectionMapping;skyTex.colorSpace=T.SRGBColorSpace
const grid=new T.GridHelper(1600,160,0x39cfea,0x337daa);grid.position.y=.15;grid.material.transparent=true;grid.material.opacity=.18;s.add(grid)
const buildings=[],labels=[],decor=[]
const look={value:1}
function paint(){
 const i=theme.value,day=i===1||inside.value
 look.value=day?1:i; s.background=new T.Color(day?0xbad5ef:i===0?0x09335b:0x041229)
 s.fog=new T.Fog(s.background,day?330:i?325:245,day?880:i?680:510)
 if(day)s.background=skyTex;sky.intensity=day?1.9:i?1.03:1.35;sun.intensity=day?2.25:i?.8:1.45;grid.visible=i===0&&!inside.value
 for(const o of decor){
 const active=o.name===selected.value?.name&&!inside.value
 o.material.color.set(day?0xffffff:o.name==='site'?(i?0x627689:0x316496):i?0x97aec4:0x67ceff)
 o.material.emissive.set(active?0x006d92:day?0:o.name==='site'?(i?0x020408:0x02142c):i?0x020611:0x042142)
 if(o.rim){o.rim.visible=i===0||active;o.rim.material.color.set(active?0xffc474:i?0xd0f3ff:0x42ddff);o.rim.material.opacity=active?.93:i?.96:.46}
 }}
function markers(){
 labels.splice(0).forEach(a=>a.el.remove())
 function tag(text,pos,fn){const el=document.createElement('button');el.textContent=text;el.onclick=fn;host.append(el);labels.push({pos,el})}
 if(inside.value)return
 for(const o of buildings){
 const b=build.find(t=>t.name===o.name)
 if(selected.value&&selected.value.name!==b.name)continue
 if(!selected.value&&theme.value===2&&o.size.y<65)continue
 tag(o.userData.label+" · "+o.userData.estimated_levels+"F",new V(o.center.x,o.box.max.y+6,o.center.z),()=>focus(b))
 if(selected.value&&[5,6].includes(mode.value))for(const {r:a} of records(mode.value,b)){
 const [x,z,h]=a.slice(-4)
 tag(a[0]+' · '+a.at(-1),new V(o.center.x+x*o.size.x,h+2,o.center.z+z*o.size.z),()=>{open(mode.value);q.value=a[0]})
 }
 }}
function fly(init=false){
 const o=buildings.find(t=>t.name===selected.value?.name)
 let target=o?o.center:new V(0,24,0),pos=o?target.clone().add(new V(-.95,.53,o.center.z<0?1:-1).multiplyScalar(Math.max(62,o.size.y*1.25))):new V(-293,212,-169)
 if(typeof init==='string'){
 const views={
 '庭院':[[-62,2.15,2],[16,8,0]],
 '主楼':[[-43,21,-5],[34,45,-75]],
 '连廊':[[-13,2,-100],[-13,5,-64]],
 '商业街':[[-18,2,-44],[18,4,-63]],
 '球场':[[-91,3,-47],[-56,7,-48]],
 '航拍':[[-259,201,-174],[0,23,0]]}
 if(views[init]){pos=new V(...views[init][0]);target=new V(...views[init][1])}
 }
 if(init==='镜池'){pos=new V(-42,5.6,16);target=new V(8,7,-13)}
 if(inside.value){pos=new V(34.67,2,-67);target=new V(34.67,2.6,-82)}
 ctl.maxPolarAngle=pos.y<10?1.98:1.54;for(const [obj,v] of [[cam.position,pos],[ctl.target,target]])gsap.to(obj,{x:v.x,y:v.y,z:v.z,duration:init||inside.value?0:1.35,ease:'power2.inOut',overwrite:true})
 paint();markers()
}
gsap.ticker.lagSmoothing(0);fly(true)
watch(theme,()=>{paint();markers()});watch([mode,selected,db],()=>{markers();paint()},{deep:true})
new GLTFLoader().load(url,g=>{
 s.add(g.scene)
 g.scene.traverse(o=>{
 if(!o.isMesh)return
 if(o.name.includes('三角镜池')){o.visible=false;return}
 if(o.name.includes('草坪'))o.position.y=.024
 o.material=o.material.clone();o.material.side=T.DoubleSide;o.castShadow=build.some(b=>b.name===o.name);o.receiveShadow=true;decor.push(o);facade(o,look)
 if(!build.some(b=>b.name===o.name))return
 buildings.push(o);o.box=new T.Box3().setFromObject(o);o.center=o.box.getCenter(new V());o.size=o.box.getSize(new V())
 const p=[],a=o.geometry.attributes.position,idx=o.geometry.index
 for(let j=0;j<idx.count;j+=3)for(let k=0;k<3;k++){
 const u=new V().fromBufferAttribute(a,idx.getX(j+k)),v=new V().fromBufferAttribute(a,idx.getX(j+(k+1)%3))
 if(Math.abs(u.y-v.y)<.01&&o.geometry.attributes.color.getX(idx.getX(j+k))>.48&&o.geometry.attributes.color.getZ(idx.getX(j+k))>.76&&u.distanceTo(v)>5&&(Math.abs(u.x-v.x)<.01||Math.abs(u.z-v.z)<.01))p.push(u,v)
 }
 o.rim=new T.LineSegments(new T.BufferGeometry().setFromPoints(p),new T.LineBasicMaterial({transparent:true,depthWrite:false,fog:false}));s.add(o.rim)
 })
 s.userData.loaded=true;r.shadowMap.needsUpdate=true;paint();markers()
},undefined,e=>console.error(e))
const move=landscape(s,theme)
let down
r.domElement.onpointerdown=e=>{down=[e.clientX,e.clientY];tour.value=false}
r.domElement.onpointerup=e=>{
 if(!down||Math.hypot(e.clientX-down[0],e.clientY-down[1])>5||inside.value)return
 const bounds=r.domElement.getBoundingClientRect(),ray=new T.Raycaster();ray.setFromCamera(new T.Vector2((e.clientX-bounds.left)/bounds.width*2-1,1-(e.clientY-bounds.top)/bounds.height*2),cam)
 const hit=ray.intersectObjects(buildings,false)[0];if(hit)focus(build.find(b=>b.name===hit.object.name))
}
let frames=0,last=performance.now()
 watch(quality,v=>level.value=v||2)
 watch(level,v=>{resize();r.shadowMap.enabled=v>1;r.shadowMap.needsUpdate=true})
 r.setAnimationLoop(ms=>{
 if(photo.value){last=ms;frames=0;return}
 frames++
 if(ms-last>2200){
 fps.value=Math.round(frames*1000/(ms-last));frames=0;last=ms
 if(!quality.value&&!document.hidden){
 if(fps.value<23&&level.value>1&&s.userData.loaded)level.value--
 
 }}
 move(ms,level.value,cam)
 ctl.autoRotate=tour.value;ctl.autoRotateSpeed=.75;ctl.update();r.render(s,cam)
 const used=[]
 for(const {pos,el} of labels){
 const a=pos.clone().project(cam),x=(a.x+1)*width/2,y=(1-a.y)*height/2
 el.hidden=a.z>1||a.z< -1||y<height*.22||used.some(([u,v])=>Math.abs(u-x)<93&&Math.abs(v-y)<35)
 if(!el.hidden){used.push([x,y]);el.style.left=x+'px';el.style.top=y+'px'}
 }
})
return fly
}



