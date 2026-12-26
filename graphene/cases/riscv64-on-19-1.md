# vec4.test · 1–63

[Back to the test item](../riscv64-commands-and-output.md#on-19)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/libexec/installed-tests/graphene-1.0/vec4
```

63 passed.

| Case | Result |
|---|---|
| <code>zero() vec4 to not be null</code> | PASS |
| <code>zero() to return the same pointer</code> | PASS |
| <code>zero().x to be 0</code> | PASS |
| <code>zero().y to be 0</code> | PASS |
| <code>zero().z to be 0</code> | PASS |
| <code>zero().w to be 0</code> | PASS |
| <code>length(zero()) to be 0</code> | PASS |
| <code>one() to not return null</code> | PASS |
| <code>one() to return the same pointer</code> | PASS |
| <code>one().x to be 1</code> | PASS |
| <code>one().y to be 1</code> | PASS |
| <code>one().z to be 1</code> | PASS |
| <code>one().w to be 1</code> | PASS |
| <code>x_axis() to not return null</code> | PASS |
| <code>x_axis() to return the same pointer</code> | PASS |
| <code>x_axis().x to be 1</code> | PASS |
| <code>y_axis() to not return null</code> | PASS |
| <code>y_axis() to return the same pointer</code> | PASS |
| <code>y_axis().y to be 1</code> | PASS |
| <code>z_axis() to not return null</code> | PASS |
| <code>z_axis() to return the same pointer</code> | PASS |
| <code>z_axis().z to be 1</code> | PASS |
| <code>w_axis() to not return null</code> | PASS |
| <code>w_axis() to return the same pointer</code> | PASS |
| <code>w_axis().w to be 1</code> | PASS |
| <code>init() to initialize x component</code> | PASS |
| <code>init() to initialize y component</code> | PASS |
| <code>init() to initialize z component</code> | PASS |
| <code>init() to initialize w component</code> | PASS |
| <code>init_from_vec4() to initialize x component</code> | PASS |
| <code>init_from_vec4() to initialize y component</code> | PASS |
| <code>init_from_vec4() to initialize z component</code> | PASS |
| <code>init_from_vec4() to initialize w component</code> | PASS |
| <code>init_from_vec3() to initialize x component</code> | PASS |
| <code>init_from_vec3() to initialize y component</code> | PASS |
| <code>init_from_vec3() to initialize z component</code> | PASS |
| <code>init_from_vec3() to initialize w component</code> | PASS |
| <code>init_from_vec2() to initialize x component</code> | PASS |
| <code>init_from_vec2() to initialize y component</code> | PASS |
| <code>init_from_vec2() to initialize z component</code> | PASS |
| <code>init_from_vec4() to initialize w component</code> | PASS |
| <code>init_from_float() to initialize x component</code> | PASS |
| <code>init_from_float() to initialize y component</code> | PASS |
| <code>init_from_float() to initialize z component</code> | PASS |
| <code>init_from_float() to initialize w component</code> | PASS |
| <code>roundtrip between init_from_float() and to_float()</code> | PASS |
| <code>add() to subtract each component</code> | PASS |
| <code>sub() to subtract each component</code> | PASS |
| <code>mul() to multiply each component</code> | PASS |
| <code>divide() to divide each component</code> | PASS |
| <code>dot() to compute the dot product of all component</code> | PASS |
| <code>scale() to scale every component</code> | PASS |
| <code>negate() to flip the sign on every component</code> | PASS |
| <code>length() to be the square distance on all components</code> | PASS |
| <code>normalize() to scale components with the inverse of the length</code> | PASS |
| <code>min() to return the minimum value in each channel</code> | PASS |
| <code>max() to return the maximum value in each channel</code> | PASS |
| <code>get_xy() to return the first two channels of a vec4</code> | PASS |
| <code>get_xyz() to return the first three channels of a vec4</code> | PASS |
| <code>a vector to be equal to itself</code> | PASS |
| <code>a vector not to be equal to null</code> | PASS |
| <code>null not to be equal to a vector</code> | PASS |
| <code>two different vectors to not be equal</code> | PASS |
