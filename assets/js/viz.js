/* MFIL floor visualiser: perspective-maps a floor design into the room photo */
window.MFILViz=function(canvas,opts){
 const Q=[[547.2,685],[1016.8,685],[1619.4,1064],[31.2,1064]],RW=1600,RH=1064;
 const ctx=canvas.getContext('2d');canvas.width=RW;canvas.height=RH;
 const load=s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=s});
 let room,shade,hi,mask;const cache={};
 // homography from unit square to quad
 function homog(q){const [[x0,y0],[x1,y1],[x2,y2],[x3,y3]]=q;const dx1=x1-x2,dx2=x3-x2,dy1=y1-y2,dy2=y3-y2,sx=x0-x1+x2-x3,sy=y0-y1+y2-y3;
  const den=dx1*dy2-dx2*dy1,g=(sx*dy2-dx2*sy)/den,h=(dx1*sy-sx*dy1)/den;
  return [x1-x0+g*x1,x3-x0+h*x3,x0,y1-y0+g*y1,y3-y0+h*y3,y0,g,h]}
 const Hm=homog(Q);const P=(u,v)=>{const w=Hm[6]*u+Hm[7]*v+1;return[(Hm[0]*u+Hm[1]*v+Hm[2])/w,(Hm[3]*u+Hm[4]*v+Hm[5])/w]};
 function tri(c,img,s0,s1,s2,d0,d1,d2){ // affine map texture triangle s->d
  const [u0,v0]=s0,[u1,v1]=s1,[u2,v2]=s2,[x0,y0]=d0,[x1,y1]=d1,[x2,y2]=d2;
  const cx=(x0+x1+x2)/3,cy=(y0+y1+y2)/3,ex=p=>[p[0]+(p[0]-cx)*.012,p[1]+(p[1]-cy)*.012];
  const [X0,Y0]=ex(d0),[X1,Y1]=ex(d1),[X2,Y2]=ex(d2);
  c.save();c.beginPath();c.moveTo(X0,Y0);c.lineTo(X1,Y1);c.lineTo(X2,Y2);c.closePath();c.clip();
  const den=u0*(v2-v1)-u1*v2+u2*v1+(u1-u2)*v0;if(!den){c.restore();return}
  const a=-(v0*(x2-x1)-v1*x2+v2*x1+(v1-v2)*x0)/den,b=(v1*y2+v0*(y1-y2)-v2*y1+(v2-v1)*y0)/den,
   cc=(u0*(x2-x1)-u1*x2+u2*x1+(u1-u2)*x0)/den,d=-(u1*y2+u0*(y1-y2)-u2*y1+(u2-u1)*y0)/den,
   e=(u0*(v2*x1-v1*x2)+v0*(u1*x2-u2*x1)+(u2*v1-u1*v2)*x0)/den,f=(u0*(v2*y1-v1*y2)+v0*(u1*y2-u2*y1)+(u2*v1-u1*v2)*y0)/den;
  c.transform(a,b,cc,d,e,f);c.drawImage(img,0,0);c.restore()}
 function sheet(img,kind){ // build texture plane
  const tw=2048,th=3072,cv=document.createElement('canvas');cv.width=tw;cv.height=th;const c=cv.getContext('2d');
  let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  if(kind==='wood'){const n=14,pw=tw/n,sw=img.width,sh=img.height,scale=sh/th*1.6;
   for(let i=0;i<n;i++){let y=-rnd()*th*.5;while(y<th){const L=th*(.32+rnd()*.3),sx=rnd()*(sw-pw*scale),sy=rnd()*Math.max(1,sh-L*scale);
     c.save();if(rnd()<.5){c.translate(i*pw*2+pw,0);c.scale(-1,1)}
     c.drawImage(img,sx,sy,pw*scale,Math.min(sh-sy,L*scale),i*pw,y,pw,L);c.restore();
     const v=rnd()-.5;c.fillStyle=v>0?`rgba(255,255,255,${v*.12})`:`rgba(0,0,0,${-v*.16})`;c.fillRect(i*pw,y,pw,L);
     c.fillStyle='rgba(0,0,0,.35)';c.fillRect(i*pw,y,pw,2);y+=L}
    c.fillStyle='rgba(0,0,0,.3)';c.fillRect(i*pw,0,1.5,th)}
   return cv}
  const nx=3,ny=5,w=tw/nx,h=th/ny;
  for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const sx=rnd()*img.width*.3,sy=rnd()*img.height*.3;c.drawImage(img,sx,sy,img.width*.7,img.height*.7,i*w,j*h,w,h)}
  c.strokeStyle='rgba(0,0,0,.3)';c.lineWidth=3;for(let i=1;i<nx;i++){c.beginPath();c.moveTo(i*w,0);c.lineTo(i*w,th);c.stroke()}for(let j=1;j<ny;j++){c.beginPath();c.moveTo(0,j*h);c.lineTo(tw,j*h);c.stroke()}
  return cv}
 function floor(tex){const cv=document.createElement('canvas');cv.width=RW;cv.height=RH;const c=cv.getContext('2d');
  const N=26,M=26,tw=tex.width,th=tex.height;
  // v: 0 far .. 1 near ; texture y runs far->near; foreshortened cells denser far away
  for(let i=0;i<N;i++)for(let j=0;j<M;j++){const u0=i/N,u1=(i+1)/N,v0=j/M,v1=(j+1)/M;
   const s=[[u0*tw,v0*th],[u1*tw,v0*th],[u1*tw,v1*th],[u0*tw,v1*th]],d=[P(u0,v0),P(u1,v0),P(u1,v1),P(u0,v1)];
   tri(c,tex,s[0],s[1],s[2],d[0],d[1],d[2]);tri(c,tex,s[0],s[2],s[3],d[0],d[2],d[3])}
  c.globalCompositeOperation='multiply';c.drawImage(shade,0,0);
  c.globalCompositeOperation='screen';c.globalAlpha=.55;c.drawImage(hi,0,0);c.globalAlpha=1;
  c.globalCompositeOperation='destination-in';c.drawImage(mask,0,0);return cv}
 let cur=null,fade=null;
 async function set(key,src,kind){
  if(!room){[room,shade,hi,mask]=await Promise.all([load(opts.base+'viz_room.jpg'),load(opts.base+'viz_shade.png'),load(opts.base+'viz_hi.png'),load(opts.base+'viz_mask.png')])}
  let layer=null;
  if(key!=='original'){if(!cache[key]){const t=await load(src);if(!t)return;cache[key]=floor(sheet(t,kind))}layer=cache[key]}
  const from=cur;cur=layer;const t0=performance.now();cancelAnimationFrame(fade);
  (function step(t){const k=Math.min(1,(t-t0)/600);ctx.globalAlpha=1;ctx.drawImage(room,0,0);
   if(from){ctx.globalAlpha=1-k;ctx.drawImage(from,0,0)}if(layer){ctx.globalAlpha=k;ctx.drawImage(layer,0,0)}ctx.globalAlpha=1;
   if(k<1)fade=requestAnimationFrame(step)})(t0)}
 return{set}};
