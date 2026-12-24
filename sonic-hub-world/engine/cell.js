// A room whose walls stop light, and which has an air of its own. three's lamps without a shadow map shine through walls and floors:
// the dining table's lamp below his room lit his walls from under the floor. A cell is one room of a scene, a plain box:
//  · a lamp keeps to its own side of it: what a lamp outside throws on a face inside (or the other way round) counts only as far as the
//    straight way between them goes through the door, with the soft edge a lamp of `r` metres makes;
//  · the light of the hour that comes from everywhere (the sky's half dome, the painted surroundings) is scaled for the faces inside it
//    alone (`sky`, `env`), so a night of his room says nothing about the kitchen;
//  · by lamp light (`lamps`): the walls give back what the lamps throw on them — an even light on every face, more from above when the
//    lamp looks at the ceiling, less where the first lamp does not reach (under a table);
//  · what a shiny face shows is this very box: its walls, ceiling and floor as bright as they are lit, brightest next to a lamp, and by day
//    its window where it is, soft as the face is rough (`wall`: how bright the walls stand by day, `pane`: the window's own light);
//  · a closet behind the wall z0 (`back`) gets less of all that, a fifth under its ceiling and three quarters at its floor (IMG_7353, 7354);
//  · `back` of a state: a lamp without a shadow map that stands for what the walls next to the first lamp throw back: it is dimmed where that one's
//    shadow falls; `cups`: a lamp in a glass cup shines out of its mouth, and through the glass behind it only a share.
//  · the lamps' shadows have the soft edge of a bulb in its glass: `shadow.radius` of a point light is here the half width of that glass seen from a metre away.
// No light more and no picture more: a few sums in the program of every lit material of the scene.
import * as THREE from 'three';
import { commons } from './tex.js';

/* A place may be built again in the same page, and the materials of engine/tex.js serve every place of it: a cell of the same measures is one and the same (its numbers too), a material is changed once,
   and a common one is never changed: this cell's scene gets a copy of its own. */
const MADE = new Map(), CHANGED = new WeakSet();

/** a telephone: its points are fine, so fewer looks at a shadow's edge do */
const coarse = () => typeof matchMedia !== 'undefined' && matchMedia('(pointer: coarse)').matches;
const v3 = a => `vec3( ${a.map(n => n.toFixed(4)).join(', ')} )`, n4 = n => n.toFixed(4), num = c => new THREE.Color(c), FAR = [0, -99, 0];

/** lo, hi: the room's inner corners (metres of the scene) · wall: how thick its walls and floors are (the light is stopped in their middle) · back: metres the box goes on behind z0 (a closet)
 * closet: how much of the even light is left there, [under its ceiling, at its floor] · niche: { x0, x1 }: the part behind z0 is no closet but a niche, open to the room from floor to ceiling between those: a lamp without shadows shines through that opening only
 * door: { x, z0, z1, y1 } an opening in the wall x = const from the floor up to y1, or none · window: { x0, x1, y0, y1 } in the wall z = hi, or none · r: how wide the lamps are · faces: the colours of ceiling, walls, floor
 * (the wall of the window counts as the room's to its outer face: the frame and the sill stand in the room's light)
 * hands back: close(scene), once everything of the scene is there · open(k): how far the door stands open to light · set(state): see there */
