/* MFIL Design Studio — WebGL2 room visualiser.
   Floors are projected with a pinhole-camera model (or a user-defined homography for uploaded rooms);
   patterns (planks, herringbone, chevron, basket, tiles, hexagon, checker, sheet) are computed per pixel. */
(() => {
const VS = `#version 300 es
in vec2 a;out vec2 vUV;void main(){vUV=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}`;
const FS = `#version 300 es
precision highp float;
in vec2 vUV;out vec4 o;
uniform sampler2D uImg,uDat,uA,uB;
uniform vec2 uRes;uniform vec4 uCam;uniform int uMode;uniform mat3 uHinv;uniform float uUserSize,uUserRef;
uniform int uPat;uniform vec4 uPP;uniform float uMs,uVar,uGloss,uScale,uRot,uExpo,uWarm,uSplit,uFB,uFS,uMatL;
uniform vec3 uWall;uniform float uWallOn,uWallLum;uniform vec3 uTint;uniform float uTintOn;
const vec3 LW=vec3(.2126,.7152,.0722);
float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
vec2 h2(vec2 p){return fract(sin(vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3))))*43758.5453);}
vec3 lin(vec3 c){return pow(c,vec3(2.2));}vec3 srgb(vec3 c){return pow(max(c,0.),vec3(1./2.2));}
struct P{vec2 uv;vec2 id;float e;float m;};
P mk(vec2 uv,vec2 id,float e,float m){P q;q.uv=uv;q.id=id;q.e=e;q.m=m;return q;}
P plank(vec2 p,float w,float l,float stag){float c=floor(p.x/w);float y=p.y+stag*h1(vec2(c,7.))*l;float r=floor(y/l);vec2 L=vec2(p.x-c*w,y-r*l);vec2 id=vec2(c,r);
 return mk(L+h2(id)*vec2(5.,7.),id,min(min(L.x,w-L.x),min(L.y,l-L.y)),0.);}
P checker(vec2 p,float w,float l){P q=plank(p,w,l,0.);q.m=mod(q.id.x+q.id.y,2.);return q;}
P herring(vec2 p,float w,float l){float n=floor(l/w+.5);p=mat2(.7071,-.7071,.7071,.7071)*p;vec2 q=p/w;float b0=floor((q.x-q.y)/(2.*n));
 for(int i=0;i<3;i++){float b=b0+(i==0?0.:(i==1?-1.:1.));float x=q.x-n*b,y=q.y+n*b;float k=floor(y);
  if(x>=k&&x<k+n){vec2 L=vec2(y-k,x-k);vec2 id=vec2(k,b*2.);return mk(L*w+h2(id)*vec2(5.,7.),id,min(min(L.x,1.-L.x),min(L.y,n-L.y))*w,0.);}
  float k2=floor(x)+1.;if(y>=k2&&y<k2+n){vec2 L=vec2(x-(k2-1.),y-k2);vec2 id=vec2(k2,b*2.+1.);return mk(L*w+h2(id)*vec2(5.,7.),id,min(min(L.x,1.-L.x),min(L.y,n-L.y))*w,0.);}}
 return mk(q*w,vec2(0.),1.,0.);}
P chevron(vec2 p,float w,float l){float cw=l*.7071;float c=floor(p.x/cw);float xl=p.x-c*cw;float s=mod(c,2.)<1.?xl:cw-xl;float rw=w*1.41421;float yy=p.y-s;float r=floor(yy/rw);
 float ac=(yy-r*rw)/1.41421;float al=xl*1.41421;vec2 id=vec2(c,r);return mk(vec2(ac,al)+h2(id)*vec2(5.,7.),id,min(min(ac,w-ac),min(xl,cw-xl)*1.41421),0.);}
P basket(vec2 p,float b){vec2 c=floor(p/b);vec2 L=p-c*b;float sw=b/3.;float ac,al,i;
 if(mod(c.x+c.y,2.)<1.){i=floor(L.x/sw);ac=L.x-i*sw;al=L.y;}else{i=floor(L.y/sw);ac=L.y-i*sw;al=L.x;}
 vec2 id=c*3.+vec2(i,i*.37);return mk(vec2(ac,al)+h2(id)*vec2(5.,7.),id,min(min(ac,sw-ac),min(al,b-al)),0.);}
P hexa(vec2 p,float s){vec2 q=p/s;vec2 r=vec2(1.,1.7320508);vec2 a=mod(q,r)-r*.5;vec2 b=mod(q-r*.5,r)-r*.5;vec2 g=dot(a,a)<dot(b,b)?a:b;vec2 id=floor((q-g)*10.+.5);
 vec2 ag=abs(g);float hd=max(dot(ag,vec2(.5,.8660254)),ag.x);return mk(g*s+h2(id)*vec2(5.,7.),id,(.5-hd)*s,0.);}
void main(){
 vec2 px=vUV*uRes;vec4 img=texture(uImg,vUV);
 if(uMode!=2&&vUV.x<uSplit){o=img;return;}
 vec3 col=lin(img.rgb);vec4 dat=uMode==0?texture(uDat,vUV):vec4(0.);
 float fm=dat.r,shade=dat.g*2.,wm=dat.b,hi=dat.a;vec2 fp=vec2(0.);bool on=false;
 if(uMode==0){if(px.y>uCam.y+1.){float Z=uCam.z*uCam.w/(px.y-uCam.y);fp=vec2((px.x-uCam.x)*Z/uCam.z,Z);on=fm>0.;}}
 else if(uMode==1){vec3 h=uHinv*vec3(px,1.);vec2 u=h.xy/h.z;vec2 e=min(u,1.-u);float d=min(e.x,e.y);vec2 fw=fwidth(u);
   fm=h.z>0.?smoothstep(0.,max(fw.x,fw.y)*1.5,d):0.;fp=u*uUserSize;on=fm>0.;
   shade=clamp(dot(lin(textureLod(uImg,vUV,4.).rgb),LW)/uUserRef,.25,1.8);}
 else {fp=vUV*uUserSize;on=true;fm=1.;shade=1.;}
 if(on){
  float c=cos(uRot),s=sin(uRot);vec2 p=mat2(c,s,-s,c)*fp/uScale+vec2(31.7,17.3);
  P q;
  if(uPat==0)q=mk(p,vec2(0.),1.,0.);else if(uPat==1)q=plank(p,uPP.x,uPP.y,1.);else if(uPat==2)q=plank(p,uPP.x,uPP.y,0.);
  else if(uPat==3)q=herring(p,uPP.x,uPP.y);else if(uPat==4)q=chevron(p,uPP.x,uPP.y);else if(uPat==5)q=basket(p,uPP.x);
  else if(uPat==6)q=hexa(p,uPP.x);else q=checker(p,uPP.x,uPP.y);
  vec2 gx=dFdx(p)/uMs,gy=dFdy(p)/uMs;
  vec3 m=lin((q.m<.5?textureGrad(uA,q.uv/uMs,gx,gy):textureGrad(uB,q.uv/uMs,gx,gy)).rgb);
  m*=1.+(h1(q.id+3.1)-.5)*2.*uVar;
  float fwv=max(length(dFdx(p)),length(dFdy(p)))+1e-5;
  float j=smoothstep(uPP.z,uPP.z+fwv*1.2,q.e);m*=mix(1.-uPP.w,1.,j);
  float L=dot(m,LW);
  if(uTintOn>.5)m=lin(uTint)*clamp(L/uMatL,.55,1.5);
  L=dot(m,LW);m=mix(vec3(L),m,uFS)*uFB;
  vec3 fc=m*shade+vec3(hi*uGloss*(uMode==0?1.:0.));
  if(uMode!=2){float sp=pow(clamp(dot(lin(img.rgb),LW)*1.2-.6,0.,1.),2.)*uGloss*.25*(uMode==0?0.:1.);fc+=sp;}
  col=mix(col,fc,fm);
 }
 if(uWallOn>.5&&wm>0.){float Lp=dot(lin(img.rgb),LW);col=mix(col,lin(uWall)*clamp(Lp/uWallLum,0.,2.2),wm);}
 col*=uExpo;col*=vec3(1.+uWarm*.10,1.+uWarm*.015,1.-uWarm*.12);
 o=vec4(srgb(col),1.);
}`;
const PAT = {sheet:0, plank:1, tile:2, herring:3, chevron:4, basket:5, hex:6, checker:7};

class Engine {
  constructor(canvas, opts = {}) {
    this.c = canvas; this.thumb = !!opts.thumb; this.pre = opts.pre || 't_'; this.base = opts.base || 'img/';
    const gl = this.gl = canvas.getContext('webgl2', {preserveDrawingBuffer: !this.thumb, antialias: false, premultipliedAlpha: false});
    if (!gl) throw new Error('webgl2');
    const sh = (t, s) => {const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x};
    const pr = this.pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr));
    gl.useProgram(pr);
    const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    this.u = {}; const n = gl.getProgramParameter(pr, gl.ACTIVE_UNIFORMS);
    for (let i = 0; i < n; i++) {const a = gl.getActiveUniform(pr, i); this.u[a.name] = gl.getUniformLocation(pr, a.name)}
    ['uImg', 'uDat', 'uA', 'uB'].forEach((k, i) => this.u[k] && gl.uniform1i(this.u[k], i));
    this.aniso = gl.getExtension('EXT_texture_filter_anisotropic');
    this.cache = {}; this.white = this.tex(null);
    this.bind(0, this.white); this.bind(1, this.white); this.bind(2, this.white); this.bind(3, this.white);
  }
  tex(img, repeat = false, mip = true) {
    const gl = this.gl, t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
    if (img) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
    else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([255, 255, 255, 255]));
    const w = repeat ? gl.REPEAT : gl.CLAMP_TO_EDGE;
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, w); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, w);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    if (img && mip) {gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR)}
    else gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    if (img && repeat && this.aniso) gl.texParameterf(gl.TEXTURE_2D, this.aniso.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(8, gl.getParameter(this.aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
    return t;
  }
  bind(unit, t) {const gl = this.gl; gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t)}
  static load(src) {return new Promise((res, rej) => {const i = new Image(); i.crossOrigin = 'anonymous'; i.decoding = 'async'; i.onload = () => res(i); i.onerror = rej; i.src = src})}
  async mat(name) {
    const key = (this.thumb ? this.pre : '') + name;
    if (!this.cache[key]) this.cache[key] = Engine.load(this.base + 'mat/' + key + '.jpg').then(im => {
      let L = .4; try {const cv = document.createElement('canvas'); cv.width = cv.height = 8; const x = cv.getContext('2d'); x.drawImage(im, 0, 0, 8, 8); const d = x.getImageData(0, 0, 8, 8).data; let s = 0; for (let i = 0; i < d.length; i += 4) s += .2126 * (d[i] / 255) ** 2.2 + .7152 * (d[i + 1] / 255) ** 2.2 + .0722 * (d[i + 2] / 255) ** 2.2; L = s / 64} catch (e) {}
      return {t: this.tex(im, true), L};
    });
    return this.cache[key];
  }
  async setRoom(room) {
    const gl = this.gl; this.room = room;
    if (room.user) {
      this.imgT && gl.deleteTexture(this.imgT); this.imgT = this.tex(room.canvas, false, true); this.datT = this.white;
      this.size(room.canvas.width, room.canvas.height); this.mode = 1;
    } else {
      const [im, dt] = await Promise.all([Engine.load(this.base + 'studio/' + room.id + '.jpg'), Engine.load(this.base + 'studio/' + room.id + '_d.png')]);
      this.imgT = this.tex(im, false, false); this.datT = this.tex(dt, false, false); this.size(im.naturalWidth, im.naturalHeight); this.mode = 0;
    }
  }
  size(w, h) {this.c.width = w; this.c.height = h; this.gl.viewport(0, 0, w, h); this.W = w; this.H = h}
  async setDesign(d) {
    const ms = await Promise.all(d.m.map(m => this.mat(m)));
    this.d = d; this.A = ms[0]; this.B = ms[1] || ms[0];
  }
  draw(s) {
    const gl = this.gl, u = this.u, d = this.d; if (!d) return;
    gl.useProgram(this.pr);
    if (this.thumb) {this.mode = 2}
    else {this.bind(0, this.imgT); this.bind(1, this.datT)}
    this.bind(2, this.A.t); this.bind(3, this.B.t);
    const r = this.room || {};
    gl.uniform2f(u.uRes, this.W || this.c.width, this.H || this.c.height);
    gl.uniform4f(u.uCam, r.cx || 0, r.hy || 0, r.f || 1, r.h || 1.5);
    gl.uniform1i(u.uMode, this.mode | 0);
    if (r.user && r.Hinv) gl.uniformMatrix3fv(u.uHinv, false, r.Hinv);
    gl.uniform1f(u.uUserSize, this.thumb ? (s.flat || 1.6) : (r.size || 4)); gl.uniform1f(u.uUserRef, r.ref || .25);
    gl.uniform1i(u.uPat, PAT[d.p] ?? 0);
    gl.uniform4f(u.uPP, d.w, d.l, d.g, d.gc); gl.uniform1f(u.uMs, d.ms); gl.uniform1f(u.uVar, d.v); gl.uniform1f(u.uGloss, (s.gloss ?? d.gl));
    gl.uniform1f(u.uScale, s.scale || 1); gl.uniform1f(u.uRot, (s.rot || 0) * Math.PI / 180);
    gl.uniform1f(u.uExpo, this.thumb ? 1 : (s.expo ?? 1)); gl.uniform1f(u.uWarm, this.thumb ? 0 : (s.warm || 0)); gl.uniform1f(u.uSplit, this.thumb ? 0 : (s.split || 0));
    gl.uniform1f(u.uFB, s.fb ?? 1); gl.uniform1f(u.uFS, s.fs ?? 1); gl.uniform1f(u.uMatL, this.A.L || .3);
    const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);
    const wallOn = !this.thumb && s.wall && r.wall; gl.uniform1f(u.uWallOn, wallOn ? 1 : 0); gl.uniform3fv(u.uWall, hex(s.wall || '#ffffff')); gl.uniform1f(u.uWallLum, (r.wallLum || .6) ** 2.2);
    gl.uniform1f(u.uTintOn, s.tint ? 1 : 0); gl.uniform3fv(u.uTint, hex(s.tint || '#ffffff'));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
}
/* homography: maps unit square corners -> 4 image points */
function homography(pts) {
  const src = [[0, 0], [1, 0], [1, 1], [0, 1]], A = [], B = [];
  for (let i = 0; i < 4; i++) {const [x, y] = src[i], [X, Y] = pts[i]; A.push([x, y, 1, 0, 0, 0, -x * X, -y * X]); B.push(X); A.push([0, 0, 0, x, y, 1, -x * Y, -y * Y]); B.push(Y)}
  for (let c = 0; c < 8; c++) {let m = c; for (let r = c + 1; r < 8; r++) if (Math.abs(A[r][c]) > Math.abs(A[m][c])) m = r; [A[c], A[m]] = [A[m], A[c]]; [B[c], B[m]] = [B[m], B[c]];
    for (let r = 0; r < 8; r++) if (r !== c) {const f = A[r][c] / A[c][c]; for (let k = c; k < 8; k++) A[r][k] -= f * A[c][k]; B[r] -= f * B[c]}}
  const h = B.map((v, i) => v / A[i][i]); return [h[0], h[1], h[2], h[3], h[4], h[5], h[6], h[7], 1];
}
function inv3(m) {const [a, b, c, d, e, f, g, h, i] = m; const A = e * i - f * h, B = -(d * i - f * g), C = d * h - e * g, D = -(b * i - c * h), E = a * i - c * g, F = -(a * h - b * g), G = b * f - c * e, H = -(a * f - c * d), I = a * e - b * d;
  const det = a * A + b * B + c * C; return [A, D, G, B, E, H, C, F, I].map(v => v / det)}
/* row-major [a..i] -> column-major for GLSL mat3 */
const colMajor = m => [m[0], m[3], m[6], m[1], m[4], m[7], m[2], m[5], m[8]];

window.MFILStudio = {Engine, homography, inv3, colMajor};
})();
