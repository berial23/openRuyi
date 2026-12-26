# box.test · 1–65

[Back to the test item](../riscv64-commands-and-output.md#on-1)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/libexec/installed-tests/graphene-1.0/box
```

65 passed.

| Case | Result |
|---|---|
| <code>init() does not return null</code> | PASS |
| <code>get_min() to be zero</code> | PASS |
| <code>get_max() to be one</code> | PASS |
| <code>init(null, null) to be zero-sized</code> | PASS |
| <code>init_from_vec3(zero, one).min() maps to point3d(zero)</code> | PASS |
| <code>init_from_vec3(zero, one).max() maps to point3d(one)</code> | PASS |
| <code>init_from_vec3(null, null) is equal to box(zero)</code> | PASS |
| <code>init_from_points() does not return null</code> | PASS |
| <code>init_from_points().min() is (0, 0, 0)</code> | PASS |
| <code>init_from_points().max() is (2, 2, 2)</code> | PASS |
| <code>init_from_points() with one point sets min() to the same point</code> | PASS |
| <code>init_from_points() with one point sets max() to the same point</code> | PASS |
| <code>init_from_points() with no points is an empty box</code> | PASS |
| <code>init_from_vectors().min() is (0, 0, 0)</code> | PASS |
| <code>init_from_vectors().max() is (2, 2, 2)</code> | PASS |
| <code>init_from_vectors() with one point sets min() to the same point</code> | PASS |
| <code>init_from_vectors() with one point sets max() to the same point</code> | PASS |
| <code>init_from_vectors() with no points is an empty box</code> | PASS |
| <code>box(zero) to have a size of zero</code> | PASS |
| <code>box(zero) to have a width of zero</code> | PASS |
| <code>box(1) to have a width of 1</code> | PASS |
| <code>box(1, -1) to have a depth of 2</code> | PASS |
| <code>box(zero).center() to be in (0, 0, 0)</code> | PASS |
| <code>box(1).center() to be in (0.5, 0.5, 0.5)</code> | PASS |
| <code>box(1, -1).center() to be in (0, 0, 0)</code> | PASS |
| <code>box(-1).center() to be in (-0.5, -0.5, -0.5)</code> | PASS |
| <code>box(empty).center() to be in (0, 0, 0)</code> | PASS |
| <code>equal(null, null) to be true</code> | PASS |
| <code>equal(null, box) to be false</code> | PASS |
| <code>equal(box, null) to be false</code> | PASS |
| <code>equal(box, box) to be true</code> | PASS |
| <code>union(zero, zero) to be equal to zero</code> | PASS |
| <code>union(zero, one) to be equal to one</code> | PASS |
| <code>union(-1, 1) to be equal to (-1, 1)</code> | PASS |
| <code>intersection(empty, zero) to be empty</code> | PASS |
| <code>intersection((-1, 1), (1, 1)) to be (1, 1)</code> | PASS |
| <code>intersection(inf, (1, 1)) to be (1, 1)</code> | PASS |
| <code>horizontally separated boxes don't intersect</code> | PASS |
| <code>vertically separated boxes don't intersect</code> | PASS |
| <code>depth separated boxes don't intersect</code> | PASS |
| <code>initial size to be zero</code> | PASS |
| <code>expand(zero) does not expand</code> | PASS |
| <code>expand(1) expands to 1</code> | PASS |
| <code>expand(-1) expands to 2</code> | PASS |
| <code>initial size to be zero</code> | PASS |
| <code>expand(zero) does not expand</code> | PASS |
| <code>expand(1) expands to 1</code> | PASS |
| <code>expand(-1) expands to 2</code> | PASS |
| <code>initial size to be zero</code> | PASS |
| <code>expand(zero) does not expand</code> | PASS |
| <code>expand(1) expands to 2</code> | PASS |
| <code>box to contain its center</code> | PASS |
| <code>box to contain its vertices [0]</code> | PASS |
| <code>box to contain its vertices [1]</code> | PASS |
| <code>box to contain its vertices [2]</code> | PASS |
| <code>box to contain its vertices [3]</code> | PASS |
| <code>box to contain its vertices [4]</code> | PASS |
| <code>box to contain its vertices [5]</code> | PASS |
| <code>box to contain its vertices [6]</code> | PASS |
| <code>box to contain its vertices [7]</code> | PASS |
| <code>box to not contain a point outside its volume</code> | PASS |
| <code>box(1) to not contain box(-1)</code> | PASS |
| <code>box(-1, 1) to contain box(1)</code> | PASS |
| <code>infinite box to contain any box</code> | PASS |
| <code>empty box to not contain any box</code> | PASS |
