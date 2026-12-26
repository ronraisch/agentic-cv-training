// The printed worked cases remain readable without scripting.
(() => {
  const el = document.querySelector('[data-probe]');
  const slider = el.querySelector('input');
  const canvas = el.querySelector('canvas');
  const g = canvas.getContext('2d');
  const ink = '#18364d', sea = '#087267', rust = '#bb4e1e';
  const rect = (x,y,w,h,c) => {g.fillStyle=c; g.fillRect(x,y,w,h)};
  const label = (x,y,t,c=ink) => {g.fillStyle=c; g.fillText(t,x,y)};
  function line(x,y,u,v,c=ink) {
    g.beginPath(); g.strokeStyle=c; g.lineWidth=3;
    g.moveTo(x,y); g.lineTo(u,v); g.stroke();
  }
  const fmt = n => +n.toFixed(3);
  const probes = {
    training(n) {
      const eta=n/10;
      line(30,120,570,120);
      let e=-3;
      for(let i=0;i<7;i++) {
        const next=e*(1-eta);
        const a=55+i*70;
        line(a,120-e*6,a+70,120-next*6,sea);
        rect(a-4,116-e*6,8,8,rust);
        e=next;
      }
      label(20,30,'Seven steps at learning rate '+eta);
      label(20,220,'Start −3'); label(350,220,'End '+fmt(e));
      return 'Learning rate '+eta+' · final error '+fmt(e);
    },
    cnns(s) {
      const span=3+2*s;
      for(let i=0;i<span;i++){
        rect(85+54*i,22,49,38,'#ddeaf3'); label(101+54*i,49,i);
      }
      for(let i=0;i<3;i++){
        rect(85+i*s*54,75+i*50,157,35,[sea,rust,ink][i]);
        label(95+i*s*54,100+i*50,'window '+(i+1),'white');
      }
      return 'First stride '+s+' · three windows span '+span+' pixels';
    },
    vit(n) {
      const side = 7*2**n, p=224/side;
      rect(20,10,224,224,'#e0ebf4');rect(41,41,5,8,rust);
      for(let i=0;i<=side;i++){
        rect(20+i*p,10,1,224,ink);rect(20,10+i*p,224,1,ink);
      }
      label(275,65,'Patch width '+p+' px');
      label(275,115,side+' × '+side+' spatial tokens');
      label(275,165,side**4+' pair scores',sea);
      return 'Patch width '+p+' px · '+side**2+' tokens · '+side**4+' scores';
    },
    detection(d) {
      rect(35,45,150,150,'#b5d4f4');rect(35+15*d,45,150,150,'#f9c6a5');
      rect(35+15*d,45,150-15*d,150,sea);
      label(325,95,'Overlap width '+(10-d)+' px',sea);
      label(325,140,'Union width '+(10+d)+' px');
      const iou=(10-d)/(10+d);
      return 'Offset '+d+' px · IoU '+fmt(iou)+' · '+(iou>.5?'suppress second':'keep both');
    },
    'segmentation-head'(w) {
      rect(30,40,25,150,rust);rect(55,40,(w-1)*25,150,sea);
      rect(30+w*25,40,25,150,'#5378bf');
      label(30,220,'Missed column',rust);label(235,220,'Shared',sea);label(390,220,'Extra column','#345591');
      return 'Width '+w+' px · intersection '+(w-1)+' · union '+(w+1)+' · IoU '+fmt((w-1)/(w+1));
    },
    '3d'(d) {
      const near=120/(d+1), far=120/(d-1), z=120/d;
      line(30,130,565,130);
      rect(30+near*4,118,(far-near)*4,24,'#95dcd4');
      line(30+z*4,85,30+z*4,154,rust);
      label(30,42,'Stereo depth and ±1 px disparity error');
      label(30,188,'0 m');label(480,188,'120 m');
      return 'Disparity '+d+' px · '+fmt(z)+' m · range '+fmt(near)+' to '+fmt(far)+' m';
    },
    deployment(b) {
      const wait=5*(b-1), run=8+2*b;
      rect(25,90,wait*4.5,55,rust);rect(25+wait*4.5,90,run*4.5,55,sea);
      line(250,60,250,160);
      label(200,45,'50 ms budget');label(25,195,'Wait '+wait+' ms',rust);label(285,195,'Compute '+run+' ms',sea);
      return 'Batch '+b+' · first response '+(wait+run)+' ms · '+fmt(run/b)+' ms per image on device';
    }
  };
  function draw() {
    g.clearRect(0,0,600,240);
    g.font='22px system-ui';
    el.querySelector('output').textContent=probes[el.dataset.probe](+slider.value);
  }
  slider.addEventListener('input',draw);
  el.querySelector('button').addEventListener('click',()=>{slider.value=slider.defaultValue;draw()});
  draw();
})();