export function roomCell({ lo, hi, wall = 0.1, back = 0, closet = [0.2, 0.75], niche = null, door = null, window: win = null, r = 0.12, faces = ['#e8e4da', '#dcd8cf', '#4a4038'] }) {
  const made = JSON.stringify([lo, hi, wall, back, closet, niche, door, win, r, faces]); if (MADE.has(made)) return MADE.get(made);
  const m = wall / 2, copies = new WeakMap(), L = [lo[0] - m, lo[1] - m, lo[2] - m - back], H = [hi[0] + m, hi[1] + m, hi[2] + (win ? wall + 0.12 : m)], vec = () => ({ value: new THREE.Vector3(...FAR) }), U = {
    uCellOpen: { value: 1 }, uCellSky: { value: new THREE.Color(1, 1, 1) }, uCellEnv: { value: 1 }, uCellTint: { value: new THREE.Color(1, 1, 1) }, uCellAir: { value: new THREE.Vector2(0, 0) },
    uCellA: { value: new THREE.Vector4(...FAR, 0) }, uCellB: { value: new THREE.Vector4(...FAR, 0) }, uCellWall: { value: -1 }, uCellPane: { value: new THREE.Color(0, 0, 0) }, uCellMain: vec(), uCellBack: vec(), uCellCup: { value: [0, 1].map(() => new THREE.Vector3(...FAR)) }, uCellLook: { value: [0, 1].map(() => new THREE.Vector4(0, 1, 0, 1)) },
  }, [cc, cw, cf] = faces.map(num);
  const pars = `
uniform float uCellOpen, uCellEnv, uCellWall; uniform vec3 uCellPane, uCellSky, uCellTint, uCellMain, uCellBack, uCellCup[ 2 ]; uniform vec2 uCellAir; uniform vec4 uCellA, uCellB, uCellLook[ 2 ];
vec3 cellAt( const in vec3 v ) { return cameraPosition + ( vec4( v, 0.0 ) * viewMatrix ).xyz; }
bool cellIn( const in vec3 p ) { return all( greaterThan( p, ${v3(L)} ) ) && all( lessThan( p, ${v3(H)} ) ); }
bool cellIs( const in vec3 l, const in vec3 q ) { return dot( abs( l - q ), vec3( 1.0 ) ) < 0.01; }
float cellCup( const in vec3 w, const in vec4 look ) { float c = dot( w, look.xyz ) / max( 0.001, length( w ) ); return look.w < 0.0 ? mix( - look.w, 1.0, smoothstep( 0.1, 0.75, c ) ) * smoothstep( 0.02, 0.22, c ) : mix( look.w, 1.0, smoothstep( -0.35, 0.75, c ) ); }
float cellPass( const in vec3 l, const in vec3 f, const in bool b, const in float soft ) {
	vec3 w = f - l; float k = 1.0; bool a = cellIn( l );
	if ( cellIs( l, uCellCup[ 0 ] ) ) k = cellCup( w, uCellLook[ 0 ] ); else if ( cellIs( l, uCellCup[ 1 ] ) ) k = cellCup( w, uCellLook[ 1 ] );
	else if ( cellIs( l, uCellBack ) ) k = mix( 0.35, 1.0, soft );
${niche ? `
	if ( a && b && ( f.z < ${n4(lo[2] - 0.03)} ) != ( l.z < ${n4(lo[2] - 0.03)} ) && ! cellIs( l, uCellMain ) ) { float t = ( ${n4(lo[2] - 0.03)} - l.z ) / w.z, x = l.x + w.x * t, e = 0.012 + ${n4(r)} * ( 1.0 - t ); k *= smoothstep( ${n4(niche.x0)} - e, ${n4(niche.x0)} + e, x ) * ( 1.0 - smoothstep( ${n4(niche.x1)} - e, ${n4(niche.x1)} + e, x ) ); }` : `
	if ( b && f.z < ${n4(lo[2] - 0.03)} ) k *= 0.45;`}
	if ( a == b ) return k;
	${door ? `float s = ( ${n4(door.x)} - l.x ) / w.x;
	if ( ! ( s > 0.0 && s < 1.0 ) ) return 0.0;
	vec3 p = l + w * s; float e = 0.012 + ${n4(r)} * ( 1.0 - s );
	return k * uCellOpen * smoothstep( ${n4(door.z0)} - e, ${n4(door.z0)} + e, p.z ) * ( 1.0 - smoothstep( ${n4(door.z1)} - e, ${n4(door.z1)} + e, p.z ) ) * ( 1.0 - smoothstep( ${n4(door.y1)} - e, ${n4(door.y1)} + e, p.y ) );` : 'return 0.0;'}
}
float cellLit( const in vec4 l, const in vec3 q, const in vec3 n, const in float soft ) { vec3 a = l.xyz - q; return l.w * max( 0.0, dot( n, a ) ) / pow( dot( a, a ) + soft, 1.5 ); }
vec3 cellSeen( const in vec3 p, const in vec3 way, const in float rough ) {
	vec3 d = mix( way, vec3( 1e-4 ), vec3( lessThan( abs( way ), vec3( 1e-4 ) ) ) ), t3 = ( mix( ${v3(lo)}, ${v3(hi)}, step( 0.0, d ) ) - p ) / d;
	float t = max( 0.0, min( t3.x, min( t3.y, t3.z ) ) ), soft = 0.05 + rough * rough * ( 0.2 + t * t ); vec3 q = p + d * t, n = -sign( d ) * step( t3, vec3( t + 1e-4 ) );
	vec3 face = n.y < -0.5 ? ${v3([cc.r, cc.g, cc.b])} : n.y > 0.5 ? ${v3([cf.r, cf.g, cf.b])} : ${v3([cw.r, cw.g, cw.b])};
	vec3 c = face * ( uCellTint * ( cellLit( uCellA, q, n, soft ) + cellLit( uCellB, q, n, soft ) + uCellAir.x ) * RECIPROCAL_PI + max( 0.0, uCellWall ) );${win ? `
	if ( n.z < -0.5 ) { float e = 0.02 + rough * rough * t * 1.1; vec2 a = smoothstep( vec2( ${n4(win.x0)}, ${n4(win.y0)} ) - e, vec2( ${n4(win.x0)}, ${n4(win.y0)} ) + e, q.xy ) * ( 1.0 - smoothstep( vec2( ${n4(win.x1)}, ${n4(win.y1)} ) - e, vec2( ${n4(win.x1)}, ${n4(win.y1)} ) + e, q.xy ) ); c = mix( c, uCellPane, a.x * a.y ); }` : ''}
	return c;
}
`, shade = `#include <shadowmap_pars_fragment>
#define CELL_WIDE ${coarse() ? 15 : 26}
#define CELL_THIN ${coarse() ? 9 : 14}
#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
float cellShade( sampler2D map, const in vec2 size, const in float bias, const in float wide, const in vec3 v, const in float near, const in float far, const in vec3 face, const in vec3 lamp ) {
	float len = length( v ); if ( len > far || len < near ) return 1.0;
	vec3 d = v / len, a = normalize( cross( d, abs( d.y ) < 0.9 ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 ) ) ), b = cross( d, a ); float texel = 0.5 / size.y, flat_ = dot( face, d ), sum = 0.0;
	#ifdef TOON
	float turn = 0.0, w = wide * 0.35;
	#else
	float turn = 6.2832 * fract( 52.9829189 * fract( dot( gl_FragCoord.xy, vec2( 0.06711056, 0.00583715 ) ) ) ), w = wide;
	#endif
	int n = wide > 0.2 ? CELL_WIDE : CELL_THIN; bool home = cellIn( lamp ); vec3 low = ${v3(lo)}, high = ${v3(hi)}; if ( lamp.z + v.z < low.z - 0.03 ) low.z -= ${n4(back)}; low -= lamp; high -= lamp;
	for ( int i = 0; i < CELL_WIDE; i ++ ) {
		if ( i >= n ) break;
		if ( i == 8 && ( sum < 0.01 || sum > 7.99 ) ) return sum / 8.0;                 // the first eight lie all over the glass: a point that sees all of it, or none, is done
		float k = float( ( i * 11 ) % n ), r = sqrt( ( k + 0.5 ) / float( n ) ) * w, t = k * 2.39996 + turn; vec3 q = normalize( d + ( a * cos( t ) + b * sin( t ) ) * r );
		float s = abs( flat_ ) > 0.02 ? clamp( len * flat_ / dot( face, q ), len * 0.8, len * 1.25 ) : len;   // how far the face's own plane lies that way: a wall never shades itself
		if ( home ) { vec3 c = mix( low, high, step( 0.0, q ) ) / ( q + vec3( 1e-6 ) ); s = min( s, min( c.x, min( c.y, c.z ) ) - 0.012 ); }   // … and no further than the room goes: nor does the floor it stands on
		sum += texture2DCompare( map, cubeToUV( q, texel ), ( s - near ) / ( far - near ) + bias );
	}
	return sum / float( n );
}
#endif`, lamps = THREE.ShaderChunk.lights_fragment_begin
    .replace('IncidentLight directLight;', '$&\nvec3 cellF = cellAt( geometryPosition ), cellL; bool cellB = cellIn( cellF ); float cellS, cellSoft = 1.0;\n#ifdef FLAT_SHADED\nvec3 cellN = inverseTransformDirection( normal, viewMatrix );\n#else\nvec3 cellN = inverseTransformDirection( normalize( vNormal ), viewMatrix );\n#endif')
    // a lamp that is out, or that this point does not see, costs nothing: no shadow is looked up for it and no sum of light done
    .replace('getPointLightInfo( pointLight, geometryPosition, directLight );', 'directLight.visible = false; directLight.color = vec3( 0.0 ); directLight.direction = vec3( 0.0, 1.0, 0.0 ); cellL = vec3( 1e5 ); cellS = 1.0;\n\t\tif ( pointLight.color != vec3( 0.0 ) ) { $& cellL = cellAt( pointLight.position ); directLight.color *= cellPass( cellL, cellF, cellB, cellSoft ); }')
    .replace(/directLight\.color \*= \( directLight\.visible && receiveShadow \) \? getPointShadow\([^;]*\) : 1\.0;/, 'if ( receiveShadow && directLight.color != vec3( 0.0 ) ) cellS = dot( cellN, cellL - cellF ) > 0.0 ? cellShade( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ].xyz, pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar, cellN, cellL ) : 0.0; directLight.color *= cellS; if ( cellB && cellIs( cellL, uCellMain ) ) cellSoft = cellS;')
    .replace(/(NUM_POINT_LIGHT_SHADOWS \)[\s\S]*?#endif\s*)(RE_Direct\( directLight)/, '$1if ( directLight.color != vec3( 0.0 ) ) $2')
    .replace('getSpotLightInfo( spotLight, geometryPosition, directLight );', '$&\n\t\tdirectLight.color *= cellPass( cellAt( spotLight.position ), cellF, cellB, 1.0 );'),
  air = `#include <lights_fragment_maps>
#if defined( RE_IndirectDiffuse )
	if ( cellB ) { float cellY = inverseTransformDirection( geometryNormal, viewMatrix ).y; irradiance = irradiance * uCellSky + uCellTint * uCellAir.x * ( 1.0 + uCellAir.y * cellY ) * mix( 0.6, 1.0, cellSoft ); iblIrradiance *= uCellEnv; if ( cellF.z < ${n4(lo[2] - 0.03)} ) irradiance *= mix( ${n4(closet[1])}, ${n4(closet[0])}, smoothstep( ${n4(lo[1] + 0.3)}, ${n4(lo[1] + 2)}, cellF.y ) ); }
#endif
#if defined( RE_IndirectSpecular )
	if ( cellB ) { if ( uCellWall < 0.0 ) radiance *= uCellEnv; else radiance = cellSeen( cellF, inverseTransformDirection( normalize( mix( reflect( - geometryViewDir, geometryNormal ), geometryNormal, material.roughness * material.roughness ) ), viewMatrix ), material.roughness ) * ( 1.0 - 0.8 * smoothstep( 0.5, 0.85, material.roughness ) ); }   // (cloth and plaster show next to nothing of it)
#endif`, key = ` cell ${[...L, ...H, ...lo, ...hi, r, ...closet, ...(niche ? [niche.x0, niche.x1] : []), ...(door ? [door.x, door.z0, door.z1, door.y1] : [])].map(n4).join(' ')} ${faces}`;
  if (lamps.split('cellPass').length !== 3 || !lamps.includes('cellF =') || !lamps.includes('cellSoft = cellS') || !lamps.includes(') ) RE_Direct( directLight')) throw new Error('cell.js: three’s light loop reads otherwise than it did');
  const put = (u, v) => u.value.set(...(v || FAR)); let leaf = 1, doorK = 1;
  const cell = {
    open(k) { leaf = k; U.uCellOpen.value = leaf * doorK; },
    /** the state of its light: sky, env (shares of the hour's own), and by lamp light: the lamps [x, y, z, strength] (two at most), their colour, how strong the even light of the walls is
     * and how much more of it comes from above, the first lamp (where), the one that stands for its walls (where), the ones in a glass cup [where, the way its mouth looks, the share its glass lets through] (two at most; a share below nought: a window, minus how much it still gives sideways, and nothing along its own wall), door: how strong the light that comes in at the door is;
     * wall, pane: how bright the walls and the window stand in a shiny face by day (no wall given: the hour's painted surroundings, as anywhere) */
    set({ wall: ww = -1, pane = [0, 0, 0], sky = 1, env = 1, lamps: l = [], tint = '#ffffff', air: a = 0, up = 0, main = null, back: q = null, cups = [], door: dk = 1 } = {}) {
      doorK = dk; U.uCellOpen.value = leaf * doorK;
      U.uCellSky.value.setRGB(sky, sky, sky); U.uCellEnv.value = env; U.uCellWall.value = ww; U.uCellPane.value.setRGB(...pane); U.uCellTint.value.set(tint); U.uCellAir.value.set(a, up);
      for (const [i, u] of [U.uCellA, U.uCellB].entries()) if (l[i]) u.value.set(...l[i]); else u.value.set(...FAR, 0);
      put(U.uCellMain, main); put(U.uCellBack, q); for (const i of [0, 1]) { const c = cups[i]; U.uCellCup.value[i].set(...(c ? c[0] : FAR)); if (c) { const n = Math.hypot(...c[1]); U.uCellLook.value[i].set(...c[1].map(v => v / n), c[2]); } }
    },
    close(scene) {
      const common = commons(), change = mat => {
        if (!(mat.isMeshStandardMaterial || mat.isMeshLambertMaterial || mat.isMeshPhongMaterial || mat.isMeshToonMaterial)) return mat;
        if (common.has(mat)) { let c = copies.get(mat); if (!c) { copies.set(mat, c = mat.clone()); c.userData = mat.userData; if (mat.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile) { c.onBeforeCompile = mat.onBeforeCompile; c.customProgramCacheKey = mat.customProgramCacheKey; } } mat = c; }
        if (!CHANGED.has(mat)) { CHANGED.add(mat);
          const was = mat.onBeforeCompile, old = mat.customProgramCacheKey === THREE.Material.prototype.customProgramCacheKey ? () => was.toString() : mat.customProgramCacheKey;
          mat.onBeforeCompile = (sh, by) => { was.call(mat, sh, by); Object.assign(sh.uniforms, U); sh.fragmentShader = sh.fragmentShader.replace('#include <lights_pars_begin>', '$&' + pars).replace('#include <shadowmap_pars_fragment>', shade).replace('#include <lights_fragment_begin>', lamps).replace('#include <lights_fragment_maps>', air); };
          mat.customProgramCacheKey = () => old.call(mat) + key; mat.needsUpdate = true;
        }
        return mat;
      };
      scene.traverse(o => { if (o.material) o.material = Array.isArray(o.material) ? o.material.map(change) : change(o.material); });
    },
    uniforms: U,
  };
  MADE.set(made, cell); return cell;
}
