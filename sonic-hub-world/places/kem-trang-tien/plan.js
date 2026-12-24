/* The plan of the ice-cream hall at 35 Tràng Tiền. Metres; x runs left as one walks in, z into the hall, y up; its own north (−z, the
   street) is 16.7° east of the compass's. The origin is the middle of the front, on the floor.

      phố Tràng Tiền
     ─── kerb ─────────────── z −4.7
      the arcade
     ▐█▌ way in ▐█▌ way in ▐█▌  z 0
      under the old house
     ├───────────────────────┤ z 8
     │ cones (since 2010)    │
     │ a room with tables    │   motorbikes along the wall
     │ (2008)                │
     │                       │
     ├── rails ──────────────┤ z 27.5
     │══ the counter ════════│ z 28.6
     └───────────────────────┘ z 34                                                                                         */
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
export const ROOMS = { arcade: R(-9, -4.7, 9, 0), way: R(-4.4, 0, 4.4, 8), hall: R(-5.4, 8, 5, 28.6), counter: R(-4.4, 28.6, 4.3, 34) };
/** which room a spot is in, by the names the light's files use */
export const room = (x, y, z) => (z < 0 ? 'pho' : z < 8 ? 'loi-vao' : z < 24.5 ? 'nha' : 'quay');
/** where each part is entered when picked from the list: x, y, z, heading (0 = towards the street, 90 = left as one walks in), pitch */
export const VIEWS = {
  'cua': { name: 'Trước cửa', pose: [0.9, 1.5, -4.0, 184, 8] },
  'trong-nha': { name: 'Trong nhà để xe', pose: [1.7, 1.5, 8.7, 184, 1] },
  'ben-hong': { name: 'Bên hông', pose: [0.2, 1.5, 11.4, 261, 1] },
  'quay': { name: 'Quầy kem', pose: [0.2, 1.5, 23.8, 181, 4] },
  'nhin-ra': { name: 'Từ quầy nhìn ra', pose: [1.6, 1.5, 26.2, 8, 1] },
};
/** what answers a touch, in each phase: x, y, z, how near a tap has to come */
const ALL = { 'cua': [0.9, 1.1, -4.45, 0.5], 'bien': [1.9, 3.12, -0.46, 0.6], 'quay': [-0.2, 1.35, 28.4, 0.6], 'xe': [3.9, 0.95, 17.6, 0.6], 'mai': [-0.2, 4.15, 18.1, 0.6], 'doi-dien': [3.6, 3.0, -19.8, 1.4] };
export const DOTS = {
  k2008: { ...ALL, 'phong-ngoi': [-5.3, 1.35, 12.4, 0.6] },
  k2010: { ...ALL, 'oc-que': [-8.3, 1.3, 12.6, 0.6], 'ap-phich': [4.9, 2.6, 12.1, 0.6] },
  k2013: { ...ALL, 'oc-que': [-8.3, 1.3, 12.6, 0.6], 'bien-lon': [0, 5.6, -4.75, 0.9] },
  k2017: { ...ALL, 'oc-que': [-8.3, 1.3, 12.6, 0.6] },
};
