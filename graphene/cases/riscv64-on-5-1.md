# matrix.test · 1–70

[Back to the test item](../riscv64-commands-and-output.md#on-5)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/libexec/installed-tests/graphene-1.0/matrix
```

70 passed.

| Case | Result |
|---|---|
| <code>init_identity() to set an identity matrix</code> | PASS |
| <code>init_from_float() with an identity matrix to preserve the identity</code> | PASS |
| <code>init_from_vec4() with an identity matrix to preserve the identity</code> | PASS |
| <code>m.xx to be 1 on an identity matrix</code> | PASS |
| <code>m.yy to be 1 on an identity matrix</code> | PASS |
| <code>m.zz to be 1 on an identity matrix</code> | PASS |
| <code>m.ww to be 1 on an identity matrix</code> | PASS |
| <code>identity matrix to be all zeros except on the diagonal</code> | PASS |
| <code>transforming an identity matrix stops it from being an identity</code> | PASS |
| <code>a matrix to be equal to itself</code> | PASS |
| <code>a matrix not to be equal to NULL</code> | PASS |
| <code>NULL not to be equal to a matrix</code> | PASS |
| <code>two identity matrices to be equal (fast version)</code> | PASS |
| <code>two identity matrices to be equal (full version)</code> | PASS |
| <code>scale(0.001) not to be equal to scale(0.002)</code> | PASS |
| <code>scale(0.001) to be within 0.01 of scale(0.002)</code> | PASS |
| <code>scaling an identity and initializing a scale to result in the same matrix</code> | PASS |
| <code>scale factor on the X axis to be the same</code> | PASS |
| <code>scale factor on the Y axis to be the same</code> | PASS |
| <code>scale factor on the Z axis to be the same</code> | PASS |
| <code>rotating an identity and initializing a rotation to result in the same matrix</code> | PASS |
| <code>rotations to be cumulative</code> | PASS |
| <code>rotating with an euler angle to be equal to angle/axis</code> | PASS |
| <code>rotating with a quaternion to be equal to angle/axis</code> | PASS |
| <code>translating an identity and initializing a translation to result in the same matrix</code> | PASS |
| <code>scale factors of 1 to be neutral</code> | PASS |
| <code>rotation angle of 0 to be neutral</code> | PASS |
| <code>translation by the null vector to be neutral</code> | PASS |
| <code>eye: (0, 0, 0), center: (0, 0, -1), up: (0, 1, 0) to be an identity</code> | PASS |
| <code>eye: (0, 0, 1), center: (0, 0, 0), up: (0, 1, 0) to be a translation</code> | PASS |
| <code>eye: (0, 0, 0), center: (1, 0, -1), up: (0, 1, 0) to be a rotation</code> | PASS |
| <code>eye: (0, 0, 0), center: (0, 1, -1), up: (0, 1, 0) to be a rotation</code> | PASS |
| <code>inverting an identity to return an identity</code> | PASS |
| <code>inverting a scale to return an identity</code> | PASS |
| <code>inverting a rotation to return an identity</code> | PASS |
| <code>inverting a translation to return an identity</code> | PASS |
| <code>translate(100, 100, 100) is not a 2D transform</code> | PASS |
| <code>lerp(identity, translate(100, 100, 100), 0.0) = identity</code> | PASS |
| <code>lerp(identity, translate(100, 100, 100), 1.0) = translate(100, 100, 100)</code> | PASS |
| <code>lerp(identity, translate(100, 100, 100), 0.5) = translate(50, 50, 50)</code> | PASS |
| <code>lerp(perspective(200), perspective(800), 0.0) = perspective(200)</code> | PASS |
| <code>lerp(perspective(200), perspective(800), 1.0) = perspective(800)</code> | PASS |
| <code>lerp(perspective(200), perspective(800), 0.5) = perspective(400)</code> | PASS |
| <code>using the first operand as the result to be valid</code> | PASS |
| <code>using the second operand as the result to be valid</code> | PASS |
| <code>using the same operands as the result to be valid</code> | PASS |
| <code>2D matrices only change specific fields</code> | PASS |
| <code>a 2D identity matrix to be a 2D matrix</code> | PASS |
| <code>a 2D identity matrix to be an identity matrix</code> | PASS |
| <code>A matrix initialized by init_from_2d() to be a 2D matrix</code> | PASS |
| <code>Not all 2D matrices to be identity matrices</code> | PASS |
| <code>scale(2, 2) translate(0.5, 0.5) to be a 2D transformation</code> | PASS |
| <code>scale(2, 2) translate(0.5, 0.5) to be [ 2 0 &#124; 0 2 &#124; .5 .5 ]</code> | PASS |
| <code>xx to be scale.x</code> | PASS |
| <code>yy to be scale.y</code> | PASS |
| <code>x0 to be translate.x</code> | PASS |
| <code>y0 to be translate.y</code> | PASS |
| <code>translate(50, 50), rotate(45deg), translate(-50,-50) to be a 2D transformation</code> | PASS |
| <code>perspective(500), rotateY(50deg) to not be a 2D transformation</code> | PASS |
| <code>roundtrip between init_from_2d and to_2d to result in the same matrix</code> | PASS |
| <code>translating on the X and Y axis is a 2D transform</code> | PASS |
| <code>lerp(identity, translate(100, 100), 0.0) = identity</code> | PASS |
| <code>lerp(identity, translate(100, 100), 1.0) = translate(100, 100)</code> | PASS |
| <code>lerp(identity, translate(100, 100), 0.5) = translate(50, 50)</code> | PASS |
| <code>identity to not transform the bounds</code> | PASS |
| <code>translate(100, 100, 0) to transform the origin of the bounds</code> | PASS |
| <code>translate(100, 100, 0) to not transform the size of the bounds</code> | PASS |
| <code>mat(translation) × point(zero) = point(translation)</code> | PASS |
| <code>mat(translation) × point3d(zero) = point3d(translation)</code> | PASS |
| <code>mat(translation) × vec3(zero) = vec3(zero)</code> | PASS |
