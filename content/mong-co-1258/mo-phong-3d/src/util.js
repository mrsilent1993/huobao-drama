export const clamp = (x, a, b) => x < a ? a : x > b ? b : x, lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export function moc(ds, t) { if (t <= ds[0][0]) return ds[0][1]; for (let i = 1; i < ds.length; i++) if (t <= ds[i][0]) return lerp(ds[i - 1][1], ds[i][1], (t - ds[i - 1][0]) / (ds[i][0] - ds[i - 1][0])); return ds[ds.length - 1][1]; }
export class Rng { constructor(s) { this.s = s >>> 0; } n() { let t = (this.s = (this.s + 0x6D2B79F5) >>> 0); t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; } r(a, b) { return a + (b - a) * this.n(); } }
const H = (x, y) => { let h = Math.imul(x, 374761393) + Math.imul(y, 668265263) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
export const hash2 = H;
export function noise(x, y) { const i = Math.floor(x), j = Math.floor(y), f = x - i, g = y - j, u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g); return lerp(lerp(H(i, j), H(i + 1, j), u), lerp(H(i, j + 1), H(i + 1, j + 1), u), v); }
export const fbm = (x, y, o = 4) => { let a = .5, s = 0; for (let i = 0; i < o; i++) { s += a * noise(x, y); x *= 2.03; y *= 2.03; a *= .5; } return s; };
// ---- địa hình: hàm độ cao dùng chung cho mô phỏng và hình
export const songZ = x => 14 * Math.sin(x * .006) + 6 * Math.sin(x * .017);      // tim sông chính
export const lachZ = x => 480 + 12 * Math.sin(x * .009 + 1);                      // lạch bến thuyền
export const duongX = z => 4 + 18 * Math.sin(z * .004 + .4) * smooth(-150, -420, z);
export function cao(x, z) {
  let h = 2.6 + (fbm(x * .006 + 9, z * .006 + 4, 3) - .45) * 3.2;
  if (z < -760) h += smooth(-760, -1300, z) * 170 * fbm(x * .0028 + 3, z * .0028, 4);
  if (z > 900) h += smooth(900, 1300, z) * 40 * fbm(x * .003 + 7, z * .003, 4);
  if (Math.abs(x) > 620) h += smooth(620, 1200, Math.abs(x)) * 46 * fbm(x * .003 + 5, z * .003 + 2, 4);
  const d = Math.abs(z - songZ(x)), ngap = Math.max(Math.exp(-(((x - 20) / 95) ** 2)), Math.exp(-(((x + 245) / 80) ** 2)));
  h = lerp(lerp(-5, -.55, ngap), h, smooth(34, 50, d));
  const e = Math.abs(z - lachZ(x)); if (x > -210) h = lerp(h, lerp(-3, h, smooth(26, 36, e)), smooth(-210, -170, x));
  return h;
}
