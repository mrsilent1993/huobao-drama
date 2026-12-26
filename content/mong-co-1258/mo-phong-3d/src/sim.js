import { NHOM, L, LOAI, SUC, LOAT_TEN, VOI_QUAY, THUYEN, SEED, PHA, DAI } from './battle.config.js';
import { Rng, clamp, moc, cao, songZ, lachZ, lerp } from './util.js';
export const S = { DI: 0, DANH: 1, VO: 2, HOANG: 3, CHET: 4, LEN: 5 }; // đi, đánh, vỡ, voi hoảng, ngã, đã lên thuyền
export const DT = 1 / 30, O = 6, GW = 260, GH = 260, MAXTEN = 1500, MAXBUI = 2600;
const F = ['x', 'z', 'y', 'vx', 'vz', 'h', 'cyc', 'spd', 'tm', 'dl', 'dx', 'dz', 'mor', 'atk'];
export class Sim {
  constructor() {
    const n = this.n = NHOM.reduce((a, g) => a + g.n, 0); for (const f of F) this[f] = new Float32Array(n);
    this.st = new Uint8Array(n); this.g = new Uint8Array(n); this.loai = new Uint8Array(n); this.phe = new Uint8Array(n); this.k = new Uint16Array(n);
    this.head = new Int32Array(GW * GH); this.nx = new Int32Array(n);
    this.ten = new Float32Array(MAXTEN * 8); this.bui = new Float32Array(MAXBUI * 8); this.th = new Float32Array(THUYEN.n * 5); this.md = new Float32Array(8);
    this.dau = {}; let i = 0; NHOM.forEach((g, gi) => { this.dau[g.ten] = i; g.i0 = i; for (let k = 0; k < g.n; k++, i++) { this.g[i] = gi; this.k[i] = k; this.loai[i] = g.loai; this.phe[i] = g.phe; } });
    this.tong = [0, 0]; for (let j = 0; j < n; j++) this.tong[this.phe[j]]++;
    this.anh = new Map(); this.reset();
  }
  reset() {
    const R = this.rng = new Rng(SEED); this.t = 0; this.buoc = 0; this.it = this.ib = 0; this.ten.fill(0); this.bui.fill(0); this.md.fill(0); this.st.fill(0); this.tm.fill(0); this.atk.fill(0); this.spd.fill(0); this.vx.fill(0); this.vz.fill(0);
    this.song = this.tong.slice();
    for (let i = 0; i < this.n; i++) { this.dl[i] = R.r(0, 1.4); this.dx[i] = R.r(-1, 1); this.dz[i] = R.r(-1, 1); this.mor[i] = R.r(.75, 1); this.cyc[i] = R.r(0, 6.28); const s = this.slot(i, 0); this.x[i] = s[0]; this.z[i] = s[1]; this.h[i] = this.phe[i] ? 0 : Math.PI; this.y[i] = cao(s[0], s[1]); }
    for (let b = 0; b < THUYEN.n; b++) { const o = b * 5; this.th[o] = lerp(THUYEN.x0, THUYEN.x1, (b + .5) / THUYEN.n) + R.r(-2, 2); this.th[o + 1] = lachZ(this.th[o]) - 27 + R.r(-2, 6); this.th[o + 2] = R.r(-.25, .25); this.th[o + 3] = 0; this.th[o + 4] = R.r(0, 6); }
    // thuyền vua: chiếc gần x = 42 nhất
    let m = 0; for (let b = 0; b < THUYEN.n; b++) if (Math.abs(this.th[b * 5] - 42) < Math.abs(this.th[m * 5] - 42)) m = b; this.tv = m; this.th[m * 5 + 1] = lachZ(42) - 27;
  }
  slot(i, t) { // vị trí trong đội hình của nhóm ở thời điểm t
    const g = NHOM[this.g[i]], k = this.k[i], M = g.moc; let a = M[0]; for (const m of M) if (t >= m[0]) a = m; const tien = g.phe && a === M[0] ? t * 5.5 : 0;
    const c = a[3], cot = k % c, hang = Math.floor(k / c), sau = g.phe ? -1 : 1, dongs = Math.ceil(g.n / c), sole = (hang & 1) * .5;
    let x = a[1] + (cot + sole - (c - 1) / 2) * a[4], z = a[2] + tien + sau * hang * a[5];
    if (g.loai === L.KYNANG && c > 20) z -= Math.abs(cot - c / 2) * 1.5;            // hình nêm
    if (g.ten === 'atruat' && a[0] === 40.6) z -= ((cot - 44) / 44) ** 2 * 22;       // vòng cung bắn
    if (g.phe && t < 5) { x += 18 * Math.sin(z * .004 + .4) * .6; }
    return [x + this.dx[i] * a[4] * .42, z + this.dz[i] * a[5] * .42];
  }
  luu() { const o = { t: this.t, buoc: this.buoc, it: this.it, ib: this.ib, s: this.rng.s, song: this.song.slice() }; for (const f of [...F, 'st', 'ten', 'bui', 'th', 'md']) o[f] = this[f].slice(); return o; }
  nap(o) { this.t = o.t; this.buoc = o.buoc; this.it = o.it; this.ib = o.ib; this.rng.s = o.s; this.song = o.song.slice(); for (const f of [...F, 'st', 'ten', 'bui', 'th', 'md']) this[f].set(o[f]); }
  toi(t) { // tua chính xác tới giây t
    const b = Math.round(clamp(t, 0, DAI) / DT); if (b < this.buoc) { let best = null; for (const [k, o] of this.anh) if (k <= b && (!best || k > best.buoc)) best = o; best ? this.nap(best) : this.reset(); }
    while (this.buoc < b) this.step();
  }
  khoi(x, y, z, vx, vy, vz, life, kind) { const o = (this.ib = (this.ib + 1) % MAXBUI) * 8, a = this.bui; a[o] = x; a[o + 1] = y; a[o + 2] = z; a[o + 3] = vx; a[o + 4] = vy; a[o + 5] = vz; a[o + 6] = life; a[o + 7] = kind; } // kind: life ban đầu + 10*loại
  banTen(x, z, tx, tz, T, dich) { const o = (this.it = (this.it + 1) % MAXTEN) * 8, a = this.ten, y = Math.max(0, cao(x, z)) + 2.6, ty = Math.max(0, cao(tx, tz)) + .6; a[o] = x; a[o + 1] = y; a[o + 2] = z; a[o + 3] = (tx - x) / T; a[o + 4] = (ty - y) / T + 4.9 * T; a[o + 5] = (tz - z) / T; a[o + 6] = T; a[o + 7] = dich; }
  step() {
    for (const p of PHA) { const b = Math.round(p.t / DT); if (b === this.buoc && !this.anh.has(b)) this.anh.set(b, this.luu()); }
    const { n, x, z, y, vx, vz, h, st, tm, loai, phe, g, k, dl, mor, cyc, spd, atk, head, nx, rng: R } = this, t = this.t;
    head.fill(-1);
    for (let i = 0; i < n; i++) { if (st[i] >= S.CHET) continue; const c = this.o(x[i], z[i]); nx[i] = head[c]; head[c] = i; }
    const con = [this.song[0] / this.tong[0], this.song[1] / this.tong[1]], du = [con[0] - moc(SUC[0], t), con[1] - moc(SUC[1], t)];
    for (let i = 0; i < n; i++) {
      const s = st[i], ty = loai[i], G = NHOM[g[i]], Q = LOAI[ty]; if (s === S.LEN) continue; if (s === S.CHET) { tm[i] += DT; vx[i] *= .9; vz[i] *= .9; x[i] += vx[i] * DT; z[i] += vz[i] * DT; continue; }
      const te = Math.max(0, t - dl[i] * (ty === L.HERO || ty === L.VUA ? 0 : 1)); let tx, tz, vmax = Q.v, ds = 0;
      // ---- chọn mục tiêu theo trạng thái
      if (s === S.HOANG) { tx = x[i] + this.dx[i] * 60; tz = 700; vmax = 15; if (z[i] > 330 + this.dz[i] * 60) { vmax = 3; } if (z[i] > 415) { tz = z[i]; tx = x[i] < 0 ? -500 : 500; } }
      else if (s === S.VO) { const ben = mor[i] > .5; tx = ben ? clamp(x[i] * .75, -140, 200) : (x[i] < 0 ? -620 : 620) * (.7 + mor[i]); tz = ben ? 452 : 380 + mor[i] * 150; vmax = 7.6 + mor[i] * 1.8; }
      else { const q = this.slot(i, te); tx = q[0]; tz = q[1]; }
      let ex = tx - x[i], ez = tz - z[i], d = Math.hypot(ex, ez) || 1e-3;
      if (s <= S.DANH && d < 6) vmax *= d / 6; if (t < 10 && phe[i] && ty !== L.TUONG) vmax = Math.max(vmax, 5) * (1 + Math.min(d, 120) / 60);
      let ax = ex / d * vmax, az = ez / d * vmax;
      // ---- hàng xóm: tránh nhau, sợ voi, đánh nhau
      const cx = Math.floor(x[i] / O) + GW / 2, cz = Math.floor(z[i] / O) + GH / 2 - 0, voi = ty === L.VOI, R0 = voi ? 3 : 2; let px = 0, pz = 0, dich = -1, dd = 1e9, voigan = 0;
      const rr = (voi || ty === L.VUA) ? 1 : (phe[i] && ty >= L.KYNHE && ty <= L.KYNANG && t > 31 && t < 41) || (t > 44.5 && t < 58 && !phe[i]) ? R0 + 1 : 1;
      for (let b = cz - rr; b <= cz + rr; b++) { if (b < 0 || b >= GH) continue; for (let a = cx - rr; a <= cx + rr; a++) { if (a < 0 || a >= GW) continue;
        for (let j = head[b * GW + a]; j >= 0; j = nx[j]) { if (j === i) continue; const ux = x[i] - x[j], uz = z[i] - z[j], q2 = ux * ux + uz * uz, lj = loai[j], m = Q.r + LOAI[lj].r;
          if (q2 < m * m) { const q = Math.sqrt(q2) || .01, f = (m - q) / m * (lj === L.VOI && !voi ? 26 : 9) * ((voi && lj !== L.VOI) || ty === L.VUA ? (ty === L.VUA ? .02 : .08) : ty === L.HERO && lj !== L.VOI ? .25 : 1); px += ux / q * f; pz += uz / q * f; }
          if (lj === L.VOI && q2 < 400) { const q = Math.sqrt(q2) || 1; if (phe[i]) { px += ux / q * (20 - q) * .8; pz += uz / q * (20 - q) * .8; voigan = 1; } else if (st[j] === S.HOANG && q2 < 230 && !voi) { mor[i] -= DT * .35; if (q2 < 22 && ty !== L.VUA && ty !== L.HERO && !G.ve && du[0] > 0 && R.n() < DT * 1.4) { this.nga(i); break; } px += ux / q * 6; if (s === S.DI && G.vo && R.n() < DT * 1.6) { st[i] = S.VO; mor[i] = R.n(); } } }
          if (phe[j] !== phe[i] && q2 < dd) { dd = q2; dich = j; } } } }
      // ---- giao chiến
      atk[i] *= .9;
      if (dich >= 0 && Q.d && Math.sqrt(dd) < Q.d + LOAI[loai[dich]].r) {
        atk[i] = 1; const lj = loai[dich]; if (s === S.DI && !voi) { const c = phe[i] && t > 46 ? .75 : .3; ax *= c; az *= c; }
        const mien = lj === L.VUA || lj === L.HERO || lj === L.TUONG || NHOM[g[dich]].ve || (lj === L.VOI && t < 44); const pd = phe[dich];
        const p = (voi ? 1.6 : st[dich] === S.VO ? 1.3 : .28) * (lj === L.VOI ? .12 : 1);
        if (!mien && du[pd] > 0 && R.n() < p * DT) this.nga(dich);
      }
      // ---- vỡ trận lan ra
      if (s === S.DI && G.vo && t > G.vo + dl[i] * 1.6 + (k[i] / G.n) * 3.2) { st[i] = S.VO; mor[i] = R.n(); }
      if (voi && s === S.DI && t > VOI_QUAY + (((k[i] * 7) % G.n) / G.n) * 2.3 + Math.abs(k[i] - G.n / 2) * .02) { st[i] = S.HOANG; }
      if (s === S.VO && z[i] > lachZ(x[i]) - 38 && mor[i] > .5 && t > THUYEN.di - 2) { st[i] = S.LEN; continue; }
      ax += px; az += pz;
      const nuoc = cao(x[i], z[i]) < -.1, mx = vmax * (nuoc ? (ty >= L.KYNHE && ty !== L.BOM ? .62 : .5) : 1) * 1.25 + 1; const l = Math.hypot(ax, az); if (l > mx) { ax *= mx / l; az *= mx / l; }
      const q = s === S.HOANG ? .12 : voi || ty === L.VUA ? .06 : ty >= L.KYNHE && ty !== L.BOM ? .1 : .16; vx[i] += (ax - vx[i]) * q; vz[i] += (az - vz[i]) * q;
      let X = x[i] + vx[i] * DT, Z = z[i] + vz[i] * DT; const bo = lachZ(X) - 34; if (X > -200 && Z > bo && Z < bo + 60) { Z = Math.min(Z, bo + (s === S.VO ? 3 : 0)); vz[i] *= .3; } X = clamp(X, -760, 760); Z = clamp(Z, -770, 770); x[i] = X; z[i] = Z;
      const sp = Math.hypot(vx[i], vz[i]); spd[i] += (sp - spd[i]) * .2; cyc[i] += sp * DT * (voi || ty === L.VUA ? .75 : ty >= L.KYNHE && ty !== L.BOM ? .95 : 2.1);
      let hd = sp > .7 ? Math.atan2(vx[i], vz[i]) : (phe[i] ? 0 : Math.PI); if (voigan && s === S.DI && ty !== L.TUONG) hd = Math.atan2(vx[i], vz[i] + 4); let dh = hd - h[i]; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); h[i] += dh * (voi ? .07 : .16);
      const yy = Math.max(cao(X, Z), ty >= L.KYNHE && ty !== L.BOM ? -.75 : voi ? -.8 : -.55); y[i] += (yy - y[i]) * .5;
      // ---- bụi, nước
      if (sp > 3 && R.n() < DT * (voi ? 7 : ty >= L.KYNHE && ty !== L.BOM ? 1.5 : .32) * (t < 14 ? .25 : 1)) nuoc ? this.khoi(X, .2, Z, vx[i] * .3 + R.r(-1, 1), R.r(2, 4.5), vz[i] * .3 + R.r(-1, 1), .9, 1) : this.khoi(X, y[i] + .6, Z, vx[i] * .15 + R.r(-.6, .6), R.r(.5, 1.5), vz[i] * .15 + R.r(-.6, .6), R.r(2.2, 4.2), 0);
    }
    this.cung(t); this.tau(t);
    const A = this.ten; for (let o = 0; o < A.length; o += 8) if (A[o + 6] > 0) { A[o] += A[o + 3] * DT; A[o + 1] += A[o + 4] * DT; A[o + 2] += A[o + 5] * DT; A[o + 4] -= 9.8 * DT; A[o + 6] -= DT; if (A[o + 6] <= 0) { if (cao(A[o], A[o + 2]) < -.1) this.khoi(A[o], .1, A[o + 2], 0, 2.2, 0, .5, 1); if (R.n() < .5) for (let j = head[this.o(A[o], A[o + 2])]; j >= 0; j = nx[j]) { const lj = loai[j], p = phe[j]; if (st[j] < S.CHET && p === A[o + 7] && lj !== L.VOI && lj !== L.VUA && lj !== L.HERO && lj !== L.TUONG && !NHOM[g[j]].ve && du[p] > 0 && Math.hypot(x[j] - A[o], z[j] - A[o + 2]) < 3) { this.nga(j); break; } } } }
    const B = this.bui; for (let o = 0; o < B.length; o += 8) if (B[o + 6] > 0) { B[o] += (B[o + 3] + 1.1) * DT; B[o + 1] += B[o + 4] * DT; B[o + 2] += B[o + 5] * DT; B[o + 4] *= B[o + 7] ? 1 : .985; if (B[o + 7]) B[o + 4] -= 9 * DT; B[o + 6] -= DT; }
    this.buoc++; this.t = this.buoc * DT;
  }
  o(x, z) { return clamp(Math.floor(z / O) + GH / 2, 0, GH - 1) * GW + clamp(Math.floor(x / O) + GW / 2, 0, GW - 1); }
  nga(i) { this.st[i] = S.CHET; this.tm[i] = 0; this.song[this.phe[i]]--; if (this.rng.n() < .6) this.khoi(this.x[i], this.y[i] + .5, this.z[i], 0, 1, 0, 2.5, 0); }
  cung(t) {
    const R = this.rng, a0 = this.dau.atruat, an = 440, v0 = this.dau.voi, nv = NHOM[this.g[v0]].n;
    LOAT_TEN.forEach((T, w) => { const b = Math.round(T / DT); if (this.buoc >= b && this.buoc < b + 9) for (let k = (this.buoc - b); k < an; k += 9) { const i = a0 + k; if (this.st[i]) continue; const v = v0 + (((this.x[i] + 230) / 460 * nv + R.r(-1.5, 1.5)) | 0); const j = clamp(v, v0, v0 + nv - 1); this.atk[i] = 1; this.banTen(this.x[i], this.z[i], this.x[j] + R.r(-5, 5), this.z[j] + R.r(-3, 5), R.r(1.35, 1.7), 0); } });
    const le = (ten, n, tl, tx, tz, rx, rz, T) => { const c = tl * DT; let m = Math.floor(c) + (R.n() < c % 1 ? 1 : 0); while (m--) { const i = this.dau[ten] + (R.n() * n | 0); if (this.st[i] < S.CHET) { this.atk[i] = 1; const X = tx ?? this.x[i], Z = tz; this.banTen(this.x[i], this.z[i], X + R.r(-rx, rx), Z + R.r(-rz, rz), T, ten === 'cung' ? 1 : 0); } } };
    if (t > 24 && t < 42) le('cung', 240, 55, null, lerp(20, 45, (t - 24) / 18), 25, 18, 2.1);
    if (t > 25 && t < 42) le('tien2', 260, 45, null, lerp(212, 160, clamp((t - 33) / 9, 0, 1)), 40, 14, 2.1);
    if (t > 32 && t < 42) le('atruat', 440, 55, null, lerp(212, 160, clamp((t - 33) / 9, 0, 1)), 40, 14, 2.2);
    if (t > 50 && t < 66) le('atruat', 440, 40, null, this.z[a0] + 70, 40, 25, 1.4);
    if (t > 66.5) { const o = this.tv * 5; le('atruat', 440, 60, this.th[o], this.th[o + 1], 26, 14, 1.8); le('tien2', 260, 45, this.th[o] + 20, this.th[o + 1], 50, 14, 1.8); }
  }
  tau(t) {
    const T = this.th; for (let b = 0; b < THUYEN.n; b++) { const o = b * 5, vua = b === this.tv, d = vua ? THUYEN.vuaDi : THUYEN.di + ((b * 37) % 60) / 60 * 9.5; if (t > d) { const u = clamp((t - d) / 2.4, 0, 1), v = u * (vua ? 9.5 : 7 + (b % 5) * .7); T[o + 3] = v; const zc = lachZ(T[o]) + ((b * 13) % 7 - 3) * 4.2 * (vua ? 0 : 1); T[o + 1] += clamp(zc - T[o + 1], -3, 3) * DT * u * 1.6; T[o] += v * DT; T[o + 2] += (1.5708 - T[o + 2]) * DT * u * 1.4; if (this.rng.n() < DT * 4) this.khoi(T[o] - 5, .1, T[o + 1], 0, 1, 0, .6, 1); } }
    const v = this.dau.vua, he = this.dau.hero; if (t > THUYEN.vuaDi - .5) { this.st[v] = S.LEN; this.st[he] = S.LEN; const v0 = this.dau.ve; for (let k = 0; k < 60; k++) if (this.st[v0 + k] < S.CHET) this.st[v0 + k] = S.LEN; }
  }
  vitri(ai) { // cho máy quay và khung chữ
    if (ai === 'thuyenvua') return [this.th[this.tv * 5], 3, this.th[this.tv * 5 + 1]]; if (ai === 'ben') return [90, 4, lachZ(90) - 24];
    if (ai === 'voi') { let a = 0, b = 0; const i = this.dau.voi; for (let k = 17; k < 22; k++) { a += this.x[i + k]; b += this.z[i + k]; } return [a / 5, 9, b / 5]; }
    const i = this.dau[ai]; if (this.st[i] === S.LEN) return this.vitri('thuyenvua'); return [this.x[i], this.y[i] + (ai === 'vua' ? 8 : 4), this.z[i]];
  }
  suc(p) { return this.song[p] / this.tong[p]; }
}
