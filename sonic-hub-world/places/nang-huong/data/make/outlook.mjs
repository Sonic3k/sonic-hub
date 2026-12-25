// node outlook.mjs <out dir> <hours> [size]: the city as it lies round the flat, from three spots just outside its windows: five pictures of a cube each, light and not film
// (written as engine/glow.js reads a page of light: the root of how bright, over 2^16 steps), and once how far everything in them is.
// YEAR=… the year it is seen in (the railway over the street, the towers' paint). Run from the module's folder after a build (PLAYWRIGHT=… as for the tools). outlook.py lays them on one page and makes the shape it hangs on.
import fs from 'fs';
import path from 'path';
const { launch, open } = await import(path.resolve('tools/lib.mjs'));
const [out, hours = 'chieu', S = '2304'] = process.argv.slice(2), N = +S; fs.mkdirSync(out, { recursive: true });
const SPOTS = JSON.parse(fs.readFileSync(path.join(path.dirname(new URL(import.meta.url).pathname), 'outlook.json'))), TOP = { sang: 160, chieu: 200, toi: 24 };
const browser = await launch(), { page, logs } = await open(browser, { width: 320, height: 240, place: 'ha-noi' });
await page.evaluate(y => { const W = window.__world; W.go(); W.pause(true); W.setView('road'); W.setYear(y); }, +(process.env.YEAR || 2015));
await page.evaluate(() => {
  const { THREE, renderer } = window.__world.stage(), tri = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), s2 = new THREE.Scene(), c2 = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); tri.frustumCulled = false; s2.add(tri);
  const V = 'varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }', b64 = u => { let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode(...u.subarray(i, i + 32768)); return btoa(s); };
  window.__take = (cam, N, top, deep) => {
    const { scene } = window.__world.stage(), rt = new THREE.WebGLRenderTarget(N, N, { type: THREE.HalfFloatType, format: THREE.RGBAFormat, samples: 4 }), was = renderer.toneMappingExposure; renderer.toneMappingExposure = 1; renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene, cam);
    tri.material = new THREE.ShaderMaterial({ uniforms: { t: { value: rt.texture }, k: { value: 65535 / top } }, vertexShader: V, fragmentShader: 'varying vec2 v; uniform sampler2D t; uniform float k; void main(){ vec3 c = max(texture2D(t, v).rgb, 0.0); vec2 h = fract(gl_FragCoord.xy * vec2(0.06711056, 0.00583715)); gl_FragColor = vec4(log2(1.0 + c * k) / 16.0 + (fract(52.9829189 * fract(h.x + h.y)) - 0.5) / 255.0, 1.0); }', depthTest: false, toneMapped: false });
    const o = new THREE.WebGLRenderTarget(N, N, { type: THREE.UnsignedByteType }); renderer.setRenderTarget(o); renderer.render(s2, c2); const a = new Uint8Array(N * N * 4); renderer.readRenderTargetPixels(o, 0, 0, N, N, a); const b = new Uint8Array(N * N * 3); for (let i = 0, j = 0; i < a.length; i += 4) { b[j++] = a[i]; b[j++] = a[i + 1]; b[j++] = a[i + 2]; } rt.dispose(); o.dispose(); tri.material.dispose(); const r = [b64(b)];
    if (deep) {
      const w = 768, d = new THREE.WebGLRenderTarget(w, w, { depthTexture: new THREE.DepthTexture(w, w, THREE.FloatType), depthBuffer: true }), f = new THREE.WebGLRenderTarget(w, w, { type: THREE.FloatType, format: THREE.RGBAFormat }); renderer.setRenderTarget(d); renderer.clear(); renderer.render(scene, cam);
      tri.material = new THREE.ShaderMaterial({ uniforms: { t: { value: d.depthTexture }, n: { value: cam.near }, f: { value: cam.far } }, vertexShader: V, fragmentShader: 'varying vec2 v; uniform sampler2D t; uniform float n, f; void main(){ float d = texture2D(t, v).r; gl_FragColor = vec4(d >= 1.0 ? 1e5 : n * f / (f - d * (f - n)), 0.0, 0.0, 1.0); }', depthTest: false, toneMapped: false });
      renderer.setRenderTarget(f); renderer.render(s2, c2); const q = new Float32Array(w * w * 4); renderer.readRenderTargetPixels(f, 0, 0, w, w, q); const z = new Float32Array(w * w); for (let i = 0; i < z.length; i++) z[i] = q[4 * i]; d.dispose(); f.dispose(); tri.material.dispose(); r.push(b64(new Uint8Array(z.buffer)));
    }
    renderer.setRenderTarget(null); renderer.toneMappingExposure = was; return r;
  };
});
for (const hour of hours.split(',')) {
  await page.evaluate(h => window.__world.setHour(h), hour);
  for (const [name, q] of Object.entries(SPOTS)) {
    const n = await page.evaluate(async ({ q }) => {
      const W = window.__world, [x, y, z] = q.eye, d = q.faces[0][0]; W.from([x, y, z], [x + d[0], y + d[1], z + d[2]], 90); let k = 0, still = 0;
      for (; k < 4000; k++) { W.step(0.016); await new Promise(r => setTimeout(r, 15)); const C = W.site('pho').city; let here = false; W.stage().scene.traverse(o => { if (o.name === 'building nang-huong') here = true; }); if (here && W.settled(2) && C && C.settled(x, z, 380) && !C.stats.busy) { if (++still > 120) break; } else still = 0; }
      return [k, W.site('pho').city.stats.squares];
    }, { q });
    for (const [i, [d, up]] of q.faces.entries()) {
      const r = await page.evaluate(({ q, d, up, N, top, deep }) => {
        const { THREE } = window.__world.stage(), cam = window.__cam || (window.__cam = new THREE.PerspectiveCamera(90, 1, 0.3, 9000)); window.__world.stage().scene.traverse(o => { if (/^glow nh-/.test(o.name)) o.visible = !q.hide.includes(o.name.slice(5)); }); cam.up.set(...up); cam.position.set(...q.eye); cam.lookAt(q.eye[0] + d[0], q.eye[1] + d[1], q.eye[2] + d[2]); cam.updateMatrixWorld(); return window.__take(cam, N, top, deep);
      }, { q, d, up, N, top: TOP[hour], deep: hour === hours.split(',')[0] && !process.env.FLAT });
      fs.writeFileSync(`${out}/${name}-${i}-${hour}.rgb`, Buffer.from(r[0], 'base64')); if (r[1]) fs.writeFileSync(`${out}/${name}-${i}.depth`, Buffer.from(r[1], 'base64'));
    }
    console.log(hour, name, 'after', n.join(' steps, squares '));
  }
}
if (logs.length) console.log('LOGS', logs.slice(0, 5).join('\n').slice(0, 600)); await browser.close();
