import * as THREE from 'three';
import { cao, fbm, noise, hash2, smooth, songZ, lachZ, duongX, clamp, lerp, Rng } from './util.js';
const W = 1720, D = 2500, Z0 = -1300; // vùng dựng hình
export const LANG = [[-430, 330], [420, -300], [360, 640]];
function toMau() { // ảnh màu mặt đất: ruộng gốc rạ, bờ ruộng, đường, bãi lau, bùn hai bờ
  const w = 2064, h = 3000, c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'), im = g.createImageData(w, h), d = im.data;
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const x = (i / w - .5) * W, z = Z0 + j / h * D, n = fbm(x * .02, z * .02, 3), m = noise(x * .35, z * .35), f = noise(x * .004 + 2, z * .004);
    const u = (x * .966 + z * .259 + n * 7) / 46, v = (z * .966 - x * .259 + n * 7) / 32, iu = Math.floor(u), iv = Math.floor(v + (iu & 1) * .5), fu = u - iu, fv = v + (iu & 1) * .5 - iv, k = hash2(iu + 900, iv + 900);
    let r = 146 + k * 26, gg = 124 + k * 16, b = 76 + k * 10; if (k > .74) { r = 112; gg = 116; b = 66; } else if (k < .14) { r = 118; gg = 98; b = 68; }
    const soc = Math.sin((k > .5 ? u : v) * 6.283 * 7) * 5; r += soc; gg += soc; b += soc * .6;
    const bo = Math.min(Math.min(fu, 1 - fu) * 46, Math.min(fv, 1 - fv) * 32); { const e = 1 - smooth(.7, 2, bo); r = lerp(r, 92, e); gg = lerp(gg, 96, e); b = lerp(b, 54, e); }
    const rung = smooth(.55, .72, f) * (Math.abs(x) > 250 || z < -500 || z > 560 ? 1 : 0); r = lerp(r, 74, rung); gg = lerp(gg, 90, rung); b = lerp(b, 48, rung);
    const dd = Math.min(Math.abs(z - songZ(x)), x > -210 ? Math.abs(z - lachZ(x)) + 12 : 999), ct = 1 - smooth(46, 84, dd + n * 24); r = lerp(r, 158, ct); gg = lerp(gg, 138, ct); b = lerp(b, 100, ct); const bun = 1 - smooth(38, 50, dd + n * 8); r = lerp(r, 98, bun); gg = lerp(gg, 82, bun); b = lerp(b, 60, bun);
    if (z < -30 || (z > 40 && z < 440)) { const q = Math.abs(x - duongX(z) + (n - .5) * 6), e = 1 - smooth(5.5, 9, q); r = lerp(r, 172, e); gg = lerp(gg, 146, e); b = lerp(b, 108, e); }
    const giam = smooth(.35, .7, fbm(x * .03 + 4, z * .03, 3)) * (Math.abs(x) < 330 && z > 40 && z < 430 ? .55 : .12); r = lerp(r, 132, giam); gg = lerp(gg, 112, giam); b = lerp(b, 80, giam);
    const s = .80 + m * .2 + n * .16, o = (j * w + i) * 4; d[o] = r * s; d[o + 1] = gg * s; d[o + 2] = b * s; d[o + 3] = 255;
  } g.putImageData(im, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function luoi(w, d, nx, nz, x0, z0) { const g = new THREE.PlaneGeometry(w, d, nx, nz); g.rotateX(-Math.PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i) + x0, z = p.getZ(i) + z0; p.setXYZ(i, x, cao(x, z), z); } g.computeVertexNormals(); return g; }
