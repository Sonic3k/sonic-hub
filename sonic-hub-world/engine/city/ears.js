/* earcut 3.3.0 (https://github.com/mapbox/earcut), its comments left out, wrapped in a function with no outer names so that a Worker can be given it.
   ISC License. Copyright (c) 2026, Mapbox. Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is
   hereby granted, provided that the above copyright notice and this permission notice appear in all copies. THE SOFTWARE IS PROVIDED "AS IS" AND THE
   AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. */
export function ears() {
  const steiners = new Set();
  const splitStack = [];
  let filteredOut = false;
  let ringsArea = 0, earsArea = 0;
  function earcut(data, holeIndices, dim = 2) {
      const hasHoles = holeIndices && holeIndices.length;
      const outerLen = hasHoles ? holeIndices[0] * dim : data.length;
      if (steiners.size) steiners.clear();
      ringsArea = earsArea = 0;
      let outerNode = linkedList(data, 0, outerLen, dim, true);
      const triangles = [];
      if (!outerNode || outerNode.next === outerNode.prev) return triangles;
      let minX = 0, minY = 0, invSize = 0;
      if (hasHoles) outerNode = eliminateHoles(data, holeIndices, outerNode, dim);
      if (data.length > 80 * dim) {
          minX = data[0];
          minY = data[1];
          let maxX = minX;
          let maxY = minY;
          for (let i = dim; i < outerLen; i += dim) {
              const x = data[i];
              const y = data[i + 1];
              if (x < minX) minX = x;
              if (y < minY) minY = y;
              if (x > maxX) maxX = x;
              if (y > maxY) maxY = y;
          }
          invSize = Math.max(maxX - minX, maxY - minY);
          invSize = invSize !== 0 ? 32767 / invSize : 0;
      }
      earcutLinked(outerNode, triangles, minX, minY, invSize);
      while (splitStack.length) earcutLinked( (splitStack.pop()), triangles, minX, minY, invSize);
      return triangles;
  }
  function linkedList(data, start, end, dim, clockwise) {
      let last = null;
      const sum = signedArea(data, start, end, dim);
      ringsArea += clockwise ? Math.abs(sum) : -Math.abs(sum); // only the outer ring is clockwise
      if (clockwise === (sum > 0)) {
          for (let i = start; i < end; i += dim) last = insertNode(i / dim | 0, data[i], data[i + 1], last);
      } else {
          for (let i = end - dim; i >= start; i -= dim) last = insertNode(i / dim | 0, data[i], data[i + 1], last);
      }
      if (last && equals(last, last.next)) {
          removeNode(last);
          last = last.next;
      }
      return last;
  }
  function filterPoints(start, end = start) {
      const full = end === start;
      let p = start, again;
      do {
          again = false;
          if (p !== p.next && (steiners.size === 0 || !steiners.has(p)) &&
              (equals(p, p.next) || area(p.prev, p, p.next) === 0)) {
              if (full || p === end) end = p.prev; // pull the stop bound back past the removal
              filteredOut = true;
              removeNode(p);
              p = p.prev;         // re-check the predecessor
              again = true;
          } else if (full || p !== end) {
              p = p.next;
              again = !full;      // local heal: keep looping until the sweep reaches end
          }
      } while (again || p !== end);
      return end;
  }
  function earcutLinked(ear, triangles, minX, minY, invSize) {
      if (invSize) indexCurve(ear, minX, minY, invSize);
      let stop = ear, cured = false, convex = invSize ? isConvex(ear) : false;
      let sum = 0; // summed up locally because writing a module-level double for each ear is slower
      while (ear.prev !== ear.next) {
          const prev = ear.prev;
          const next = ear.next;
          const earArea = area(prev, ear, next);
          if (earArea < 0 && (convex || (invSize ? isEarHashed(ear, minX, minY, invSize) : isEar(ear)))) {
              triangles.push(prev.i, ear.i, next.i); // cut off the triangle
              sum -= earArea;
              removeNode(ear);
              ear = next;
              stop = next;
              continue;
          }
          convex = false;
          ear = next;
          if (ear === stop) {
              filteredOut = false;
              ear = filterPoints(ear);
              if (filteredOut) { stop = ear; continue; }
              if (!cured) {
                  ear = cureLocalIntersections(ear, triangles);
                  stop = ear;
                  cured = true;
                  continue;
              }
              splitEarcut(ear);
              break;
          }
      }
      earsArea += sum;
  }
  function isConvex(start) {
      let p = start;
      do {
          if (area(p.prev, p, p.next) >= 0) return false;
          p = p.next;
      } while (p !== start);
      return true;
  }
  function isEar(ear) {
      const a = ear.prev, b = ear, c = ear.next,
          ax = a.x, bx = b.x, cx = c.x, ay = a.y, by = b.y, cy = c.y,
          x0 = Math.min(ax, bx, cx), // triangle bbox
          y0 = Math.min(ay, by, cy),
          x1 = Math.max(ax, bx, cx),
          y1 = Math.max(ay, by, cy);
      let p = c.next;
      while (p !== a) {
          if (p.x >= x0 && p.x <= x1 && p.y >= y0 && p.y <= y1 && !(ax === p.x && ay === p.y) &&
              pointInTriangle(ax, ay, bx, by, cx, cy, p.x, p.y) && area(p.prev, p, p.next) >= 0) return false;
          p = p.next;
      }
      return true;
  }
  function isEarHashed(ear, minX, minY, invSize) {
      const a = ear.prev, b = ear, c = ear.next,
          ax = a.x, bx = b.x, cx = c.x, ay = a.y, by = b.y, cy = c.y,
          x0 = Math.min(ax, bx, cx), // triangle bbox
          y0 = Math.min(ay, by, cy),
          x1 = Math.max(ax, bx, cx),
          y1 = Math.max(ay, by, cy),
          minZ = zOrder(x0, y0, minX, minY, invSize), // z-order range for the current triangle bbox;
          maxZ = zOrder(x1, y1, minX, minY, invSize);
      let p = ear.prevZ;
      while (p && p.z >= minZ) { // look for points inside the triangle in decreasing z-order
          if (p.x >= x0 && p.x <= x1 && p.y >= y0 && p.y <= y1 && p !== c && !(ax === p.x && ay === p.y) &&
              pointInTriangle(ax, ay, bx, by, cx, cy, p.x, p.y) && area(p.prev, p, p.next) >= 0) return false;
          p = p.prevZ;
      }
      let n = ear.nextZ;
      while (n && n.z <= maxZ) { // look for points in increasing z-order
          if (n.x >= x0 && n.x <= x1 && n.y >= y0 && n.y <= y1 && n !== c && !(ax === n.x && ay === n.y) &&
              pointInTriangle(ax, ay, bx, by, cx, cy, n.x, n.y) && area(n.prev, n, n.next) >= 0) return false;
          n = n.nextZ;
      }
      return true;
  }
  function cureLocalIntersections(start, triangles) {
      let p = start;
      let cured = false;
      do {
          const a = p.prev,
              b = p.next.next;
          if (intersects(a, p, p.next, b, false) && locallyInside(a, b) && locallyInside(b, a)) {
              triangles.push(a.i, p.i, b.i);
              earsArea += Math.abs(area(a, p, b));
              removeNode(p);
              removeNode(p.next);
              p = start = b;
              cured = true;
          }
          p = p.next;
      } while (p !== start);
      return cured ? filterPoints(p) : p;
  }
  function splitEarcut(start) {
      let a = start;
      do {
          let b = a.next.next;
          while (b !== a.prev) {
              if (a.i !== b.i && isValidDiagonal(a, b)) {
                  let c = splitPolygon(a, b);
                  a = filterPoints(a, a.next);
                  c = filterPoints(c, c.next);
                  splitStack.push(c, a);
                  return;
              }
              b = b.next;
          }
          a = a.next;
      } while (a !== start);
  }
  let indexActive = false;
  function eliminateHoles(data, holeIndices, outerNode, dim) {
      const queue = [];
      for (let i = 0, len = holeIndices.length; i < len; i++) {
          const start = holeIndices[i] * dim;
          const end = i < len - 1 ? holeIndices[i + 1] * dim : data.length;
          const list =  (linkedList(data, start, end, dim, false));
          if (list === list.next) steiners.add(list);
          queue.push(getLeftmost(list));
      }
      queue.sort(compareXYSlope);
      buildBlockIndex(data.length / dim, holeIndices.length);
      indexSegment(outerNode, outerNode);
      indexActive = true;
      for (let i = 0; i < queue.length; i++) {
          outerNode = eliminateHole(queue[i], outerNode);
      }
      indexActive = false;
      return filterPoints(outerNode);
  }
  function compareXYSlope(a, b) {
      return a.x - b.x || a.y - b.y ||
          (a.next.y - a.y) / (a.next.x - a.x) -
          (b.next.y - b.y) / (b.next.x - b.x);
  }
  function eliminateHole(hole, outerNode) {
      const bridge = findHoleBridge(hole, outerNode);
      if (!bridge) {
          return outerNode;
      }
      const bridgeReverse = splitPolygon(bridge, hole);
      const bridge2 = bridgeReverse.next;
      indexSegment(bridge, bridge2.next);
      filterPoints(bridgeReverse.prev, bridgeReverse);
      const a = bridge.prev;
      if (area(a, bridge, hole) === 0 && (a.x - bridge.x) * (hole.x - bridge.x) + (a.y - bridge.y) * (hole.y - bridge.y) < 0) return bridge;
      return filterPoints(bridge, bridge.next);
  }
  const K = 16; // edges per block
  let blockBBox = new Float64Array(0); // [minX,minY,maxX,maxY] per block
  let numBlocks = 0;
  const blockHead = []; // first node of each block's segment
  const blockStop = []; // node just past each block's segment (exclusive walk bound)
  function buildBlockIndex(maxNodes, numHoles) {
      const maxBlocks = Math.ceil((maxNodes + 2 * numHoles) / K) + numHoles + 2;
      if (blockBBox.length < maxBlocks * 4) blockBBox = new Float64Array(maxBlocks * 4);
      numBlocks = 0;
  }
  function indexSegment(head, stop) {
      let p = head;
      do {
          const b = numBlocks++;
          blockHead[b] = p;
          let minX = p.x, minY = p.y, maxX = p.x, maxY = p.y;
          let k = 0;
          do {
              const c = p.next; // edge p->c; bbox must bound both endpoints
              p.z = b; // reuse z as the owning block during eliminateHoles (see growBlock)
              if (c.x < minX) minX = c.x; if (c.x > maxX) maxX = c.x;
              if (c.y < minY) minY = c.y; if (c.y > maxY) maxY = c.y;
              p = c;
          } while (++k < K && p !== stop);
          blockStop[b] = p;
          const g = b * 4;
          blockBBox[g] = minX; blockBBox[g + 1] = minY; blockBBox[g + 2] = maxX; blockBBox[g + 3] = maxY;
      } while (p !== stop);
  }
  function growBlock(head, tail) {
      const g = head.z * 4;
      if (tail.x < blockBBox[g]) blockBBox[g] = tail.x;
      if (tail.y < blockBBox[g + 1]) blockBBox[g + 1] = tail.y;
      if (tail.x > blockBBox[g + 2]) blockBBox[g + 2] = tail.x;
      if (tail.y > blockBBox[g + 3]) blockBBox[g + 3] = tail.y;
  }
  function liveBlockStop(b) {
      let stop = blockStop[b];
      while (stop.prev.next !== stop) stop = stop.next;
      blockStop[b] = stop;
      return stop;
  }
  function liveBlockHead(b) {
      let head = blockHead[b];
      while (head.prev.next !== head) head = head.next;
      blockHead[b] = head;
      return head;
  }
  function findHoleBridge(hole, outerNode) {
      let p = outerNode;
      const hx = hole.x;
      const hy = hole.y;
      let qx = -Infinity;
      let m;
      if (equals(hole, p)) return p;
      for (let b = 0, g = 0; b < numBlocks; b++, g += 4) {
          if (hy < blockBBox[g + 1] || hy > blockBBox[g + 3] || blockBBox[g] > hx || blockBBox[g + 2] <= qx) continue;
          const stop = liveBlockStop(b);
          p = liveBlockHead(b);
          do {
              if (equals(hole, p.next)) return p.next;
              else if (hy <= p.y && hy >= p.next.y && p.next.y !== p.y) {
                  const x = p.x + (hy - p.y) * (p.next.x - p.x) / (p.next.y - p.y);
                  if (x <= hx && x > qx) {
                      qx = x;
                      m = p.x < p.next.x ? p : p.next;
                      if (x === hx) return m; // hole touches outer segment; pick leftmost endpoint
                  }
              }
              p = p.next;
          } while (p !== stop);
      }
      if (!m) return null;
      const mx = m.x;
      const my = m.y;
      const tminY = Math.min(hy, my); // the triangle's y span; x span is [mx, hx]
      const tmaxY = Math.max(hy, my);
      let tanMin = Infinity;
      for (let b = 0, g = 0; b < numBlocks; b++, g += 4) {
          if (blockBBox[g + 2] < mx || blockBBox[g] > hx || blockBBox[g + 3] < tminY || blockBBox[g + 1] > tmaxY) continue;
          const stop = liveBlockStop(b);
          p = liveBlockHead(b);
          do {
              if (hx >= p.x && p.x >= mx && hx !== p.x &&
                      pointInTriangle(hy < my ? hx : qx, hy, mx, my, hy < my ? qx : hx, hy, p.x, p.y)) {
                  const tan = Math.abs(hy - p.y) / (hx - p.x); // tangential
                  if ((locallyInside(p, hole) || (p.y === hy && p.next.y === hy && p.next.x > hx)) &&
                      (tan < tanMin || (tan === tanMin && (p.x > m.x || (p.x === m.x && sectorContainsSector(m, p)))))) {
                      m = p;
                      tanMin = tan;
                  }
              }
              p = p.next;
          } while (p !== stop);
      }
      return m;
  }
  function sectorContainsSector(m, p) {
      return area(m.prev, m, p.prev) < 0 && area(p.next, m, m.next) < 0;
  }
  const sortArr = [];
  let sortBuf = [];
  let zArr = new Uint32Array(0);
  let zBuf = new Uint32Array(0);
  const counts = new Uint32Array(256);
  function indexCurve(start, minX, minY, invSize) {
      let p = start;
      let n = 0;
      do {
          p.z = zOrder(p.x, p.y, minX, minY, invSize);
          sortArr[n++] = p;
          p = p.next;
      } while (p !== start);
      sortNodes(n);
      let prev = null;
      for (let i = 0; i < n; i++) {
          const node = sortArr[i];
          node.prevZ = prev;
          if (prev) prev.nextZ = node;
          prev = node;
      }
       (prev).nextZ = null;
      sortArr.fill( ( (null)), 0, n);
      sortBuf.fill( ( (null)), 0, n);
  }
  function sortNodes(n) {
      if (n <= 32) {
          for (let i = 1; i < n; i++) {
              const node = sortArr[i], z = node.z;
              let j = i - 1;
              while (j >= 0 && sortArr[j].z > z) { sortArr[j + 1] = sortArr[j]; j--; }
              sortArr[j + 1] = node;
          }
          return;
      }
      if (zArr.length < n) {
          zArr = new Uint32Array(n);
          zBuf = new Uint32Array(n);
          sortBuf = new Array(n);
      }
      for (let i = 0; i < n; i++) zArr[i] = sortArr[i].z;
      radixPass(n, sortArr, zArr, sortBuf, zBuf, 0);
      radixPass(n, sortBuf, zBuf, sortArr, zArr, 8);
      radixPass(n, sortArr, zArr, sortBuf, zBuf, 16);
      radixPass(n, sortBuf, zBuf, sortArr, zArr, 24);
  }
  function radixPass(n, src, srcZ, dst, dstZ, shift) {
      counts.fill(0);
      for (let i = 0; i < n; i++) counts[(srcZ[i] >>> shift) & 0xff]++;
      let sum = 0;
      for (let b = 0; b < 256; b++) { const c = counts[b]; counts[b] = sum; sum += c; }
      for (let i = 0; i < n; i++) {
          const z = srcZ[i];
          const pos = counts[(z >>> shift) & 0xff]++;
          dst[pos] = src[i];
          dstZ[pos] = z;
      }
  }
  function zOrder(x, y, minX, minY, invSize) {
      x = (x - minX) * invSize | 0;
      y = (y - minY) * invSize | 0;
      x = (x | (x << 8)) & 0x00FF00FF;
      x = (x | (x << 4)) & 0x0F0F0F0F;
      x = (x | (x << 2)) & 0x33333333;
      x = (x | (x << 1)) & 0x55555555;
      y = (y | (y << 8)) & 0x00FF00FF;
      y = (y | (y << 4)) & 0x0F0F0F0F;
      y = (y | (y << 2)) & 0x33333333;
      y = (y | (y << 1)) & 0x55555555;
      return x | (y << 1);
  }
  function getLeftmost(start) {
      let p = start,
          leftmost = start;
      do {
          if (p.x < leftmost.x || (p.x === leftmost.x && p.y < leftmost.y)) leftmost = p;
          p = p.next;
      } while (p !== start);
      return leftmost;
  }
  function pointInTriangle(ax, ay, bx, by, cx, cy, px, py) {
      return (cx - px) * (ay - py) >= (ax - px) * (cy - py) &&
             (ax - px) * (by - py) >= (bx - px) * (ay - py) &&
             (bx - px) * (cy - py) >= (cx - px) * (by - py);
  }
  function isValidDiagonal(a, b) {
      const zeroLength = equals(a, b) && area(a.prev, a, a.next) > 0 && area(b.prev, b, b.next) > 0; // degenerate case
      return a.next.i !== b.i && (zeroLength || locallyInside(a, b) && locallyInside(b, a) && // // locally visible
          (area(a.prev, a, b.prev) !== 0 || area(a, b.prev, b) !== 0)) && // no opposite-facing sectors
          !intersectsPolygon(a, b) && (zeroLength || middleInside(a, b)); // doesn't intersect other edges, diagonal inside polygon
  }
  function area(p, q, r) {
      return (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y);
  }
  function equals(p1, p2) {
      return p1.x === p2.x && p1.y === p2.y;
  }
  function intersects(p1, q1, p2, q2, includeBoundary = true) {
      const o1 = area(p1, q1, p2);
      const o2 = area(p1, q1, q2);
      const o3 = area(p2, q2, p1);
      const o4 = area(p2, q2, q1);
      if (((o1 > 0 && o2 < 0) || (o1 < 0 && o2 > 0)) && ((o3 > 0 && o4 < 0) || (o3 < 0 && o4 > 0))) return true;
      if (!includeBoundary) return false;
      if (o1 === 0 && onSegment(p1, p2, q1)) return true; // p1, q1 and p2 are collinear and p2 lies on p1q1
      if (o2 === 0 && onSegment(p1, q2, q1)) return true; // p1, q1 and q2 are collinear and q2 lies on p1q1
      if (o3 === 0 && onSegment(p2, p1, q2)) return true; // p2, q2 and p1 are collinear and p1 lies on p2q2
      if (o4 === 0 && onSegment(p2, q1, q2)) return true; // p2, q2 and q1 are collinear and q1 lies on p2q2
      return false;
  }
  function onSegment(p, q, r) {
      return q.x <= Math.max(p.x, r.x) && q.x >= Math.min(p.x, r.x) && q.y <= Math.max(p.y, r.y) && q.y >= Math.min(p.y, r.y);
  }
  function intersectsPolygon(a, b) {
      const minX = Math.min(a.x, b.x);
      const maxX = Math.max(a.x, b.x);
      const minY = Math.min(a.y, b.y);
      const maxY = Math.max(a.y, b.y);
      let p = a;
      do {
          const n = p.next;
          if ((p.x > maxX && n.x > maxX) || (p.x < minX && n.x < minX) ||
              (p.y > maxY && n.y > maxY) || (p.y < minY && n.y < minY)) {
              p = n;
              continue;
          }
          if (p.i !== a.i && n.i !== a.i && p.i !== b.i && n.i !== b.i &&
                  intersects(p, n, a, b)) return true;
          p = n;
      } while (p !== a);
      return false;
  }
  function locallyInside(a, b) {
      return area(a.prev, a, a.next) < 0 ?
          area(a, b, a.next) >= 0 && area(a, a.prev, b) >= 0 :
          area(a, b, a.prev) < 0 || area(a, a.next, b) < 0;
  }
  function middleInside(a, b) {
      let p = a;
      let inside = false;
      const px = (a.x + b.x) / 2;
      const py = (a.y + b.y) / 2;
      do {
          const n = p.next;
          if (((p.y > py) !== (n.y > py)) && (px < (n.x - p.x) * (py - p.y) / (n.y - p.y) + p.x))
              inside = !inside;
          p = n;
      } while (p !== a);
      return inside;
  }
  function splitPolygon(a, b) {
      const a2 = createNode(a.i, a.x, a.y),
          b2 = createNode(b.i, b.x, b.y),
          an = a.next,
          bp = b.prev;
      a.next = b;
      b.prev = a;
      a2.next = an;
      an.prev = a2;
      b2.next = a2;
      a2.prev = b2;
      bp.next = b2;
      b2.prev = bp;
      return b2;
  }
  function insertNode(i, x, y, last) {
      const p = createNode(i, x, y);
      if (!last) {
          p.prev = p;
          p.next = p;
      } else {
          p.next = last.next;
          p.prev = last;
          last.next.prev = p;
          last.next = p;
      }
      return p;
  }
  function removeNode(p) {
      p.next.prev = p.prev;
      p.prev.next = p.next;
      if (p.prevZ) p.prevZ.nextZ = p.nextZ;
      if (p.nextZ) p.nextZ.prevZ = p.prevZ;
      if (indexActive) growBlock(p.prev, p.next);
  }
  function createNode(i, x, y) {
      return  ( ({
          i, // vertex index in coordinates array
          x, y, // vertex coordinates
          prev: null, // previous and next vertex nodes in a polygon ring
          next: null,
          z: 0, // z-order curve value; doubles as owning block in the hole-bridge index during eliminateHoles
          prevZ: null, // previous and next nodes in z-order
          nextZ: null
      }));
  }
  function signedArea(data, start, end, dim) {
      const y0 = data[start + 1]; // measure y from the ring itself to avoid big roundoff far from the origin
      let sum = 0;
      for (let i = start, j = end - dim; i < end; i += dim) {
          sum += (data[j] - data[i]) * ((data[i + 1] - y0) + (data[j + 1] - y0));
          j = i;
      }
      return sum;
  }
   let edgeStack;
   let he;
   let hTable;
   let hStamp;
   let edgeStamp;
  let hMask = 0, gen = 0;
  function orient(ax, ay, bx, by, cx, cy) {
      return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax);
  }
  function inCircle(ax, ay, bx, by, cx, cy, px, py) {
      const dx = ax - px, dy = ay - py, ex = bx - px, ey = by - py, fx = cx - px, fy = cy - py;
      const ap = dx * dx + dy * dy, bp = ex * ex + ey * ey, cp = fx * fx + fy * fy;
      const s = ap + bp + cp;
      return dx * (ey * cp - bp * fy) - dy * (ex * cp - bp * fx) + ap * (ex * fy - ey * fx) <= 1e-13 * s * s;
  }
  function nextHE(e) { // next half-edge within the same triangle
      return e - e % 3 + (e + 1) % 3;
  }
  function ensureScratch(n) {
      if (!edgeStack || edgeStack.length < n) edgeStack = new Int32Array(n);
      if (!he || he.length < n) he = new Int32Array(n);
      if (!edgeStamp || edgeStamp.length < n) edgeStamp = new Uint8Array(n);
      let size = 1;
      while (size < n * 4) size <<= 1; // power-of-two table, load factor <= 0.25
      if (!hTable || hTable.length < size) { hTable = new Int32Array(size); hStamp = new Uint32Array(size); }
      hMask = size - 1;
  }
  return earcut;
}
