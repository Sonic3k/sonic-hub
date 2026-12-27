// nav-test.mjs: a walker before the flank of a car that stands across his walk goes round it (engine/nav.js alone, with the least of a page round it)   node tools/nav-test.mjs
const L={}; globalThis.addEventListener=(k,f)=>{(L[k]=L[k]||[]).push(f)}; globalThis.innerWidth=1280; globalThis.innerHeight=720;
const dom={addEventListener(){},clientWidth:1280,clientHeight:720,getBoundingClientRect:()=>({left:0,top:0,width:1280,height:720}),setPointerCapture(){},focus(){}};
const THREE=await import('three');
const { setupNav } = await import('../engine/nav.js'); const cam=new THREE.PerspectiveCamera(70,1.7,.1,100); const key=(c,d)=>{for(const f of L[d?'keydown':'keyup'])f({code:c,target:null,preventDefault(){}})};
const turned={push(){},depth(){return 0}};
let bad = 0;
function run(name,{extra=[],solids=[],ride=0,secs=20,want=true,shift=false}){ const n=setupNav(cam,dom,solids,{}, {start:[0,1.52,0,0,0],turned,extra}); n.setWorld({solids,extra,turned,area:[[-6,-60,6,10]]}); n.setPose(0,1.52,0,0,0); if(ride) n.setRide(ride); key('KeyW',true); if(shift) key('ShiftLeft',true); let far=0,t=0,past=null; for(;t<secs;t+=1/60){ n.update(1/60); far=Math.max(far,Math.abs(n.pos.x)); if(past===null&&n.pos.z<-9) past=t; } key('KeyW',false); key('ShiftLeft',false); const ok=(past!==null)===want; if (!ok) bad++; console.log(ok ? 'PASS' : 'FAIL', '·', name,'— past it after',past===null?'never':past.toFixed(1)+' s',', at most',far.toFixed(2),'m to the side, ends at z',n.pos.z.toFixed(1)); L.keydown=[];L.keyup=[]; }
// a car 4.6 × 1.9 across his way: its flank faces him
const car=(x,z)=>({x0:x-2.3,x1:x+2.3,z0:z-.95,z1:z+.95,y0:0,y1:1.5}), wall={x0:-6,x1:2.5,z0:-5.2,z1:-5,y0:0,y1:2};
run('on foot, a car in the middle of his way',{extra:[car(0,-5)]}); run('on foot, a car nearer one side',{extra:[car(1,-5)]}); run('on the scooter',{extra:[car(0.4,-5)],ride:6}); run('hurrying',{extra:[car(0,-5)],shift:true});
run('two cars, no gap between: he stands',{extra:[car(-2.4,-5),car(2.4,-5),car(6.9,-5),car(-6.9,-5)],want:false}); run('a wall with its end 2.7 m off: he stands, as before',{solids:[wall],want:false});
console.log(bad ? `${bad} FAILED` : 'nav: all passed'); process.exit(bad ? 1 : 0);
