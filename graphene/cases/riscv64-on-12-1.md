# rect.test · 1–69

[Back to the test item](../riscv64-commands-and-output.md#on-12)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/libexec/installed-tests/graphene-1.0/rect
```

69 passed.

| Case | Result |
|---|---|
| <code>init to initialize the origin</code> | PASS |
| <code>init to initialize the size</code> | PASS |
| <code>initializing from a rectangle creates an equivalent rectangle</code> | PASS |
| <code>GRAPHENE_RECT_INIT_ZERO initializes a degenerate rectangle</code> | PASS |
| <code>normalizing(10, 10, -10, -10) will put the origin in (0, 0)</code> | PASS |
| <code>normalizing(10, 10, -10, -10) will make the width positive</code> | PASS |
| <code>normalizing(10, 10, -10, -10) will make the height positive</code> | PASS |
| <code>equality to operate on normalized rectangles</code> | PASS |
| <code>a rectangle to be equal it itself</code> | PASS |
| <code>a rectangle to not be equal to null</code> | PASS |
| <code>null to not be equal to a rectangle</code> | PASS |
| <code>two rectangles with different values to not be equal</code> | PASS |
| <code>a rectangle to contain its top left corner</code> | PASS |
| <code>a rectangle to contain its top right corner</code> | PASS |
| <code>a rectangle to contain its bottom right corner</code> | PASS |
| <code>a rectangle to contain its bottom left corner</code> | PASS |
| <code>a rectangle to contain its center</code> | PASS |
| <code>a rectangle to not contain a point outside its boundaries</code> | PASS |
| <code>a rectangle to not contain a point outside its boundaries (right)</code> | PASS |
| <code>a rectangle to not contain a point outside its boundaries (below)</code> | PASS |
| <code>a rectangle to not contain a point outside its boundaries (left)</code> | PASS |
| <code>a rectangle to not contain a point outside its boundaries (above)</code> | PASS |
| <code>a rectangle to contain itself</code> | PASS |
| <code>the smaller rectangle to not contain the larger one</code> | PASS |
| <code>the larger rectangle to contain the smaller one</code> | PASS |
| <code>intersection between (0, 0, 10, 10) and (5, 5, 15, 15) not be empty</code> | PASS |
| <code>origin of intersection to be at (5, 5)</code> | PASS |
| <code>size of intersection to be (5, 5)</code> | PASS |
| <code>intersection between (5, 5, 5, 5) and (11, 11, 2, 2) to be empty</code> | PASS |
| <code>empty intersection to be a degenerate rectangle</code> | PASS |
| <code>union to take the minimum normalize origin</code> | PASS |
| <code>union to take the maximum normalized size</code> | PASS |
| <code>union rectangle to contain original rectangle A</code> | PASS |
| <code>union rectangle to contain original rectangle B</code> | PASS |
| <code>area to be width × height</code> | PASS |
| <code>offset to move the origin</code> | PASS |
| <code>offset to keep the size</code> | PASS |
| <code>inset(2, 2) to move the origin</code> | PASS |
| <code>inset(2, 2) to shrink the size</code> | PASS |
| <code>inset(2, -2) to move back the origin</code> | PASS |
| <code>inset(2, -2) to shrink the width</code> | PASS |
| <code>inset(2, -2) to expand the height</code> | PASS |
| <code>round() area is larger than or equal to the original rectangle's area</code> | PASS |
| <code>round() may not contain the original rectangle</code> | PASS |
| <code>round_to_pixel() may not contain the original rectangle</code> | PASS |
| <code>rounding is stable</code> | PASS |
| <code>round_extents()'s result to contain top-left corner of the original rectangle</code> | PASS |
| <code>round_extents()'s result to contain top-right corner of the original rectangle</code> | PASS |
| <code>round_extents()'s result to contain bottom-left corner of the original rectangle</code> | PASS |
| <code>round_extents()'s result to contain bottom-right corner of the original rectangle</code> | PASS |
| <code>round_extents()'s result to contain the original rectangle</code> | PASS |
| <code>round_extents()'s rounding to be stable</code> | PASS |
| <code>expanding behind the origin changes the origin</code> | PASS |
| <code>expanding behind the origin does not change the size</code> | PASS |
| <code>expanded rectangle contains original rectangle</code> | PASS |
| <code>expanding after the anti-origin does not change the origin</code> | PASS |
| <code>expanding after the anti-origin changes the size</code> | PASS |
| <code>expanded rectangle contains original rectangle</code> | PASS |
| <code>expanding half in/half out does not change the origin</code> | PASS |
| <code>expanding horizontally inside the rectangle to not change width</code> | PASS |
| <code>expanding vertically outside the rectangle to change the height</code> | PASS |
| <code>expanded rectangle contains original rectangle</code> | PASS |
| <code>lerp(0) to produce the initial rectangle</code> | PASS |
| <code>lerp(1) to produce the final rectangle</code> | PASS |
| <code>lerp(0.25) to produce the expect rectangle</code> | PASS |
| <code>Scaling by 1 does not change the rectangle</code> | PASS |
| <code>Scaling by (2, 5) preserves the origin sign but changes the size sign</code> | PASS |
| <code>Scaling by a fraction moves the origin and reduces the size</code> | PASS |
| <code>Scaling by (0, -10) moves the origin in (0, 0) and flips the negative sign of the size</code> | PASS |
