# Maximum-area permutation polygons for 22 through 29 vertices

Kevinzhou123160 · 31 December 2026 · Prepared with OpenAI Codex

This is an exact computer-assisted enumeration for [OEIS A288250](https://oeis.org/A288250). Both coordinates of the vertices separately permute 1 through n. The polygon must be simple and no two edges may be parallel. We identify cycles under change of starting vertex, reversal and the eight symmetries of the square. This agrees with the edge-set equivalence in the [Left to Solve statement](https://lefttosolve.com/p/oeis-a288250), since an undirected simple cycle determines its order up to reversal and cyclic shift.

| n | Maximum doubled area | Number of classes |
|---:|---:|---:|
| 22 | 778 | 16 |
| 23 | 860 | 3 |
| 24 | 945 | 3 |
| 25 | 1034 | 6 |
| 26 | 1127 | 19 |
| 27 | 1224 | 36 |
| 28 | 1325 | 61 |
| 29 | 1430 | 83 |

The 227 classes all have square-symmetry orbits of size eight. The conjectured seven-term conjunction is false at 22. The other six counts agree with the conjectured values. Size 29 goes beyond that statement. These are finite results. The computation does not prove an asymptotic formula or supply a Lean certificate.

See the [replay log](replay.log), the [16 representatives at 22](classes22.txt) and the [reproduction driver](reproduce.py). The [formal target](https://github.com/lefttosolve2/open-math-agents/blob/8038069a5cdd8e638ee84430b9197a6748ec6545/statements/oeis-a288250.lean) uses an edge-set bitmask. Every vertex has distinct coordinates and each undirected edge occurs once. The point and edge codes are injective on their respective domains, so the sum of powers of two uniquely records the edge set. Minimizing this encoding or a cyclic vertex list over the same symmetries gives the same partition into classes.

## Provenance

The [2017 contest discussion](https://dxdy.ru/topic113868-60.html) links Tom Sirgedas's searches using two candidate hulls. The [later discussion](https://dxdy.ru/topic113868-90.html) describes how results from multiple searches were combined. The [OEIS entry](https://oeis.org/A288250) lists the counts for 22 through 28 as conjectural.

The main ideas and the correction at 22 have substantial prior history. See [the public Left to Solve notes](https://lefttosolve.com/api/desk/board?problem=oeis-a288250&since=0) by @nixhound. Notes 1113018, 1118802, 1119046 and 1121089 give witnesses, the Pick identity, forced sides and the boundary enumeration. Notes 1120276, 1120892 and 1122316 report the sixteen classes and the exhaustive computation at 22. The sixteen canonical cycles here coincide with those in note 1120892. Note 1122316 also describes the area ceiling and unique initial triangle at 23 through 28. Note 1215188 gives the obstruction to growing both branches of that triangle. The present code reimplements and checks these ideas, then enumerates the full set of completions at each size. No claim about priority is made.

## Reproduction

Use Python 3.9 or newer with assertions enabled. Full enumeration needs a C99 compiler supporting __builtin_ctz, such as GCC or Clang, with 32-bit unsigned int and 64-bit unsigned long long. Use the following commands from this directory.

    python3 reproduce.py --witnesses
    python3 reproduce.py 22 --cc clang
    python3 reproduce.py --cc clang --jobs 4

The first command verifies the representative files alone. It checks their areas, validity, canonical forms and distinctness. This gives lower bounds only. The second runs the entire disproof at 22. The third regenerates every starting configuration and enumerates all sizes, including 29. Choose the number of jobs according to memory and CPU resources. Each search process uses a candidate table of about 72 MiB. On Windows, Python and the C compiler from a Lean installation can be used with the command

    python reproduce.py --cc leanc --jobs 4

The driver compares the generated starting configurations with rootsN.txt and the complete set of canonical maximizing cycles with classesN.txt. Each classes file has one cycle per row in 1-based coordinates. A roots row uses 0-based coordinates, beginning with n, target doubled area, unused excess, number of fixed edges and number of root triangles, followed by the ordered endpoint pairs of fixed edges and then the ordered triples of root triangles.

## Why the enumeration covers every maximizer

### 1. The deficit in Pick's theorem

Place the vertices in the square from 0 to s = n − 1 and orient the polygon counterclockwise. Let B be the sum over boundary edges of gcd(|dx|,|dy|), so B counts the boundary lattice sites. Write δ = B − n. Let c count occupied corners of the square and E count lattice sites in the open square that lie strictly outside the polygon.

Each side has just one point of contact, a polygon vertex. No edge can be horizontal or vertical. Thus there are 4 − c distinct contacts on the square boundary, and the number of interior lattice sites of the polygon is

    I = (n − 2)² − (B − (4 − c)) − E.

By Pick's theorem its doubled area is

    A = 2I + B − 2 = 2n² − 9n + 14 − (δ + 2E + 2c).

For the target T in the table, the allowed total deficit d = 2n² − 9n + 14 − T is 6 for n = 22 and 5 otherwise. In particular E + c ≤ h = floor(d/2). Only polygons of area A ≥ T need to be examined, since the accompanying cycles attain T.

### 2. Forced edges and a finite list of frames

Let Q = (q,0) be the bottom vertex and W = (w,1) the only vertex at height 1. If they are not adjacent, both neighbors of Q have height at least 2. At height 1 the closed polygon lies in the interval from q/2 to (q+s)/2, apart from the isolated point W. This covers at most floor(s/2) + 2 integer sites of the s − 1 sites in the open square on that row, leaving more than h outside. Hence Q and W are adjacent.

Reflect horizontally if necessary so that W is the left endpoint of the section at height 1. The other endpoint lies at or to the left of (q+s)/2. The directed edge is W to Q for a counterclockwise polygon. Every integer u strictly between 0 and s with u < w or 2u > q+s gives a missed site (u,1). It follows that w ≤ h + 1 and q ≥ s − 2(h + 1). Rotating this argument gives the other three forced edges. Both reflected choices are included at each side.

The forced edges occur in the cyclic order of the sides of the square. Indeed the side contacts are extreme points of the convex hull. A simple polygon visits its hull vertices in their cyclic order, since arcs linking alternating points in a convex disk must intersect. The direction of this order agrees with the polygon orientation. Coincident contacts at a corner give consecutive edges, since the bottom edge determined above ends at the bottom-right corner if Q is that corner, and the right-side edge then starts there. The other corners follow by symmetry. The forced edges are distinct because the opposite strips are disjoint and edges in adjacent strips have incompatible coordinate spans.

The function frame in frames.py enumerates the four side choices in order. It rejects rank conflicts, parallel edges, crossings and a union of missed sites and occupied corners larger than h. A reflection reverses the directed edges to restore the counterclockwise orientation. Sorting the resulting four edges and taking the least key under the eight square symmetries removes only equivalent choices.

Write V for the chosen endpoints, X and Y for the unused coordinate sets, and F = X × Y. Every other vertex belongs to F. Compute the convex hull K of V ∪ F, using just the four extreme corners of F for the latter set. A lattice site in the open square outside K costs two units of deficit. A site on its boundary outside V ∪ F costs at least one, since it cannot be strictly inside the polygon or be a vertex. It must be an extra boundary lattice site or an exterior site. Sites already charged as misses are skipped.

| n | Compatible choices | Symmetry classes | Survive hull test | Root choices |
|---|---:|---:|---:|---:|
| 22 | 4852 | 625 | 110 | 11 |
| Each of 23–29 | 1180 | 157 | 55 | 1 |

### 3. Replacing an unknown path by triangles

Join the end of each forced edge to the start of the next when they differ. Call these joins gap chords, directed U to V. For every surviving frame, the code explicitly verifies det(V−U, P−U) > 0 for every P in F and every gap chord. Let A₀ be the directed shoelace sum of the forced edges and the gap chords.

A nonempty path replacing a chord has all intermediate vertices strictly on its left. Thus the chord followed by the reversed path bounds a simple polygon of positive area. Its doubled area is exactly the drop in the shoelace sum caused by the replacement. By the polygon triangulation theorem, a path with k intermediate vertices contributes k triangles, all with positive integer doubled areas. The equalities here follow from sums over directed edges, so different gaps need no additional assumption about additivity of geometric regions.

Every completion uses exactly |X| intermediate vertices. Therefore the sum over all its triangles of doubled area minus one is at most

    A₀ − |X| − T.

For each gap the code tries the chord itself if its slope is available, or every possible first triangle UVW on the chord within the remaining excess. Choosing W removes its two ranks and consumes det(V−U,W−U) − 1 units. At least one gap must be nonempty. This gives the final column of the preceding table. Every surviving choice has just one nonempty gap. At 22 ten choices leave zero excess and one leaves one. At all larger sizes the unique choice leaves zero. The driver checks that the fixed edges and single gap chord strictly support all nonincident anchors and free sites on their left. Hence triangulation diagonals in this one gap cannot intersect the fixed exterior edges away from common endpoints.

### 4. Finishing the search

Each active edge AB has a known triangle on its right. An edge either becomes a polygon edge, with a fresh unoriented slope, or splits into AC and CB by adding the next triangle on its left. The new vertex C must use free x and y ranks. Its doubled triangle area D is either 1 or, when the remaining excess is one, 2. The point table in search.c solves

    (Bx−Ax)(Cy−Ay) = D + (By−Ay)(Cx−Ax).

Since Bx differs from Ax, there is at most one Cy for each proposed Cx and D. The code checks divisibility exactly, then range and rank availability. A split removes the two ranks and consumes D − 1. The two new segments must avoid other active and final edges with disjoint endpoints. These are necessary tests for a triangulation of a simple polygon.

Two reductions preserve at least one triangulation of every wanted polygon.

* Among all triangulations of the gap of a given polygon, choose one minimizing the sum of squared lengths of its interior diagonals. When the two triangles incident to an old diagonal form a strictly convex quadrilateral, exchanging that diagonal for a strictly shorter one is impossible in this choice. The two apices already straddle the old diagonal, so the remaining convexity test is whether the old endpoints strictly straddle the line joining the apices. Equal lengths are allowed.
* For 23 through 29 the root vertices are A = (n−3,1), B = (n−2,2), C = (n−4,3). Both AC and CB cannot split. The program checks every pair of possible apices P and Q of triangles with doubled area one on those two edges, over a superset of the free sites and with distinct ranks. Segments AP and QB always intersect. The reflection (x,y) ↦ (s−y,s−x) interchanges A and B and fixes C, preserving the entire frame up to orientation. Hence one may keep CB as a polygon edge. The check at 22 does not use this reduction.

Every triangulation can be read recursively by taking the triangle on a specified boundary chord and repeating in the two resulting subpolygons. Thus stack order only determines which branch is processed first. For parallel runs at sizes above 22, the total of fixed and active edges increases by one at a split and stays constant at a finalization. Every successful search path passes from 14 to 15 exactly once. Identical deterministic prefix traversals assign these splits to workers by index modulo the worker count.

At termination all coordinate ranks must have been used, with no active edges. The C code rechecks the area, slopes and intersections. The independent Python routine decode checks the full vertex cycle, both coordinate permutations, the shoelace sum, the primitive slope vectors and the closed segment tests. Since no two polygon edges are parallel, the two determinant straddling tests exactly characterize intersection of disjoint-endpoint edges. The lexicographically least cycle over the eight images and both traversal directions gives a unique class representative after rotating to the least vertex. Comparing all output classes at the greatest area with the supplied lists completes the finite calculation.

Allowing arbitrary Euclidean congruences in the OEIS wording would give the same answer here. Every surviving frame has more than two vertices still to insert after its root triangle, and at most one unit of excess left. Hence some triangle in the completed triangulation has doubled area one. Two edges of that triangle form a basis of the integer lattice. Any isometry carrying the vertices to lattice vertices sends those two edge vectors to integer vectors, so its orthogonal linear part has integer entries. Such a matrix is a signed coordinate permutation. The common bounding square then determines the translation, giving precisely a square symmetry.

All search geometry uses integer arithmetic. Coordinates are between 0 and 28, so absolute triangle determinants are bounded by 1568, determinant products by 1568² and individual squared lengths by 1568. These values and the shoelace sums fit signed 32-bit integers. Point indices use 5 bits per coordinate, rank masks use unsigned 32-bit words and search node counts use 64-bit unsigned words.
