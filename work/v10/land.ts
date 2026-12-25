import * as T from 'three'
import {Reflector} from 'three/addons/objects/Reflector.js'
import leaf from './leaves.png'
import mask from './alpha.png'
export function landscape(s,theme){
let seed=31
const rand=()=>((seed=seed*16807%2147483647)/2147483647)
const V=T.Vector3, obj=new T.Object3D()
const pool=[[-6,-9],[-6,39],[-31,-2]]
function safe(x,z,d){
 const p=new V(x,0,z),v=pool.map(([a,b])=>new V(a,0,b))
 return new T.Triangle(...v).closestPointToPoint(p,new V()).distanceTo(p)>d
}
const water=new Reflector(new T.ShapeGeometry(new T.Shape(pool.map(([x,z])=>new T.Vector2(x,-z)))),{color:0x7892a5,textureWidth:512,textureHeight:512,clipBias:.00015})
water.rotation.x=-Math.PI/2;water.position.y=.525;s.add(water)
function mesh(g,c,parent=s){let m=new T.Mesh(g,new T.MeshStandardMaterial({color:c}));parent.add(m);return m}
function box(p,x,y,z,w,h,d,c){let m=mesh(new T.BoxGeometry(w,h,d),c,p);m.position.set(x,y,z);return m}
pool.forEach(([x,z],i)=>{const [a,b]=pool[(i+1)%3];box(s,(a+x)/2,.49,(b+z)/2,Math.hypot(x-a,z-b),.12,.24,0x59616a).rotation.y=-Math.atan2(b-z,a-x)})
const loader=new T.TextureLoader(),map=loader.load(leaf);map.colorSpace=T.SRGBColorSpace
const leaves=new T.InstancedMesh(new T.PlaneGeometry(1,1),new T.MeshStandardMaterial({map,alphaMap:loader.load(mask),alphaToCoverage:true,alphaTest:.13,side:T.DoubleSide,roughness:.86}),22000)
const wood=new T.InstancedMesh(new T.CylinderGeometry(.065,.14,1,7),new T.MeshStandardMaterial({color:0x614935}),2000)
leaves.castShadow=true;wood.castShadow=true;s.add(leaves,wood)
let a=0,b=0
function branch(start,end,w){
 const delta=end.clone().sub(start);obj.position.copy(start).lerp(end,.5);obj.scale.set(w,delta.length(),w);obj.quaternion.setFromUnitVectors(new V(0,1,0),delta.normalize());obj.updateMatrix();wood.setMatrixAt(b++,obj.matrix)
}
function tree(x,z,near=false){
 if(!safe(x,z,3.4))return
 const h=4.6+rand()*2.8,y=.4+h*.42
 branch(new V(x,.35,z),new V(x,y+1,z),1.2)
 for(let i=0;i<6;i++){
 const t=i*1.05+rand()*.4,tip=new V(x+Math.sin(t)*1.5,y+rand()*1.8+1,z+Math.cos(t)*1.5)
 branch(new V(x,y-.6,z),tip,.6)
 for(let j=0;j<(near?31:10);j++){
 obj.position.copy(tip).add(new V(rand()*2-1,rand()*2-.45,rand()*2-1));obj.rotation.set(rand()*3,rand()*6,rand()*3);obj.scale.setScalar(near?2.8:3.5);obj.updateMatrix();leaves.setMatrixAt(a,obj.matrix);leaves.setColorAt(a++,new T.Color().setHSL(.19+rand()*.08,.42,.37+rand()*.31))
 }
 }
}
for(let i=-16;i<=16;i++){tree(i*7,-111);tree(i*7,114);tree(101,i*7);tree(-111,i*7)}
for(let z=-58;z<65;z+=8){tree(-2,z,true);if(z< -12||z>42)tree(-18,z,true)}
for(let x=-72;x<80;x+=9)tree(x,-27,true)
leaves.count=a;wood.count=b
const walkers=Array.from({length:16},(_,i)=>{
 const g=new T.Group();s.add(g)
 const shirt=[0x486481,0xe3d2c7,0xab7658,0x293344][i%4]
 mesh(new T.SphereGeometry(.144,9,8),0xb88669,g).position.y=1.62
 mesh(new T.SphereGeometry(.15,9,7),0x211d20,g).position.y=1.69
 mesh(new T.CylinderGeometry(.215,.165,.59,8),shirt,g).position.y=1.19
 const limbs=[]
 for(const sign of [-1,1])for(const arm of [false,true]){
 const joint=new T.Group();g.add(joint);joint.position.set(sign*(arm?.226:.098),arm?1.43:.92,0)
 const limb=mesh(new T.CylinderGeometry(arm?.068:.095,arm?.043:.065,arm?.65:.86,7),arm?shirt:0x222f43,joint);limb.position.y=arm?-.31:-.43
 if(!arm)box(joint,0,-.86,.045,.14,.1,.26,0x191e25)
 limbs.push(joint)
 }
 return {g,limbs}
})
const bus=new T.Group();s.add(bus)
box(bus,0,1.83,0,10.5,2.68,2.55,0x1165b8);box(bus,0,3.22,0,10.55,.16,2.63,0xe3edf4)
for(const side of [-1,1]){
 for(let i=-4;i<=4;i++)box(bus,i,2.24,side*1.29,.95,1.46,.045,0x102637)
 box(bus,5.27*side,2,0,.06,1.95,2.46,0x142736)
 for(const x of [-3.4,3.4]){let m=mesh(new T.CylinderGeometry(.54,.54,.31,20),0x15191e,bus);m.rotation.x=1.57;m.position.set(x,.56,side*1.23)}
}
const lights=new T.Group();s.add(lights)
const canvas=document.createElement('canvas');canvas.width=canvas.height=128
const ctx=canvas.getContext('2d'),grad=ctx.createRadialGradient(64,64,0,64,64,64)
grad.addColorStop(0,'#ffce86');grad.addColorStop(1,'rgba(255,188,113,0)');ctx.fillStyle=grad;ctx.fillRect(0,0,128,128)
const glow=new T.MeshBasicMaterial({map:new T.CanvasTexture(canvas),transparent:true,opacity:.6,blending:T.AdditiveBlending,depthWrite:false})
for(let z=-60;z<64;z+=13)for(let x of [-4,-19]){
 if(!safe(x,z,6))continue
 box(s,x,1.76,z,.08,2.7,.08,0x394352)
 const lamp=box(lights,x,3.15,z,.37,.23,.37,0xffcc88);lamp.material.emissive.set(0xffe2aa)
 const halo=new T.Mesh(new T.PlaneGeometry(16,16),glow);halo.rotation.x=-1.57;halo.position.set(x,.59,z);lights.add(halo)
}
for(const [x,z] of [[-42,-30],[-65,1],[-59,46],[-22,44],[1,5],[0,40],[21,4],[38,6],[60,0],[47,-35],[15,-49],[-31,-21],[-46,-22]]){
 if(!safe(x,z,3))continue
 const h=new T.Mesh(new T.PlaneGeometry(19,19),glow);h.rotation.x=-1.57;h.position.set(x,.57,z);lights.add(h)
}
const trunkCount=wood.count,leafCount=leaves.count
const night={value:1}
water.material.uniforms.night=night
water.material.vertexShader='varying vec2 pond;\n'+water.material.vertexShader.replace('void main() {','void main() { pond=position.xy*vec2(1.,-1.);')
water.material.fragmentShader='varying vec2 pond; uniform float night;\n'+water.material.fragmentShader.replace('vec4 base = texture2DProj( tDiffuse, vUv );',`
 vec2 st=vUv.xy/vUv.w;
 float ripple=sin(pond.y*9.4+sin(pond.x*4.))*0.00036;
 vec4 base=texture2D(tDiffuse,st+vec2(ripple,ripple*.6));
 `).replace('blendOverlay( base.rgb, color )', 'base.rgb*vec3(.56,.76,.86)+vec3(.001,.009,.018)')
const banks=new T.Group();s.add(banks)
for(let i=0;i<5;i++){
 const z=-6+i*9
 const lamp=box(banks,-5.5,1.15,z,.14,1.38,.14,0x263442)
 const bulb=box(banks,-5.5,1.89,z,.34,.22,.34,0xffda92)
 bulb.material.emissive.set(0xffc875);bulb.material.emissiveIntensity=3
}
const original=water.onBeforeRender
let tier=2
let key='',lastUpdate=-1
water.onBeforeRender=function(renderer,scene,camera,...rest){
 const next=[theme.value,levelKey(),s.userData.loaded,camera.aspect,...camera.matrixWorld.elements].join(',')
 const now=performance.now()
 if(next!==key||tier>1&&now-lastUpdate>250){
 original.call(this,renderer,scene,camera,...rest);key=next;lastUpdate=now
 }
}
function levelKey(){return tier}
const markers=new T.Group();s.add(markers)
const glowBulb=new T.MeshBasicMaterial({color:0xffe2aa})
const bulbs=new T.InstancedMesh(new T.SphereGeometry(.19,6,4),glowBulb,150)
let count=0
for(let x=-96;x<97;x+=15)for(let z of [-106,109,-30,7]){
 if(!safe(x,z,1))continue
 bulbs.setMatrixAt(count++,new T.Matrix4().makeTranslation(x,2.5,z))
}
bulbs.count=count;markers.add(bulbs)
for(let i=0;i<5;i++)box(bus,i*1.8-3.6,3.42,0,1.65,.25,1.6,0xa3afbd)
for(let side of [-1,1]){const l=box(bus,5.28, .84,side*.88,.08,.18,.44,0xffffff);l.material.emissive.set(0xffffcc)}
return (ms,level,cam)=>{
 tier=level;banks.visible=theme.value===2;night.value=Number(banks.visible);markers.visible=theme.value===2
 lights.visible=theme.value===2
 const k=level===1?1.5:1
 leaves.count=leafCount
 if(leaves.userData.step!==k){
 const index=leaves.geometry.index
 if(!leaves.userData.src)leaves.userData.src=leaves.instanceMatrix.array.slice()
 let j=0
 for(let i=0;i<leafCount;i+=k){const a=Math.floor(i)*16;leaves.instanceMatrix.array.set(leaves.userData.src.subarray(a,a+16),j++*16)}
 leaves.userData.step=k;leaves.userData.total=j;leaves.instanceMatrix.needsUpdate=true
 }
 leaves.count=leaves.userData.total

 lights.visible=theme.value===2
 bus.position.set(ms*.007%240-120,.15,-104)
 walkers.forEach(({g,limbs},i)=>{
 const x=-.6+i%4*.82,z=((ms*.00125+i*29)%108-54)*(i%2?1:-1)
 g.visible=safe(x,z,1);g.position.set(x,.46,z);g.rotation.y=i%2?0:Math.PI
 limbs.forEach((l,j)=>l.rotation.x=Math.sin(ms*.005+i)*.43*([1,2].includes(j)?1:-1))
 })
}
}
