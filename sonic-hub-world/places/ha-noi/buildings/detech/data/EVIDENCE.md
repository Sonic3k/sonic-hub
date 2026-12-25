# Đại học FPT in toà nhà Detech: what it rests on

8 Tôn Thất Thuyết, Cầu Giấy (15B Phạm Hùng on papers of those years). The low yellow house of three storeys, not Detech Tower, the
high office block that was finished on the plot to its west in 2012 and carries the same name and number: that one stands beside
the school from the stage of June 2012 on, and before that there is a pit.

## The outside

| What | From |
|---|---|
| where everything lies, how long, how wide | the map's outlines, and pictures from the air of nine days (5/11/2002, 18/10/2008, 5/12/2009, 9/2/2010, 7/7/2010, 19/6/2012, 30/9/2012, 3/11/2013, 3/12/2013), laid over one another by what lasts: roofs, kerbs, the canal |
| the front: its columns, storeys, windows, the porch, the letters | eight rounds of the street in front of it (April 2022, January 2026); pictures round a point of October 2014 and April 2017; his own of autumn 2008 |
| the tower at the corner, the terrace and its canopy on the lane's side, the wing's fourth storey, the hut with blue boards next door | three pictures of his of autumn 2008 |
| the block of the stair, the wing and its cut corners, the roofs, the sheds | the pictures from the air, two of which lean opposite ways (30/9/2012, from the south; 5/12/2009, from the north) |
| the porch's colours, the glass canopy, the cloth over it, students in green, the coaches at the kerb, the high grass and its daisies between the roadways | his pictures of the days his class came in, autumn 2008 |
| the yard behind: the back wall, the steel stair, the small roof over the motorbikes, the long shed with its braces and lamps, the pots | his two pictures of 22 April 2009 |
| the lane on the east side | the pictures from the air; a picture round a point of October 2014 at its mouth |
| the house next door half built, its fence, the hoist | his of autumn 2008 |
| what was built when, on both sides of the street | the pictures from the air; stages: `plan.js`, STAGES |

Those pictures were looked at and measured, none is in the repository.

**Six stages** (`plan.js`): October 2008, December 2009, July 2010, June 2012, November 2013, October 2014; each stands for the time
round it. In the weeks from 1 September to 15 October 2008 there are also the cloth, the coaches and the students in green.

## Measured

- **The front**: 70.4 m from wall to wall, its columns 6.94 m apart, a storey 4.06 m. The eight rounds of the street, solved together, make it
  72.1 m; two pictures from the air, whose scale is exact, 70.3 and 70.6: what is read off the street is taken at 0.978 of itself.
  (Until 25/12/2026 it stood here 62 m long: the pictures from the street had been read as if they were taken nearer to the wall.)
- **How deep**: the main house 29 m, the wing's back wall 45.9 m behind the front. The map has 31 and 49: it was traced from a picture that leans.
- **The block of the stair**: 6.8 × 7.3 m, in the inner corner between the main house and the wing, about 20 m high, with a tank of steel on its roof.
- **How high**, above the roadway: the floors 0.95, 5.03 and 9.08 m, the cornice 13.6, the tower 19.5 (7.6 × 5.5 m), the canopy by the lane 18.
  The tower, the canopy and the letters lie on the three pictures of autumn 2008 within a few points of 1024; so do the front's columns and
  windows on two long strips made of the street's pictures of October 2014, within 10 to 20 cm.
- **The yard behind.** The camera of one of the two pictures is solved from the back wall alone, its windows, cornice and corner taken to be as high
  as the front's: 2 points of 1280 are left over. That of the other, taken three seconds before or after, is solved from the steel stair alone:
  it comes out 35 cm beside the first and as high, and has the eave of the long shed where the first has it, within 0.2 to 0.4 m. From the two: the stair's four posts,
  4.05 × 2.4 m, 4 m from the west end; its landings at every half storey, those at the far end as high as the floors, each with a door on it; the steep flight from the last
  step's breadth across onto the roof; the ledge under the third floor, whose underside slopes back and which was cut off where the stair stands; the eave of
  the long shed, 3.4 m high, 21 to 24° to the wall; its posts 4 m apart; the small roof on one row of posts, its edges higher than its middle.
  The garden's wall, where the shed ends, the sheds after it: from the air. (Until 25/12/2026 these two pictures were taken for the lane on the east side.)

## Guessed, or left as it is

- The back of the wing, the side to the yard and the west side of the house: no picture shows them. They have windows like the rest; the block has one at each turn of the stair, where the inside
  has them (`places/fpt-detech/`).
- By the wheels of a scooter and by how tall he is, the yard behind lay about 0.4 m higher than the street. Here it lies level with the lane.
- The roadway and its kerb lie about 1.2 m nearer to the house than on the pictures from the street.
- The rooms inside were measured by their floor tiles and come out a little larger than this: 72 × 31 m. A door or a window inside is found out here within a metre.
- When the letters on the roof turned from dark red to blue, and when the front's bays were painted grey blue: seen so in October 2014, not on
  his pictures of 2008 and 2009. The letters change with the stage of June 2012, the bays with that of October 2014.
- How high the far houses were at a stage where only their roofs are seen from above: from their shadows.
- The two low houses along the north of the yard, behind the wing: only their roofs are seen, from the air. That they were storerooms, a door and a window to each, is guessed.
- Which motorbikes and people stand where.

`node places/ha-noi/buildings/detech/checks.mjs` walks to the seven spots, up the lane, round the wing and through the yard behind, up the porch into the school and out again, and through the stages, and
counts what a frame costs (`quick`: without the last).
