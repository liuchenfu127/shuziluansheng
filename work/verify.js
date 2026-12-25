const fs=require('fs'),html=fs.readFileSync('outputs/Twin.html','utf8')
global.window=global;global.innerWidth=1440;global.innerHeight=900;global.devicePixelRatio=1;global.atob=s=>Buffer.from(s,'base64').toString('binary')
let els={},gl=new Proxy({},{get:(o,k)=>()=>true})
function elem(){return {style:{},classList:{toggle(){}},append(){},replaceChildren(){},getContext:()=>gl}}
global.document={getElementById:k=>els[k]||(els[k]=elem()),createElement:elem}
eval(html.split('<script>')[1].split('</script>')[0]+ `
for(let i=0;i<4;i++){mode=i;for(let b of build){focusB(b);$('solo').onclick();home()}}
$('plan').onclick()
for(let i=0;i<m.nodes.length;i++){
let v=m.bufferViews[i*4+3],ar=new Uint32Array(a.buffer,28+len+v.byteOffset,v.byteLength/4)
if(!ar.every(j=>j<m.accessors[i*4].count))throw Error('index')}
console.log(build.length, $('titleB').textContent, $('summary').innerHTML)`)
