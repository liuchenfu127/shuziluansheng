import * as T from 'three'
export function facade(o,mode){
 const building=/^P[12]_/.test(o.name)
 const lawn=o.name.includes('草坪'),stone=o.name.includes('花岗岩')
 const site=o.name==='site';if(!(building||lawn||stone||site))return
 const m=o.material
 m.customProgramCacheKey=()=>site?'city9':building?'glass7':lawn?'grass7':'stone7'
 m.onBeforeCompile=shader=>{
 shader.uniforms.look=mode;shader.uniforms.irr={value:irr}
 shader.vertexShader='varying vec3 wp;\n'+shader.vertexShader.replace('#include <worldpos_vertex>','#include <worldpos_vertex>\nwp=(modelMatrix*vec4(transformed,1.)).xyz;')
 shader.fragmentShader='varying vec3 wp; uniform float look;uniform sampler2D irr; float hash7(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}\n'+shader.fragmentShader.replace('#include <opaque_fragment>',(site?`
 if(look>1.5){
 vec3 N=inverseTransformDirection(normal,viewMatrix);
 if(wp.y<1.1){vec3 illum=texture2D(irr,clamp(wp.xz/300.+.5,.001,.999)).rgb;outgoingLight=vColor.g>vColor.r*1.6?vec3(.018,.082,.029)+illum*vec3(.13,.43,.09):outgoingLight*.58+illum*.68;}
 else{
 outgoingLight*=.33;
 if(abs(N.y)<.4){
 vec2 cell=vec2((abs(N.x)>.5?wp.z:wp.x)/3.,wp.y/3.5);
 if(fract(cell.x)<.64&&fract(cell.y)>.32&&hash7(floor(cell))>.88)outgoingLight+=vec3(.18,.103,.041);}
 }}
 `:building?`
 vec3 C=vColor.rgb;
 bool pane=C.b>C.r*2.9 && C.b>.11 && C.b<.54;
 bool trim=C.r>.48 && C.g>.64 && C.b>.76;
 vec3 N=inverseTransformDirection(normal,viewMatrix);
 float u=abs(N.x)>.5?wp.z:wp.x;
 vec2 coord=vec2(u/1.62,wp.y/4.1);
 vec2 tile=fract(coord);
 float unit=hash7(floor(coord));
 if(pane&&abs(N.y)<.4){
 vec3 eye=normalize(cameraPosition-wp),R=reflect(-eye,N);
 float fres=pow(1.-abs(dot(N,eye)),3.);
 float cloud=sin(R.x*12.+R.z*7.)*.04+cos(R.y*18.)*.045;
 vec3 sky=mix(vec3(.032,.085,.137),vec3(.53,.76,.96),smoothstep(-.22,.7,R.y+cloud));
 float horizon=.08+.24*hash7(vec2(floor(atan(R.z,R.x)*16.),2.));
 sky*=mix(.32,1.,smoothstep(horizon-.01,horizon+.01,R.y));
 vec3 interior=mix(vec3(.012,.046,.091),vec3(.076,.174,.255),unit);
 if(unit>.69&&tile.y>.44)interior+=.064;
 vec3 glass=mix(interior,sky,.45+.38*fres);
 if(look<.5)glass*=vec3(.22,.65,1.25);
 if(look>1.5){
 glass=glass*.15+vec3(.002,.006,.014);
 float room=hash7(vec2(floor(coord.x/3.),floor(coord.y)));
 glass+=vec3(.018,.045,.078)*pow(max(R.y+.18,0.),2.);
 if((room>.845||wp.y<6.&&room>.45)&&tile.y>.15&&tile.y<.87){
 float lamp=smoothstep(.68,.84,tile.y);
 glass+=vec3(1.,.613,.29)*(.21+lamp*.68+unit*.29);
 if(tile.x<.14||tile.y<.34&&unit>.53)glass*=.37;
 }
 
 if(unit>.946&&tile.y>.16&&tile.y<.85)glass+=vec3(.94,.69,.4)*(.52+.28*tile.y);
 }
 float seam=min(tile.x,1.-tile.x);
 outgoingLight=mix(glass*.48,glass,smoothstep(.005,.021,seam+fwidth(coord.x)*.25));
 }else if(look>1.5){outgoingLight*=.46;if(trim){outgoingLight=abs(N.y)<.45?vec3(.47,.83,1.):vec3(.046,.083,.13);}}
 else if(trim&&look>.5){outgoingLight=mix(vec3(.32,.34,.36),vec3(.78,.82,.85),N.y*.5+.5);}
 `:lawn?`
 vec2 q=wp.xz;
 float footprint=max(length(dFdx(q)),length(dFdy(q)));
 float grain=(hash7(floor(q*24.))-.5)*(1.-smoothstep(.015,.12,footprint));
 float rows=sin((q.x*.96+q.y*.28)*1.42);
 float variation=.055*sin(q.x*.29+sin(q.y*.46))+.05*cos(q.y*.38+q.x*.23);
 vec3 grass=mix(vec3(.057,.177,.032),vec3(.124,.314,.055),.48+.16*rows+variation+grain*.5);
 vec3 lighting=texture2D(irr,q/300.+.5).rgb;
 outgoingLight=grass*(look>1.5?vec3(.26,.39,.28)+lighting*3.6:vec3(.94)+min(outgoingLight,vec3(.32)));
 `:`

 vec2 uv=wp.xz*vec2(.85,1.6);uv.x+=mod(floor(uv.y),2.)*.5;
 vec2 gap=abs(fract(uv)-.5);
 outgoingLight*=.78+.21*hash7(floor(uv));
 if(max(gap.x,gap.y)>.491)outgoingLight*=.73;
 if(mod(wp.x,6.)<.48)outgoingLight*=.63;
 `)+'\nif(look>1.5&&wp.y<.45&&wp.y>.41)outgoingLight+=texture2D(irr,wp.xz/300.+.5).rgb;\n#include <opaque_fragment>')
 }
}

const cn=document.createElement('canvas');cn.width=cn.height=1024
const ctx=cn.getContext('2d');ctx.fillStyle='#010204';ctx.fillRect(0,0,1024,1024);ctx.globalCompositeOperation='lighter'
function light(x,z,r,a){
 const u=(x+150)*1024/300,v=(z+150)*1024/300,d=r*1024/300
 const g=ctx.createRadialGradient(u,v,0,u,v,d)
 g.addColorStop(0,'rgba(255,195,115,'+a+')');g.addColorStop(.4,'rgba(252,180,100,'+a*.36+')');g.addColorStop(1,'rgba(220,150,70,0)')
 ctx.fillStyle=g;ctx.fillRect(u-d,v-d,d*2,d*2)
}
for(let i=-99;i<105;i+=15){for(const z of [-106,109,-30,7])light(i,z,13,.41);for(const x of [-103,97,-9])light(x,i,14,.42)}
for(let i=-72;i<80;i+=9){light(i,-54,10,.29);light(i,61,10,.26)}
const irr=new T.CanvasTexture(cn);irr.flipY=false
