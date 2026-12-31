/* Air with smoke or sea haze in it. What is far off takes, the farther the more, the colour of the sky low behind it, so that land, sea and sky meet without an edge. The colour is the measured sky's own (engine/measuredsky.js: its table, its glow round
   the sun), looked up where each point stands: warm under the sun, pale away from it. For the materials of engine/glow.js and the sea of engine/chop.js, whose places show the sky as it was told, without a curve. */
/** S: the measured sky's uniforms, shared; far: how many metres off a thing has a third of its own colour left (nearer by it thins faster than smoke does: a camera in the open holds what is near clear) → { U, hang(material, where): where: the name of the varying that holds a point's place; own: this one takes less of it, 0 … 1 (a sea that still shows its edge) } ; most: how much of the sky's colour a thing takes at the most */
export function veil(S, far, most = 0.86) {
  const U = { uVeil: { value: 1 / far }, uVeilMost: { value: most }, uVeilT: S.uT, uVeilSun: S.uSun, uVeilG: S.uG, uVeilR: S.uGr };
  const HEAD = `uniform float uVeil, uVeilMost; uniform sampler2D uVeilT; uniform vec3 uVeilSun; uniform vec4 uVeilG[3]; uniform float uVeilR[3];
vec3 veilAt(vec3 d){ float h = clamp(degrees(asin(clamp(d.y, -1.0, 1.0))), 0.7, 89.0), a = degrees(acos(clamp(dot(normalize(d.xz + 1e-6), normalize(uVeilSun.xz)), -1.0, 1.0))), v = sqrt((h + 4.0) / 94.0); vec3 c = texture2D(uVeilT, vec2((a / 180.0 * 47.0 + 0.5) / 48.0, (v * 95.0 + 0.5) / 96.0)).rgb; float r = degrees(acos(clamp(dot(d, uVeilSun), -1.0, 1.0))); for (int i = 0; i < 2; i++) c = mix(c, uVeilG[i].rgb, uVeilG[i].a * exp(-r * r / (uVeilR[i] * uVeilR[i]))); return c; }
`;
  const hang = (m, where = 'vWp', own = null) => {
    const f = m.onBeforeCompile, k = m.customProgramCacheKey;
    m.onBeforeCompile = (sh, r) => { f.call(m, sh, r); Object.assign(sh.uniforms, U); sh.fragmentShader = sh.fragmentShader.replace('void main()', HEAD + 'void main()').replace('#include <colorspace_fragment>', `{ vec3 q = ${where} - cameraPosition; float l = length(q); gl_FragColor.rgb = mix(gl_FragColor.rgb, veilAt(q / max(l, 1e-3)), min(1.0 - exp(-pow(l * uVeil, 1.5)), uVeilMost${own == null ? '' : ' * ' + own.toFixed(3)})); }\n#include <colorspace_fragment>`); };
    m.customProgramCacheKey = () => 'veil' + (own ?? '') + '|' + k.call(m); m.needsUpdate = true;
  };
  return { U, hang };
}