export function diaHinh(scene) {
  const dat = new THREE.Mesh(luoi(W, D, 330, 480, 0, Z0 + D / 2), (() => { const m = new THREE.MeshLambertMaterial({ map: toMau() }); m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvW = position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
      varying vec3 vW; float hh(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x); } float nn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y); }`).replace('#include <map_fragment>', `#include <map_fragment>
      float dG=length(vW-cameraPosition), gan=1.-smoothstep(120.,420.,dG); vec2 q=vW.xz; float ra=nn(q*vec2(3.2,1.1))*.55+nn(q*6.5)*.45, to=nn(q*.55); float dom=smoothstep(.62,.8,nn(q*1.7+7.)); diffuseColor.rgb*=mix(1.,.62+.62*ra+.18*to,.35+.65*gan); diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.62,.60,.52),dom*gan*.75);`); }; return m; })()); scene.add(dat);
  const xa = new THREE.Mesh(luoi(5200, 5600, 110, 120, 0, 0), new THREE.MeshLambertMaterial({ color: 0x66704a })); const q = xa.geometry.attributes.position; for (let i = 0; i < q.count; i++) if (Math.abs(q.getX(i)) < W / 2 + 10 && q.getZ(i) > Z0 - 10 && q.getZ(i) < Z0 + D + 10) q.setY(i, q.getY(i) - 14); scene.add(xa);
  // nước
  const nuoc = new THREE.ShaderMaterial({ transparent: true, uniforms: { t: { value: 0 }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sky: { value: new THREE.Color() }, fogD: { value: .001 } },
    vertexShader: 'varying vec3 w; void main(){ vec4 p = modelMatrix*vec4(position,1.); w=p.xyz; gl_Position = projectionMatrix*viewMatrix*p; }',
    fragmentShader: `varying vec3 w; uniform float t, fogD; uniform vec3 sunDir, sunCol, sky;
      float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);} float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
      float s(vec2 p){return n(p*.16+vec2(t*.5,0.))+.5*n(p*.42+vec2(t*.9,t*.2))+.25*n(p*1.1+vec2(t*1.4,-t*.4));}
      void main(){ vec2 p=w.xz; float e=.5; vec3 N=normalize(vec3(s(p)-s(p+vec2(e,0.)),2.1,s(p)-s(p+vec2(0.,e)))); vec3 V=normalize(cameraPosition-w); float F=pow(1.-max(dot(N,V),0.),3.); vec3 R=reflect(-normalize(sunDir),N);
      vec3 c=mix(vec3(.115,.120,.080)*(.22+length(sunCol)*.42+length(sky)*.45),sky*.62,.10+.62*F); c+=sunCol*pow(max(dot(R,V),0.),70.)*.45; float d=length(cameraPosition-w); c=mix(sky,c,exp(-d*d*fogD*fogD));
      gl_FragColor=vec4(c,.86);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` });
  const mn = new THREE.Mesh(new THREE.PlaneGeometry(5200, 1600).rotateX(-Math.PI / 2), nuoc); mn.position.set(0, 0, 200); scene.add(mn);
  // tre, lau, nhà
  const R = new Rng(77), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), P = new THREE.Vector3(), Sx = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0);
  const cho = (geo, mat, ds) => { const m = new THREE.InstancedMesh(geo, mat, ds.length), col = new THREE.Color(); ds.forEach((o, i) => { Q.setFromAxisAngle(Y, o[4]); M.compose(P.set(o[0], cao(o[0], o[1]) + (o[5] || 0), o[1]), Q, Sx.set(o[2], o[3], o[2])); m.setMatrixAt(i, M); m.setColorAt(i, col.setHSL(o[6] ?? .24, .34, (o[7] ?? .28) + R.n() * .10)); }); scene.add(m); m.frustumCulled = false; return m; };
  const tre = [], lau = [], nha = [];
  for (let c = 0; c < 190; c++) { let x = R.r(-800, 800), z = R.r(-1150, 1100); if (Math.abs(x) < 380 && z > -640 && z < 560) { x = Math.sign(x || 1) * R.r(370, 800); } for (let k = 0; k < 13; k++) { const a = x + R.r(-22, 22), b = z + R.r(-16, 16); if (cao(a, b) > .6) tre.push([a, b, R.r(3, 6), R.r(6, 13), R.r(0, 6), 0, R.r(.2, .29)]); } }
  for (const [lx, lz] of LANG) { for (let k = 0; k < 16; k++) nha.push([lx + R.r(-70, 70), lz + R.r(-48, 48), R.r(.8, 1.2), R.r(.8, 1.1), R.r(-.4, .4)]); for (let k = 0; k < 130; k++) { const a = R.r(0, 6.28), r = R.r(76, 100); tre.push([lx + Math.cos(a) * r, lz + Math.sin(a) * r * .75, R.r(3, 6), R.r(7, 12), a, 0, .25]); } }
  for (let k = 0; k < 9000; k++) { const x = R.r(-800, 800), l = R.n() < .3 && x > -190, z = (l ? lachZ(x) : songZ(x)) + (R.n() < .5 ? -1 : 1) * (l ? R.r(27, 36) : R.r(39, 54)); if (l && z < lachZ(x) && x > -170 && x < 240) continue; if (!l && ((x > -330 && x < 150))) if (R.n() < .85) continue; if (fbm(x * .03, z * .03, 2) > .36) lau.push([x, z, R.r(.45, .9), R.r(1.5, 2.8), R.r(0, 6), 0, .17, .16]); }
  const co = []; for (let k = 0; k < 15000; k++) { const x = R.r(-380, 380), z = R.r(-300, 445); if (Math.abs(x - duongX(z)) < 8 || cao(x, z) < .8) continue; co.push([x, z, R.r(.22, .5), R.r(.4, 1.0), R.r(0, 6), 0, R.n() < .35 ? .2 : .12, .13]); }
  const bui = new THREE.IcosahedronGeometry(1, 1); { const p = bui.attributes.position; for (let i = 0; i < p.count; i++) { const k = .75 + hash2(Math.round(p.getX(i) * 50), Math.round(p.getY(i) * 50 + p.getZ(i) * 90)) * .5; p.setXYZ(i, p.getX(i) * k, p.getY(i) * k * .62 + .5, p.getZ(i) * k); } bui.computeVertexNormals(); }
  const lam = new THREE.MeshLambertMaterial({ flatShading: true }); cho(bui, lam, tre); cho(new THREE.ConeGeometry(.7, 1.2, 4).translate(0, .5, 0), lam, co); cho(new THREE.ConeGeometry(.8, 1.4, 5).translate(0, .6, 0), lam, lau);
  const mai = new THREE.ConeGeometry(5.6, 4.2, 4).rotateY(Math.PI / 4).scale(1.35, 1, 1).translate(0, 4.4, 0), vach = new THREE.BoxGeometry(8.6, 3, 5.6).translate(0, 1.4, 0);
  const a = cho(mai, new THREE.MeshLambertMaterial({ flatShading: true, color: 0xffffff }), nha), b = cho(vach, new THREE.MeshLambertMaterial(), nha); const col = new THREE.Color(); nha.forEach((_, i) => { a.setColorAt(i, col.setHex(0x8f7a4c)); b.setColorAt(i, col.setHex(0x7a5f40)); });
  return { nuoc };
}
