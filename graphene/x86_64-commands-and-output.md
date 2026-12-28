# graphene · x86_64 · Record some test commands, actual outputs and results

`build-tests` · Enabling `tests` adds 18 Graphene targets and 3 targets from the bundled `mutest` to `%check`.

| Arch | `%bcond tests` | `%check` targets | Added | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 1 | – | 1 | 0 | 0 |
| x86_64 | 1 (on) | 22 | 21 | 22 | 0 | 0 |
| riscv64 | 0 (off) | 1 | – | 1 | 0 | 0 |
| riscv64 | 1 (on) | 22 | 21 | 22 | 0 | 0 |

<details>
<summary>Commands and results of build-tests</summary>

```text
Tests OFF
+ /usr/bin/meson test -C x86_64-openruyi-linux -j4 --print-errorlogs
1/1 graphene:introspection.py OK              0.07s   1 subtests passed
Ok:                1
Fail:              0

Tests ON
+ /usr/bin/meson test -C x86_64-openruyi-linux -j4 --print-errorlogs
 1/22 mutest:general            OK              0.01s
 2/22 mutest:hooks              OK              0.01s
 3/22 mutest:types              OK              0.01s
 4/22 graphene:box              OK              0.02s   65 subtests passed
 5/22 graphene:euler            OK              0.02s   10 subtests passed
 6/22 graphene:frustum          OK              0.01s   21 subtests passed
 7/22 graphene:matrix           OK              0.01s   70 subtests passed
 8/22 graphene:plane            OK              0.02s   13 subtests passed
 9/22 graphene:point            OK              0.02s   24 subtests passed
10/22 graphene:point3d          OK              0.01s   36 subtests passed
11/22 graphene:quad             OK              0.02s   12 subtests passed
12/22 graphene:quaternion       OK              0.02s   24 subtests passed
13/22 graphene:ray              OK              0.02s   26 subtests passed
14/22 graphene:rect             OK              0.01s   69 subtests passed
15/22 graphene:simd             OK              0.02s   35 subtests passed
16/22 graphene:size             OK              0.02s   17 subtests passed
17/22 graphene:sphere           OK              0.02s   17 subtests passed
18/22 graphene:triangle         OK              0.02s   56 subtests passed
19/22 graphene:vec2             OK              0.02s   37 subtests passed
20/22 graphene:vec3             OK              0.01s   51 subtests passed
21/22 graphene:vec4             OK              0.01s   63 subtests passed
22/22 graphene:introspection.py OK              0.11s   1 subtests passed
Ok:                22
Fail:              0
```

</details>

**Installed tests** · With `-Dinstalled_tests=true`, `graphene-devel` includes 18 geometry tests and `introspection.py`.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 19 | 647 | 647 | 0 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 19 | 640 | 640 | 0 | 0 |

All 19 entries passed on both architectures. `frustum.test` ran 21 cases on x86_64 and 14 on riscv64.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "MUTEST_OUTPUT": "tap"
  }
}
```

</details>

<a id="on-1"></a>

## 1. box.test · 65 passed

Check 3D bounding boxes.

```sh
/usr/libexec/installed-tests/graphene-1.0/box
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_box_t
# initializes min/max points
ok 1 - init() does not return null
ok 2 - get_min() to be zero
ok 3 - get_max() to be one
ok 4 - init(null, null) to be zero-sized
ok 5 - init_from_vec3(zero, one).min() maps to point3d(zero)
ok 6 - init_from_vec3(zero, one).max() maps to point3d(one)
ok 7 - init_from_vec3(null, null) is equal to box(zero)
# initializes from points
ok 8 - init_from_points() does not return null
ok 9 - init_from_points().min() is (0, 0, 0)
ok 10 - init_from_points().max() is (2, 2, 2)
ok 11 - init_from_points() with one point sets min() to the same point
ok 12 - init_from_points() with one point sets max() to the same point
ok 13 - init_from_points() with no points is an empty box
# initializes from vectors
ok 14 - init_from_vectors().min() is (0, 0, 0)
ok 15 - init_from_vectors().max() is (2, 2, 2)
ok 16 - init_from_vectors() with one point sets min() to the same point
ok 17 - init_from_vectors() with one point sets max() to the same point
ok 18 - init_from_vectors() with no points is an empty box
# has the correct sizes
ok 19 - box(zero) to have a size of zero
ok 20 - box(zero) to have a width of zero
ok 21 - box(1) to have a width of 1
ok 22 - box(1, -1) to have a depth of 2
# has the correct center point
ok 23 - box(zero).center() to be in (0, 0, 0)
ok 24 - box(1).center() to be in (0.5, 0.5, 0.5)
ok 25 - box(1, -1).center() to be in (0, 0, 0)
ok 26 - box(-1).center() to be in (-0.5, -0.5, -0.5)
ok 27 - box(empty).center() to be in (0, 0, 0)
# has equality
ok 28 - equal(null, null) to be true
ok 29 - equal(null, box) to be false
ok 30 - equal(box, null) to be false
ok 31 - equal(box, box) to be true
# computes unions
ok 32 - union(zero, zero) to be equal to zero
ok 33 - union(zero, one) to be equal to one
ok 34 - union(-1, 1) to be equal to (-1, 1)
# computes intersections
ok 35 - intersection(empty, zero) to be empty
ok 36 - intersection((-1, 1), (1, 1)) to be (1, 1)
ok 37 - intersection(inf, (1, 1)) to be (1, 1)
ok 38 - horizontally separated boxes don't intersect
ok 39 - vertically separated boxes don't intersect
ok 40 - depth separated boxes don't intersect
# expands by point
ok 41 - initial size to be zero
ok 42 - expand(zero) does not expand
ok 43 - expand(1) expands to 1
ok 44 - expand(-1) expands to 2
# expands by vector
ok 45 - initial size to be zero
ok 46 - expand(zero) does not expand
ok 47 - expand(1) expands to 1
ok 48 - expand(-1) expands to 2
# expands by scalar
ok 49 - initial size to be zero
ok 50 - expand(zero) does not expand
ok 51 - expand(1) expands to 2
# contains point
ok 52 - box to contain its center
ok 53 - box to contain its vertices [0]
ok 54 - box to contain its vertices [1]
ok 55 - box to contain its vertices [2]
ok 56 - box to contain its vertices [3]
ok 57 - box to contain its vertices [4]
ok 58 - box to contain its vertices [5]
ok 59 - box to contain its vertices [6]
ok 60 - box to contain its vertices [7]
ok 61 - box to not contain a point outside its volume
# contains box
ok 62 - box(1) to not contain box(-1)
ok 63 - box(-1, 1) to contain box(1)
ok 64 - infinite box to contain any box
ok 65 - empty box to not contain any box
1..65
```

</details>

| Case | Result |
|---|---|
| `init() does not return null` | PASS |
| `get_min() to be zero` | PASS |
| `get_max() to be one` | PASS |
| `init(null, null) to be zero-sized` | PASS |
| `init_from_vec3(zero, one).min() maps to point3d(zero)` | PASS |
| `init_from_vec3(zero, one).max() maps to point3d(one)` | PASS |
| `init_from_vec3(null, null) is equal to box(zero)` | PASS |
| `init_from_points() does not return null` | PASS |
| `init_from_points().min() is (0, 0, 0)` | PASS |
| `init_from_points().max() is (2, 2, 2)` | PASS |
| `init_from_points() with one point sets min() to the same point` | PASS |
| `init_from_points() with one point sets max() to the same point` | PASS |
| `init_from_points() with no points is an empty box` | PASS |
| `init_from_vectors().min() is (0, 0, 0)` | PASS |
| `init_from_vectors().max() is (2, 2, 2)` | PASS |
| `init_from_vectors() with one point sets min() to the same point` | PASS |
| `init_from_vectors() with one point sets max() to the same point` | PASS |
| `init_from_vectors() with no points is an empty box` | PASS |
| `box(zero) to have a size of zero` | PASS |
| `box(zero) to have a width of zero` | PASS |
| `box(1) to have a width of 1` | PASS |
| `box(1, -1) to have a depth of 2` | PASS |
| `box(zero).center() to be in (0, 0, 0)` | PASS |
| `box(1).center() to be in (0.5, 0.5, 0.5)` | PASS |
| `box(1, -1).center() to be in (0, 0, 0)` | PASS |
| `box(-1).center() to be in (-0.5, -0.5, -0.5)` | PASS |
| `box(empty).center() to be in (0, 0, 0)` | PASS |
| `equal(null, null) to be true` | PASS |
| `equal(null, box) to be false` | PASS |
| `equal(box, null) to be false` | PASS |
| `equal(box, box) to be true` | PASS |
| `union(zero, zero) to be equal to zero` | PASS |
| `union(zero, one) to be equal to one` | PASS |
| `union(-1, 1) to be equal to (-1, 1)` | PASS |
| `intersection(empty, zero) to be empty` | PASS |
| `intersection((-1, 1), (1, 1)) to be (1, 1)` | PASS |
| `intersection(inf, (1, 1)) to be (1, 1)` | PASS |
| `horizontally separated boxes don't intersect` | PASS |
| `vertically separated boxes don't intersect` | PASS |
| `depth separated boxes don't intersect` | PASS |
| `initial size to be zero` | PASS |
| `expand(zero) does not expand` | PASS |
| `expand(1) expands to 1` | PASS |
| `expand(-1) expands to 2` | PASS |
| `initial size to be zero` | PASS |
| `expand(zero) does not expand` | PASS |
| `expand(1) expands to 1` | PASS |
| `expand(-1) expands to 2` | PASS |
| `initial size to be zero` | PASS |
| `expand(zero) does not expand` | PASS |
| `expand(1) expands to 2` | PASS |
| `box to contain its center` | PASS |
| `box to contain its vertices [0]` | PASS |
| `box to contain its vertices [1]` | PASS |
| `box to contain its vertices [2]` | PASS |
| `box to contain its vertices [3]` | PASS |
| `box to contain its vertices [4]` | PASS |
| `box to contain its vertices [5]` | PASS |
| `box to contain its vertices [6]` | PASS |
| `box to contain its vertices [7]` | PASS |
| `box to not contain a point outside its volume` | PASS |
| `box(1) to not contain box(-1)` | PASS |
| `box(-1, 1) to contain box(1)` | PASS |
| `infinite box to contain any box` | PASS |
| `empty box to not contain any box` | PASS |

<a id="on-2"></a>

## 2. euler.test · 10 passed

Represent rotations with Euler angles.

```sh
/usr/libexec/installed-tests/graphene-1.0/euler
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_euler_t
# initializes all components
ok 1 - graphene_euler_init() to set the x component
ok 2 - graphene_euler_init() to set the y component
ok 3 - graphene_euler_init() to set the z component
ok 4 - graphene_euler_to_vec3() to return a zero vector
# roundtrips between euler angles and quaternions
ok 5 - roundtrip: quaternion → euler → quaternion
ok 6 - roundtrip: quaternion → euler → quaternion
ok 7 - roundtrip: quaternion → euler → quaternion
# roundtrips between euler angles and matrices
ok 8 - roundtrip: matrix → euler → matrix
ok 9 - roundtrip: matrix → euler → matrix
ok 10 - roundtrip: matrix → euler → matrix
1..10
```

</details>

| Case | Result |
|---|---|
| `graphene_euler_init() to set the x component` | PASS |
| `graphene_euler_init() to set the y component` | PASS |
| `graphene_euler_init() to set the z component` | PASS |
| `graphene_euler_to_vec3() to return a zero vector` | PASS |
| `roundtrip: quaternion → euler → quaternion` | PASS |
| `roundtrip: quaternion → euler → quaternion` | PASS |
| `roundtrip: quaternion → euler → quaternion` | PASS |
| `roundtrip: matrix → euler → matrix` | PASS |
| `roundtrip: matrix → euler → matrix` | PASS |
| `roundtrip: matrix → euler → matrix` | PASS |

<a id="on-3"></a>

## 3. frustum.test · 21 passed

Check viewing volumes.

```sh
/usr/libexec/installed-tests/graphene-1.0/frustum
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_frustum_t
# initializes frustums from planes
ok 1 - init to use the given planes
# contains points in an orthographic frustum
ok 2 - (0, 0, 0) to be outside the frustum
ok 3 - (0, 0, -50) to be inside the frustum
ok 4 - (0, 0, -1.001) to be inside the frustum
ok 5 - (-1, -1, -1.001) to be inside the frustum
ok 6 - (-1.1, -1.1, -1.001) to be outside the frustum
ok 7 - (1, 1, -1.001) to be inside the frustum
ok 8 - (1.1, 1.1, -1.001) to be outside the frustum
ok 9 - (0, 0, -100) to be inside the frustum
ok 10 - (-1, -1, -100) to be inside the frustum
ok 11 - (-1.1, -1.1, -100) to be outside the frustum
ok 12 - (1, 1, -100) to be inside the frustum
ok 13 - (1.1, 1.1, -100) to be outside the frustum
ok 14 - (0, 0, -101) to be outside the frustum
# contains points in a frustum matrix
ok 15 - (0, 0, 0) is to be outside the frustum
ok 16 - (0, 0, -50) to be inside the frustum
ok 17 - (0, 0, -1.001) to be inside the frustum
ok 18 - (-1, -1, -1.001) to be inside the frustum
ok 19 - (-1.1, -1.1, -1.001) to be outside the frustum
ok 20 - (1, 1, -1.001) to be inside the frustum
ok 21 - (1.1, 1.1, -1.001) to be outside the frustum
1..21
```

</details>

| Case | Result |
|---|---|
| `init to use the given planes` | PASS |
| `(0, 0, 0) to be outside the frustum` | PASS |
| `(0, 0, -50) to be inside the frustum` | PASS |
| `(0, 0, -1.001) to be inside the frustum` | PASS |
| `(-1, -1, -1.001) to be inside the frustum` | PASS |
| `(-1.1, -1.1, -1.001) to be outside the frustum` | PASS |
| `(1, 1, -1.001) to be inside the frustum` | PASS |
| `(1.1, 1.1, -1.001) to be outside the frustum` | PASS |
| `(0, 0, -100) to be inside the frustum` | PASS |
| `(-1, -1, -100) to be inside the frustum` | PASS |
| `(-1.1, -1.1, -100) to be outside the frustum` | PASS |
| `(1, 1, -100) to be inside the frustum` | PASS |
| `(1.1, 1.1, -100) to be outside the frustum` | PASS |
| `(0, 0, -101) to be outside the frustum` | PASS |
| `(0, 0, 0) is to be outside the frustum` | PASS |
| `(0, 0, -50) to be inside the frustum` | PASS |
| `(0, 0, -1.001) to be inside the frustum` | PASS |
| `(-1, -1, -1.001) to be inside the frustum` | PASS |
| `(-1.1, -1.1, -1.001) to be outside the frustum` | PASS |
| `(1, 1, -1.001) to be inside the frustum` | PASS |
| `(1.1, 1.1, -1.001) to be outside the frustum` | PASS |

<a id="on-4"></a>

## 4. introspection.py.test · 1 passed

Access Graphene via Python introspection.

```sh
/usr/libexec/installed-tests/graphene-1.0/introspection.py
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/lib64/python3.15/site-packages/gi/overrides/__init__.py:159: PyGIDeprecationWarning: GLib.unix_signal_add_full is deprecated; use GLibUnix.signal_add_full instead
  value = getattr(proxy, attr)
..
----------------------------------------------------------------------
Ran 2 tests in 0.164s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=2 errors=0 failures=0>
```

</details>

| Case | Result |
|---|---|
| `<unittest.runner.TextTestResult run=2 errors=0 failures=0>` | PASS |

<a id="on-5"></a>

## 5. matrix.test · 70 passed

Exercise matrix operations and transforms.

```sh
/usr/libexec/installed-tests/graphene-1.0/matrix
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_matrix_t
# can set and check identity
ok 1 - init_identity() to set an identity matrix
ok 2 - init_from_float() with an identity matrix to preserve the identity
ok 3 - init_from_vec4() with an identity matrix to preserve the identity
ok 4 - m.xx to be 1 on an identity matrix
ok 5 - m.yy to be 1 on an identity matrix
ok 6 - m.zz to be 1 on an identity matrix
ok 7 - m.ww to be 1 on an identity matrix
ok 8 - identity matrix to be all zeros except on the diagonal
ok 9 - transforming an identity matrix stops it from being an identity
# can check for equality and near equality
ok 10 - a matrix to be equal to itself
ok 11 - a matrix not to be equal to NULL
ok 12 - NULL not to be equal to a matrix
ok 13 - two identity matrices to be equal (fast version)
ok 14 - two identity matrices to be equal (full version)
ok 15 - scale(0.001) not to be equal to scale(0.002)
ok 16 - scale(0.001) to be within 0.01 of scale(0.002)
# can scale
ok 17 - scaling an identity and initializing a scale to result in the same matrix
ok 18 - scale factor on the X axis to be the same
ok 19 - scale factor on the Y axis to be the same
ok 20 - scale factor on the Z axis to be the same
# can rotate using an axis and an angle
ok 21 - rotating an identity and initializing a rotation to result in the same matrix
ok 22 - rotations to be cumulative
# can rotate using eulers and quaternions
ok 23 - rotating with an euler angle to be equal to angle/axis
ok 24 - rotating with a quaternion to be equal to angle/axis
# can translate
ok 25 - translating an identity and initializing a translation to result in the same matrix
# has a neutral element
ok 26 - scale factors of 1 to be neutral
ok 27 - rotation angle of 0 to be neutral
ok 28 - translation by the null vector to be neutral
# implements look_at
ok 29 - eye: (0, 0, 0), center: (0, 0, -1), up: (0, 1, 0) to be an identity
ok 30 - eye: (0, 0, 1), center: (0, 0, 0), up: (0, 1, 0) to be a translation
ok 31 - eye: (0, 0, 0), center: (1, 0, -1), up: (0, 1, 0) to be a rotation
ok 32 - eye: (0, 0, 0), center: (0, 1, -1), up: (0, 1, 0) to be a rotation
# can invert
ok 33 - inverting an identity to return an identity
ok 34 - inverting a scale to return an identity
ok 35 - inverting a rotation to return an identity
ok 36 - inverting a translation to return an identity
# can interpolate
ok 37 - translate(100, 100, 100) is not a 2D transform
ok 38 - lerp(identity, translate(100, 100, 100), 0.0) = identity
ok 39 - lerp(identity, translate(100, 100, 100), 1.0) = translate(100, 100, 100)
ok 40 - lerp(identity, translate(100, 100, 100), 0.5) = translate(50, 50, 50)
# can interpolate a perspective transformation
ok 41 - lerp(perspective(200), perspective(800), 0.0) = perspective(200)
ok 42 - lerp(perspective(200), perspective(800), 1.0) = perspective(800)
ok 43 - lerp(perspective(200), perspective(800), 0.5) = perspective(400)
# can multiply itself
ok 44 - using the first operand as the result to be valid
ok 45 - using the second operand as the result to be valid
ok 46 - using the same operands as the result to be valid
# can be converted to an affine matrix
ok 47 - 2D matrices only change specific fields
# can set and check 2D identity
ok 48 - a 2D identity matrix to be a 2D matrix
ok 49 - a 2D identity matrix to be an identity matrix
ok 50 - A matrix initialized by init_from_2d() to be a 2D matrix
ok 51 - Not all 2D matrices to be identity matrices
# supports 2D transformations
ok 52 - scale(2, 2) translate(0.5, 0.5) to be a 2D transformation
ok 53 - scale(2, 2) translate(0.5, 0.5) to be [ 2 0 | 0 2 | .5 .5 ]
ok 54 - xx to be scale.x
ok 55 - yy to be scale.y
ok 56 - x0 to be translate.x
ok 57 - y0 to be translate.y
ok 58 - translate(50, 50), rotate(45deg), translate(-50,-50) to be a 2D transformation
ok 59 - perspective(500), rotateY(50deg) to not be a 2D transformation
# supports round-trips with affine matrices
ok 60 - roundtrip between init_from_2d and to_2d to result in the same matrix
# can interpolate 2D transformations
ok 61 - translating on the X and Y axis is a 2D transform
ok 62 - lerp(identity, translate(100, 100), 0.0) = identity
ok 63 - lerp(identity, translate(100, 100), 1.0) = translate(100, 100)
ok 64 - lerp(identity, translate(100, 100), 0.5) = translate(50, 50)
# can transform 2D bounds
ok 65 - identity to not transform the bounds
ok 66 - translate(100, 100, 0) to transform the origin of the bounds
ok 67 - translate(100, 100, 0) to not transform the size of the bounds
# can transform 3D points
ok 68 - mat(translation) × point(zero) = point(translation)
ok 69 - mat(translation) × point3d(zero) = point3d(translation)
ok 70 - mat(translation) × vec3(zero) = vec3(zero)
1..70
```

</details>

| Case | Result |
|---|---|
| `init_identity() to set an identity matrix` | PASS |
| `init_from_float() with an identity matrix to preserve the identity` | PASS |
| `init_from_vec4() with an identity matrix to preserve the identity` | PASS |
| `m.xx to be 1 on an identity matrix` | PASS |
| `m.yy to be 1 on an identity matrix` | PASS |
| `m.zz to be 1 on an identity matrix` | PASS |
| `m.ww to be 1 on an identity matrix` | PASS |
| `identity matrix to be all zeros except on the diagonal` | PASS |
| `transforming an identity matrix stops it from being an identity` | PASS |
| `a matrix to be equal to itself` | PASS |
| `a matrix not to be equal to NULL` | PASS |
| `NULL not to be equal to a matrix` | PASS |
| `two identity matrices to be equal (fast version)` | PASS |
| `two identity matrices to be equal (full version)` | PASS |
| `scale(0.001) not to be equal to scale(0.002)` | PASS |
| `scale(0.001) to be within 0.01 of scale(0.002)` | PASS |
| `scaling an identity and initializing a scale to result in the same matrix` | PASS |
| `scale factor on the X axis to be the same` | PASS |
| `scale factor on the Y axis to be the same` | PASS |
| `scale factor on the Z axis to be the same` | PASS |
| `rotating an identity and initializing a rotation to result in the same matrix` | PASS |
| `rotations to be cumulative` | PASS |
| `rotating with an euler angle to be equal to angle/axis` | PASS |
| `rotating with a quaternion to be equal to angle/axis` | PASS |
| `translating an identity and initializing a translation to result in the same matrix` | PASS |
| `scale factors of 1 to be neutral` | PASS |
| `rotation angle of 0 to be neutral` | PASS |
| `translation by the null vector to be neutral` | PASS |
| `eye: (0, 0, 0), center: (0, 0, -1), up: (0, 1, 0) to be an identity` | PASS |
| `eye: (0, 0, 1), center: (0, 0, 0), up: (0, 1, 0) to be a translation` | PASS |
| `eye: (0, 0, 0), center: (1, 0, -1), up: (0, 1, 0) to be a rotation` | PASS |
| `eye: (0, 0, 0), center: (0, 1, -1), up: (0, 1, 0) to be a rotation` | PASS |
| `inverting an identity to return an identity` | PASS |
| `inverting a scale to return an identity` | PASS |
| `inverting a rotation to return an identity` | PASS |
| `inverting a translation to return an identity` | PASS |
| `translate(100, 100, 100) is not a 2D transform` | PASS |
| `lerp(identity, translate(100, 100, 100), 0.0) = identity` | PASS |
| `lerp(identity, translate(100, 100, 100), 1.0) = translate(100, 100, 100)` | PASS |
| `lerp(identity, translate(100, 100, 100), 0.5) = translate(50, 50, 50)` | PASS |
| `lerp(perspective(200), perspective(800), 0.0) = perspective(200)` | PASS |
| `lerp(perspective(200), perspective(800), 1.0) = perspective(800)` | PASS |
| `lerp(perspective(200), perspective(800), 0.5) = perspective(400)` | PASS |
| `using the first operand as the result to be valid` | PASS |
| `using the second operand as the result to be valid` | PASS |
| `using the same operands as the result to be valid` | PASS |
| `2D matrices only change specific fields` | PASS |
| `a 2D identity matrix to be a 2D matrix` | PASS |
| `a 2D identity matrix to be an identity matrix` | PASS |
| `A matrix initialized by init_from_2d() to be a 2D matrix` | PASS |
| `Not all 2D matrices to be identity matrices` | PASS |
| `scale(2, 2) translate(0.5, 0.5) to be a 2D transformation` | PASS |
| <code>scale(2, 2) translate(0.5, 0.5) to be [ 2 0 &#124; 0 2 &#124; .5 .5 ]</code> | PASS |
| `xx to be scale.x` | PASS |
| `yy to be scale.y` | PASS |
| `x0 to be translate.x` | PASS |
| `y0 to be translate.y` | PASS |
| `translate(50, 50), rotate(45deg), translate(-50,-50) to be a 2D transformation` | PASS |
| `perspective(500), rotateY(50deg) to not be a 2D transformation` | PASS |
| `roundtrip between init_from_2d and to_2d to result in the same matrix` | PASS |
| `translating on the X and Y axis is a 2D transform` | PASS |
| `lerp(identity, translate(100, 100), 0.0) = identity` | PASS |
| `lerp(identity, translate(100, 100), 1.0) = translate(100, 100)` | PASS |
| `lerp(identity, translate(100, 100), 0.5) = translate(50, 50)` | PASS |
| `identity to not transform the bounds` | PASS |
| `translate(100, 100, 0) to transform the origin of the bounds` | PASS |
| `translate(100, 100, 0) to not transform the size of the bounds` | PASS |
| `mat(translation) × point(zero) = point(translation)` | PASS |
| `mat(translation) × point3d(zero) = point3d(translation)` | PASS |
| `mat(translation) × vec3(zero) = vec3(zero)` | PASS |

<a id="on-6"></a>

## 6. plane.test · 13 passed

Represent planes and point distances.

```sh
/usr/libexec/installed-tests/graphene-1.0/plane
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_plane_t
# initializes with a normal and a constant
ok 1 - init to set normal field
ok 2 - init to set constant field
ok 3 - init with null normal defaults to X axis
# initializes with a normal and a point
ok 4 - plane normal is set
ok 5 - plane constant is set
# normalizes
ok 6 - plane normal to be the X axis
ok 7 - length of plane normal to be 1
ok 8 - plane constant to be 1
# handles positive distances
ok 9 - distance(4, 0, 0) to be 3
ok 10 - distance(1, 0, 0) to be 0
ok 11 - distance(4, 0, 0) to be -3 after negating
ok 12 - distance(1, 0, 0) to be 0 after negating
# handles negative distances
ok 13 - distance(4, 0, 0) to be 5
1..13
```

</details>

| Case | Result |
|---|---|
| `init to set normal field` | PASS |
| `init to set constant field` | PASS |
| `init with null normal defaults to X axis` | PASS |
| `plane normal is set` | PASS |
| `plane constant is set` | PASS |
| `plane normal to be the X axis` | PASS |
| `length of plane normal to be 1` | PASS |
| `plane constant to be 1` | PASS |
| `distance(4, 0, 0) to be 3` | PASS |
| `distance(1, 0, 0) to be 0` | PASS |
| `distance(4, 0, 0) to be -3 after negating` | PASS |
| `distance(1, 0, 0) to be 0 after negating` | PASS |
| `distance(4, 0, 0) to be 5` | PASS |

<a id="on-7"></a>

## 7. point.test · 24 passed

Calculate with 2D points.

```sh
/usr/libexec/installed-tests/graphene-1.0/point
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_point_t
# allocates and initializes data
ok 1 - allocation to not fail
ok 2 - init_from_point to copy the source
ok 3 - init to set the X coordinate
ok 4 - init to set the Y coordinate
ok 5 - init from vec2 to set the X coordinate
ok 6 - init from vec2 to set the Y coordinate
# provides a zero point
ok 7 - graphene_point_zero() to not return null
ok 8 - graphene_point_zero() to return the same pointer
ok 9 - graphene_point_zero() to return (0, 0)
# has exact equality
ok 10 - a point to be equal to itself
ok 11 - a point to not be equal to null
ok 12 - null to not be equal to a point
ok 13 - two points initialized to the same coordinates to be equal
ok 14 - two points initialized to different coordinates not to be equal
# has near equality
ok 15 - a point to be near itself
ok 16 - (0.1, 0.1) to be within 0.2 units from (0, 0)
ok 17 - (0.1, 0.1) to not be within 0.001 from (0, 0)
# computes distances
ok 18 - the distance of a point from itself to be zero
ok 19 - the distance between (0, 0) and (1, 1) to be sqrt(2)
ok 20 - the distance between (0, 0) and (1, 1) to be 1 on the X axis
ok 21 - the distance between (0, 0) and (1, 1) to be 1 on the Y axis
# interpolates between values
ok 22 - lerp(0, 1, 0.0) = 0
ok 23 - lerp(0, 1, 0.5) = 0.5
ok 24 - lerp(0, 1, 1.0) = 1
1..24
```

</details>

| Case | Result |
|---|---|
| `allocation to not fail` | PASS |
| `init_from_point to copy the source` | PASS |
| `init to set the X coordinate` | PASS |
| `init to set the Y coordinate` | PASS |
| `init from vec2 to set the X coordinate` | PASS |
| `init from vec2 to set the Y coordinate` | PASS |
| `graphene_point_zero() to not return null` | PASS |
| `graphene_point_zero() to return the same pointer` | PASS |
| `graphene_point_zero() to return (0, 0)` | PASS |
| `a point to be equal to itself` | PASS |
| `a point to not be equal to null` | PASS |
| `null to not be equal to a point` | PASS |
| `two points initialized to the same coordinates to be equal` | PASS |
| `two points initialized to different coordinates not to be equal` | PASS |
| `a point to be near itself` | PASS |
| `(0.1, 0.1) to be within 0.2 units from (0, 0)` | PASS |
| `(0.1, 0.1) to not be within 0.001 from (0, 0)` | PASS |
| `the distance of a point from itself to be zero` | PASS |
| `the distance between (0, 0) and (1, 1) to be sqrt(2)` | PASS |
| `the distance between (0, 0) and (1, 1) to be 1 on the X axis` | PASS |
| `the distance between (0, 0) and (1, 1) to be 1 on the Y axis` | PASS |
| `lerp(0, 1, 0.0) = 0` | PASS |
| `lerp(0, 1, 0.5) = 0.5` | PASS |
| `lerp(0, 1, 1.0) = 1` | PASS |

<a id="on-8"></a>

## 8. point3d.test · 36 passed

Calculate with 3D points.

```sh
/usr/libexec/installed-tests/graphene-1.0/point3d
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_point3d_t
# allocates and initializes data
ok 1 - allocation to not fail
ok 2 - init_from_point to copy the source
ok 3 - init to set the X coordinate
ok 4 - init to set the Y coordinate
ok 5 - init to set the Z coordinate
ok 6 - init from vec3 to set the X coordinate
ok 7 - init from vec3 to set the Y coordinate
ok 8 - init from vec3 to set the Z coordinate
# provides a zero point
ok 9 - graphene_point3d_zero() to not return null
ok 10 - graphene_point3d_zero() to return the same pointer
ok 11 - graphene_point3d_zero() to return (0, 0, 0)
# has exact equality
ok 12 - a point to be equal to itself
ok 13 - a point to not be equal to null
ok 14 - null to not be equal to a point
ok 15 - two points initialized to the same coordinates to be equal
ok 16 - two points initialized to different coordinates not to be equal
# has near equality
ok 17 - a point to be near itself
ok 18 - (0.1, 0.1, 0.1) to be within 0.2 units from (0, 0, 0)
ok 19 - (0.1, 0.1, 0.1) to not be within 0.001 from (0, 0, 0)
# interpolates between values
ok 20 - lerp(0, 1, 0.0) = 0
ok 21 - lerp(0, 1, 0.5) = 0.5
ok 22 - lerp(0, 1, 1.0) = 1
# scales coordinates
ok 23 - scale(2) scales the X coordinate
ok 24 - scale(2) scales the Y coordinate
ok 25 - scale(2) scales the Z coordinate
ok 26 - scale(0.5) scales the X coordinate
ok 27 - scale(0.5) scales the Y coordinate
ok 28 - scale(0.5) scales the Z coordinate
# implements cross product
ok 29 - cross(a, b) matches both point3d and vec3
# implements dot product
ok 30 - dot(a, b) matches both point3d and vec3
# implements length
ok 31 - length is the square root of the sum components squared
# implements normalization
ok 32 - normalization to change the point
# allows normalizing within a viewport
ok 33 - original point and normalized point not to match
ok 34 - normalized X coordinate to be [-1, 1)
ok 35 - normalized Y coordinate to be [-1, 1)
ok 36 - normalized Z coordinate to be [-1, 1)
1..36
```

</details>

| Case | Result |
|---|---|
| `allocation to not fail` | PASS |
| `init_from_point to copy the source` | PASS |
| `init to set the X coordinate` | PASS |
| `init to set the Y coordinate` | PASS |
| `init to set the Z coordinate` | PASS |
| `init from vec3 to set the X coordinate` | PASS |
| `init from vec3 to set the Y coordinate` | PASS |
| `init from vec3 to set the Z coordinate` | PASS |
| `graphene_point3d_zero() to not return null` | PASS |
| `graphene_point3d_zero() to return the same pointer` | PASS |
| `graphene_point3d_zero() to return (0, 0, 0)` | PASS |
| `a point to be equal to itself` | PASS |
| `a point to not be equal to null` | PASS |
| `null to not be equal to a point` | PASS |
| `two points initialized to the same coordinates to be equal` | PASS |
| `two points initialized to different coordinates not to be equal` | PASS |
| `a point to be near itself` | PASS |
| `(0.1, 0.1, 0.1) to be within 0.2 units from (0, 0, 0)` | PASS |
| `(0.1, 0.1, 0.1) to not be within 0.001 from (0, 0, 0)` | PASS |
| `lerp(0, 1, 0.0) = 0` | PASS |
| `lerp(0, 1, 0.5) = 0.5` | PASS |
| `lerp(0, 1, 1.0) = 1` | PASS |
| `scale(2) scales the X coordinate` | PASS |
| `scale(2) scales the Y coordinate` | PASS |
| `scale(2) scales the Z coordinate` | PASS |
| `scale(0.5) scales the X coordinate` | PASS |
| `scale(0.5) scales the Y coordinate` | PASS |
| `scale(0.5) scales the Z coordinate` | PASS |
| `cross(a, b) matches both point3d and vec3` | PASS |
| `dot(a, b) matches both point3d and vec3` | PASS |
| `length is the square root of the sum components squared` | PASS |
| `normalization to change the point` | PASS |
| `original point and normalized point not to match` | PASS |
| `normalized X coordinate to be [-1, 1)` | PASS |
| `normalized Y coordinate to be [-1, 1)` | PASS |
| `normalized Z coordinate to be [-1, 1)` | PASS |

<a id="on-9"></a>

## 9. quad.test · 12 passed

Check quadrilaterals.

```sh
/usr/libexec/installed-tests/graphene-1.0/quad
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_quad_t
# has bounds
ok 1 - converting rect corners into a quad yields the same bounds
ok 2 - converting a rect into a quad yields the same bounds
ok 3 - point[0] to be top left
ok 4 - point[1] to be top right
ok 5 - point[2] to be bottom right
ok 6 - point[3] to be bottom left
# can contain points
ok 7 - quad to contain p[0]
ok 8 - quad to contain p[1]
ok 9 - quad to contain p[2]
ok 10 - quad to contain p[3]
ok 11 - quad to contain (0.5, 0.5)
ok 12 - quad to not contain (10, 10)
1..12
```

</details>

| Case | Result |
|---|---|
| `converting rect corners into a quad yields the same bounds` | PASS |
| `converting a rect into a quad yields the same bounds` | PASS |
| `point[0] to be top left` | PASS |
| `point[1] to be top right` | PASS |
| `point[2] to be bottom right` | PASS |
| `point[3] to be bottom left` | PASS |
| `quad to contain p[0]` | PASS |
| `quad to contain p[1]` | PASS |
| `quad to contain p[2]` | PASS |
| `quad to contain p[3]` | PASS |
| `quad to contain (0.5, 0.5)` | PASS |
| `quad to not contain (10, 10)` | PASS |

<a id="on-10"></a>

## 10. quaternion.test · 24 passed

Represent rotations with quaternions.

```sh
/usr/libexec/installed-tests/graphene-1.0/quaternion
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_quaternion_t
# initialize
ok 1 - identity to set (0, 0, 0, 1)
ok 2 - initialization sets all fields
ok 3 - initialization from quaternion makes a copy
# invert
ok 4 - inverting identity gives back an identity
ok 5 - inverting a quaternion flips the sign of the first three fields
# dot
ok 6 - dot(q, inv(q)) with q = (1, 1, 1, 1) to be -2
# equal
ok 7 - a quaternion to be equal to itself
ok 8 - a quaternion not to be equal to null
ok 9 - null not to be equal to a quaternion
ok 10 - two different quaternions not to be equal
ok 11 - a quaternion to be equal to its invert
# normalize
ok 12 - normalizing a quaternion is the same as normalizing the equivalent vec4
# converts to and from angles
ok 13 - roundtrip between init_from_angles and to_angles to yield the same yaw
ok 14 - roundtrip between init_from_angles and to_angles to yield the same pitch
ok 15 - roundtrip between init_from_angles and to_angles to yield the same roll
# converts to and from vec4
ok 16 - roundtrip between init_from_vec4 and to_vec4 to yield the same vector
# converts to and from matrix
ok 17 - initializing from an identity matrix yields an identity quaternion
ok 18 - initializing from a rotation matrix does not yield an identity quaternion
ok 19 - rotating a matrix with a quaternion yields the same quaternion
# converts to and from angle/axis
ok 20 - roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same angle
ok 21 - roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same axis
# slerp
ok 22 - initial and final states are different
ok 23 - interpolated result is different from the initial state
ok 24 - interpolated result is different from the final state
1..24
```

</details>

| Case | Result |
|---|---|
| `identity to set (0, 0, 0, 1)` | PASS |
| `initialization sets all fields` | PASS |
| `initialization from quaternion makes a copy` | PASS |
| `inverting identity gives back an identity` | PASS |
| `inverting a quaternion flips the sign of the first three fields` | PASS |
| `dot(q, inv(q)) with q = (1, 1, 1, 1) to be -2` | PASS |
| `a quaternion to be equal to itself` | PASS |
| `a quaternion not to be equal to null` | PASS |
| `null not to be equal to a quaternion` | PASS |
| `two different quaternions not to be equal` | PASS |
| `a quaternion to be equal to its invert` | PASS |
| `normalizing a quaternion is the same as normalizing the equivalent vec4` | PASS |
| `roundtrip between init_from_angles and to_angles to yield the same yaw` | PASS |
| `roundtrip between init_from_angles and to_angles to yield the same pitch` | PASS |
| `roundtrip between init_from_angles and to_angles to yield the same roll` | PASS |
| `roundtrip between init_from_vec4 and to_vec4 to yield the same vector` | PASS |
| `initializing from an identity matrix yields an identity quaternion` | PASS |
| `initializing from a rotation matrix does not yield an identity quaternion` | PASS |
| `rotating a matrix with a quaternion yields the same quaternion` | PASS |
| `roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same angle` | PASS |
| `roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same axis` | PASS |
| `initial and final states are different` | PASS |
| `interpolated result is different from the initial state` | PASS |
| `interpolated result is different from the final state` | PASS |

<a id="on-11"></a>

## 11. ray.test · 26 passed

Check ray geometry and intersections.

```sh
/usr/libexec/installed-tests/graphene-1.0/ray
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_ray_t
# can be initialized
ok 1 - initializing origin to null sets it to (0, 0, 0)
ok 2 - initializing direction to null uses a zero vector
# can compute the position of a point on the ray
ok 3 - querying a distance of 0 to return the origin
ok 4 - querying a negative distance to return a point behind the origin
ok 5 - querying a positive distance to return a point on the ray
# can compute the closest approach of a point from the ray
ok 6 - closest approach from (0, 0, 0) to be sqrt(3)
ok 7 - closest approach on the origin of the ray to be zero
ok 8 - closest approach from (0, 0, 50) to be sqrt(2)
# can compute the closest point to a point on the ray
ok 9 - closest point behind the origin is the origin
ok 10 - closest point in front of the ray to be on the ray
ok 11 - closest point on the ray to be the same point
# can be transformed
ok 12 - transforming a ray with an identity matrix does not change the ray
ok 13 - transforming a ray on the Z axis with a rotation on the Z axis does not change the ray
# can intersect triangles
ok 14 - no intersection if ray's direction is zero
ok 15 - intersection with backside faces
ok 16 - intersection without backside faces
ok 17 - intersection distance to be valid
# can intersect on axis
ok 18 - intersection kind should be NONE
ok 19 - intersection kind should still be NONE
ok 20 - intersection kind should be ENTER
ok 21 - intersection kind should still be ENTER
# can be used for picking
ok 22 - picking left of the box should not be in the box
ok 23 - picking right of the box should not be in the box
ok 24 - picking above the box should not be in the box
ok 25 - picking below the box should not be in the box
ok 26 - picking in the box should be a hit
1..26
```

</details>

| Case | Result |
|---|---|
| `initializing origin to null sets it to (0, 0, 0)` | PASS |
| `initializing direction to null uses a zero vector` | PASS |
| `querying a distance of 0 to return the origin` | PASS |
| `querying a negative distance to return a point behind the origin` | PASS |
| `querying a positive distance to return a point on the ray` | PASS |
| `closest approach from (0, 0, 0) to be sqrt(3)` | PASS |
| `closest approach on the origin of the ray to be zero` | PASS |
| `closest approach from (0, 0, 50) to be sqrt(2)` | PASS |
| `closest point behind the origin is the origin` | PASS |
| `closest point in front of the ray to be on the ray` | PASS |
| `closest point on the ray to be the same point` | PASS |
| `transforming a ray with an identity matrix does not change the ray` | PASS |
| `transforming a ray on the Z axis with a rotation on the Z axis does not change the ray` | PASS |
| `no intersection if ray's direction is zero` | PASS |
| `intersection with backside faces` | PASS |
| `intersection without backside faces` | PASS |
| `intersection distance to be valid` | PASS |
| `intersection kind should be NONE` | PASS |
| `intersection kind should still be NONE` | PASS |
| `intersection kind should be ENTER` | PASS |
| `intersection kind should still be ENTER` | PASS |
| `picking left of the box should not be in the box` | PASS |
| `picking right of the box should not be in the box` | PASS |
| `picking above the box should not be in the box` | PASS |
| `picking below the box should not be in the box` | PASS |
| `picking in the box should be a hit` | PASS |

<a id="on-12"></a>

## 12. rect.test · 69 passed

Check rectangle geometry.

```sh
/usr/libexec/installed-tests/graphene-1.0/rect
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_rect_t
# initializes origin and size
ok 1 - init to initialize the origin
ok 2 - init to initialize the size
ok 3 - initializing from a rectangle creates an equivalent rectangle
ok 4 - GRAPHENE_RECT_INIT_ZERO initializes a degenerate rectangle
# normalizes origin and size
ok 5 - normalizing(10, 10, -10, -10) will put the origin in (0, 0)
ok 6 - normalizing(10, 10, -10, -10) will make the width positive
ok 7 - normalizing(10, 10, -10, -10) will make the height positive
ok 8 - equality to operate on normalized rectangles
# can check for equality
ok 9 - a rectangle to be equal it itself
ok 10 - a rectangle to not be equal to null
ok 11 - null to not be equal to a rectangle
ok 12 - two rectangles with different values to not be equal
# can check for contained points
ok 13 - a rectangle to contain its top left corner
ok 14 - a rectangle to contain its top right corner
ok 15 - a rectangle to contain its bottom right corner
ok 16 - a rectangle to contain its bottom left corner
ok 17 - a rectangle to contain its center
ok 18 - a rectangle to not contain a point outside its boundaries
ok 19 - a rectangle to not contain a point outside its boundaries (right)
ok 20 - a rectangle to not contain a point outside its boundaries (below)
ok 21 - a rectangle to not contain a point outside its boundaries (left)
ok 22 - a rectangle to not contain a point outside its boundaries (above)
# can check for contained rectangles
ok 23 - a rectangle to contain itself
ok 24 - the smaller rectangle to not contain the larger one
ok 25 - the larger rectangle to contain the smaller one
# can compute intersections
ok 26 - intersection between (0, 0, 10, 10) and (5, 5, 15, 15) not be empty
ok 27 - origin of intersection to be at (5, 5)
ok 28 - size of intersection to be (5, 5)
ok 29 - intersection between (5, 5, 5, 5) and (11, 11, 2, 2) to be empty
ok 30 - empty intersection to be a degenerate rectangle
# can compute unions
ok 31 - union to take the minimum normalize origin
ok 32 - union to take the maximum normalized size
ok 33 - union rectangle to contain original rectangle A
ok 34 - union rectangle to contain original rectangle B
# can compute the area
ok 35 - area to be width × height
# can offset origin and size
ok 36 - offset to move the origin
ok 37 - offset to keep the size
# can inset origin and size
ok 38 - inset(2, 2) to move the origin
ok 39 - inset(2, 2) to shrink the size
ok 40 - inset(2, -2) to move back the origin
ok 41 - inset(2, -2) to shrink the width
ok 42 - inset(2, -2) to expand the height
# can round to the nearest integer
ok 43 - round() area is larger than or equal to the original rectangle's area
ok 44 - round() may not contain the original rectangle
ok 45 - round_to_pixel() may not contain the original rectangle
ok 46 - rounding is stable
# can round the extents of a rectangle to the nearest integer
ok 47 - round_extents()'s result to contain top-left corner of the original rectangle
ok 48 - round_extents()'s result to contain top-right corner of the original rectangle
ok 49 - round_extents()'s result to contain bottom-left corner of the original rectangle
ok 50 - round_extents()'s result to contain bottom-right corner of the original rectangle
ok 51 - round_extents()'s result to contain the original rectangle
ok 52 - round_extents()'s rounding to be stable
# can expand
ok 53 - expanding behind the origin changes the origin
ok 54 - expanding behind the origin does not change the size
ok 55 - expanded rectangle contains original rectangle
ok 56 - expanding after the anti-origin does not change the origin
ok 57 - expanding after the anti-origin changes the size
ok 58 - expanded rectangle contains original rectangle
ok 59 - expanding half in/half out does not change the origin
ok 60 - expanding horizontally inside the rectangle to not change width
ok 61 - expanding vertically outside the rectangle to change the height
ok 62 - expanded rectangle contains original rectangle
# can interpolate
ok 63 - lerp(0) to produce the initial rectangle
ok 64 - lerp(1) to produce the final rectangle
ok 65 - lerp(0.25) to produce the expect rectangle
# can scale
ok 66 - Scaling by 1 does not change the rectangle
ok 67 - Scaling by (2, 5) preserves the origin sign but changes the size sign
ok 68 - Scaling by a fraction moves the origin and reduces the size
ok 69 - Scaling by (0, -10) moves the origin in (0, 0) and flips the negative sign of the size
1..69
```

</details>

| Case | Result |
|---|---|
| `init to initialize the origin` | PASS |
| `init to initialize the size` | PASS |
| `initializing from a rectangle creates an equivalent rectangle` | PASS |
| `GRAPHENE_RECT_INIT_ZERO initializes a degenerate rectangle` | PASS |
| `normalizing(10, 10, -10, -10) will put the origin in (0, 0)` | PASS |
| `normalizing(10, 10, -10, -10) will make the width positive` | PASS |
| `normalizing(10, 10, -10, -10) will make the height positive` | PASS |
| `equality to operate on normalized rectangles` | PASS |
| `a rectangle to be equal it itself` | PASS |
| `a rectangle to not be equal to null` | PASS |
| `null to not be equal to a rectangle` | PASS |
| `two rectangles with different values to not be equal` | PASS |
| `a rectangle to contain its top left corner` | PASS |
| `a rectangle to contain its top right corner` | PASS |
| `a rectangle to contain its bottom right corner` | PASS |
| `a rectangle to contain its bottom left corner` | PASS |
| `a rectangle to contain its center` | PASS |
| `a rectangle to not contain a point outside its boundaries` | PASS |
| `a rectangle to not contain a point outside its boundaries (right)` | PASS |
| `a rectangle to not contain a point outside its boundaries (below)` | PASS |
| `a rectangle to not contain a point outside its boundaries (left)` | PASS |
| `a rectangle to not contain a point outside its boundaries (above)` | PASS |
| `a rectangle to contain itself` | PASS |
| `the smaller rectangle to not contain the larger one` | PASS |
| `the larger rectangle to contain the smaller one` | PASS |
| `intersection between (0, 0, 10, 10) and (5, 5, 15, 15) not be empty` | PASS |
| `origin of intersection to be at (5, 5)` | PASS |
| `size of intersection to be (5, 5)` | PASS |
| `intersection between (5, 5, 5, 5) and (11, 11, 2, 2) to be empty` | PASS |
| `empty intersection to be a degenerate rectangle` | PASS |
| `union to take the minimum normalize origin` | PASS |
| `union to take the maximum normalized size` | PASS |
| `union rectangle to contain original rectangle A` | PASS |
| `union rectangle to contain original rectangle B` | PASS |
| `area to be width × height` | PASS |
| `offset to move the origin` | PASS |
| `offset to keep the size` | PASS |
| `inset(2, 2) to move the origin` | PASS |
| `inset(2, 2) to shrink the size` | PASS |
| `inset(2, -2) to move back the origin` | PASS |
| `inset(2, -2) to shrink the width` | PASS |
| `inset(2, -2) to expand the height` | PASS |
| `round() area is larger than or equal to the original rectangle's area` | PASS |
| `round() may not contain the original rectangle` | PASS |
| `round_to_pixel() may not contain the original rectangle` | PASS |
| `rounding is stable` | PASS |
| `round_extents()'s result to contain top-left corner of the original rectangle` | PASS |
| `round_extents()'s result to contain top-right corner of the original rectangle` | PASS |
| `round_extents()'s result to contain bottom-left corner of the original rectangle` | PASS |
| `round_extents()'s result to contain bottom-right corner of the original rectangle` | PASS |
| `round_extents()'s result to contain the original rectangle` | PASS |
| `round_extents()'s rounding to be stable` | PASS |
| `expanding behind the origin changes the origin` | PASS |
| `expanding behind the origin does not change the size` | PASS |
| `expanded rectangle contains original rectangle` | PASS |
| `expanding after the anti-origin does not change the origin` | PASS |
| `expanding after the anti-origin changes the size` | PASS |
| `expanded rectangle contains original rectangle` | PASS |
| `expanding half in/half out does not change the origin` | PASS |
| `expanding horizontally inside the rectangle to not change width` | PASS |
| `expanding vertically outside the rectangle to change the height` | PASS |
| `expanded rectangle contains original rectangle` | PASS |
| `lerp(0) to produce the initial rectangle` | PASS |
| `lerp(1) to produce the final rectangle` | PASS |
| `lerp(0.25) to produce the expect rectangle` | PASS |
| `Scaling by 1 does not change the rectangle` | PASS |
| `Scaling by (2, 5) preserves the origin sign but changes the size sign` | PASS |
| `Scaling by a fraction moves the origin and reduces the size` | PASS |
| `Scaling by (0, -10) moves the origin in (0, 0) and flips the negative sign of the size` | PASS |

<a id="on-13"></a>

## 13. simd.test · 35 passed

Exercise vectorized arithmetic.

```sh
/usr/libexec/installed-tests/graphene-1.0/simd
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_simd4f_t
# can copy 4 components
ok 1 - dup_4f() to work with an array
ok 2 - dup_4f() to work with a structure
# can copy 3 components
ok 3 - dup_3f() to work with an array
ok 4 - dup_3f() to work with a structure
# can copy 2 components
ok 5 - dup_2f() to work with an array
ok 6 - dup_2f() to work with a structure
# can compare for equality
ok 7 - to be equal to itself
ok 8 - two vectors with the same values to be equal
ok 9 - two different vectors to be different
ok 10 - two different vectors to not be equal
# has less than ordering
ok 11 - a < b to be true if all components satisfy the order relation
ok 12 - a < b to be false if any component does not satify the order relation
# has less than or equal ordering
ok 13 - a ≤ b to be true if all components satisfy the order relation
ok 14 - a ≤ b to be false if any component does not satify the order relation
# has greater than or equal ordering
ok 15 - a ≤ b to be true if all components satisfy the order relation
ok 16 - a ≤ b to be false if any component does not satify the order relation
# has greater than ordering
ok 17 - a ≤ b to be true if all components satisfy the order relation
ok 18 - a ≤ b to be false if any component does not satify the order relation
# can compute the dot product
ok 19 - dot2() to compute the dot product of the first 2 components
ok 20 - dot3() to compute the dot product of the first 3 components
ok 21 - dot4() to compute the dot product of all four components
# can compute the minimum vector and scalar
ok 22 - min() to return the minimum of each component
ok 23 - min_val() to put the minimum value in the X component
# can compute the maximum vector and scalar
ok 24 - max() to return the maximum of each component
ok 25 - max_val() to put the maximum value in the X component
# can compute the reciprocal of vector
ok 26 - reciprocal() to return the reciprocal of the X component
ok 27 - reciprocal() to return the reciprocal of the Y component
ok 28 - reciprocal() to return the reciprocal of the Z component
ok 29 - reciprocal() to return the reciprocal of the W component
ok 30 - reciprocal() to return the approximate reciprocal of the X component
ok 31 - reciprocal() to return the approximate reciprocal of the Y component
ok 32 - reciprocal() to return the approximate reciprocal of the Z component
ok 33 - reciprocal() to return the approximate reciprocal of the W component
ok 34 - reciprocal() to return positive infinity in the X component
ok 35 - reciprocal() to return negative infinity in the Y component
1..35
```

</details>

| Case | Result |
|---|---|
| `dup_4f() to work with an array` | PASS |
| `dup_4f() to work with a structure` | PASS |
| `dup_3f() to work with an array` | PASS |
| `dup_3f() to work with a structure` | PASS |
| `dup_2f() to work with an array` | PASS |
| `dup_2f() to work with a structure` | PASS |
| `to be equal to itself` | PASS |
| `two vectors with the same values to be equal` | PASS |
| `two different vectors to be different` | PASS |
| `two different vectors to not be equal` | PASS |
| `a < b to be true if all components satisfy the order relation` | PASS |
| `a < b to be false if any component does not satify the order relation` | PASS |
| `a ≤ b to be true if all components satisfy the order relation` | PASS |
| `a ≤ b to be false if any component does not satify the order relation` | PASS |
| `a ≤ b to be true if all components satisfy the order relation` | PASS |
| `a ≤ b to be false if any component does not satify the order relation` | PASS |
| `a ≤ b to be true if all components satisfy the order relation` | PASS |
| `a ≤ b to be false if any component does not satify the order relation` | PASS |
| `dot2() to compute the dot product of the first 2 components` | PASS |
| `dot3() to compute the dot product of the first 3 components` | PASS |
| `dot4() to compute the dot product of all four components` | PASS |
| `min() to return the minimum of each component` | PASS |
| `min_val() to put the minimum value in the X component` | PASS |
| `max() to return the maximum of each component` | PASS |
| `max_val() to put the maximum value in the X component` | PASS |
| `reciprocal() to return the reciprocal of the X component` | PASS |
| `reciprocal() to return the reciprocal of the Y component` | PASS |
| `reciprocal() to return the reciprocal of the Z component` | PASS |
| `reciprocal() to return the reciprocal of the W component` | PASS |
| `reciprocal() to return the approximate reciprocal of the X component` | PASS |
| `reciprocal() to return the approximate reciprocal of the Y component` | PASS |
| `reciprocal() to return the approximate reciprocal of the Z component` | PASS |
| `reciprocal() to return the approximate reciprocal of the W component` | PASS |
| `reciprocal() to return positive infinity in the X component` | PASS |
| `reciprocal() to return negative infinity in the Y component` | PASS |

<a id="on-14"></a>

## 14. size.test · 17 passed

Compare and scale dimensions.

```sh
/usr/libexec/installed-tests/graphene-1.0/size
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_size_t
# initializes components
ok 1 - graphene_size_init() does not return null
ok 2 - graphene_size_init() sets the width
ok 3 - graphene_size_init() sets the height
# has a valid zero size constant
ok 4 - graphene_size_zero() to not be null
ok 5 - graphene_size_zero().width is zero
ok 6 - graphene_size_zero().height is zero
ok 7 - graphene_size_zero() to return the same pointer
ok 8 - graphene_size_zero() to return its own pointer
ok 9 - graphene_size_zero() to match a zero size
# checks for null pointers in equal()
ok 10 - graphene_size_equal() works on the same pointer
ok 11 - graphene_size_equal() works when b is null
ok 12 - graphene_size_equal() works when a is null
# scales the size components
ok 13 - graphene_size_scale() changes the width
ok 14 - graphene_size_scale() changes the height
# interpolates size components
ok 15 - lerp(a, b, 0.0) = a
ok 16 - lerp(a, b, 0.5) = half
ok 17 - lerp(a, b, 1.0) = b
1..17
```

</details>

| Case | Result |
|---|---|
| `graphene_size_init() does not return null` | PASS |
| `graphene_size_init() sets the width` | PASS |
| `graphene_size_init() sets the height` | PASS |
| `graphene_size_zero() to not be null` | PASS |
| `graphene_size_zero().width is zero` | PASS |
| `graphene_size_zero().height is zero` | PASS |
| `graphene_size_zero() to return the same pointer` | PASS |
| `graphene_size_zero() to return its own pointer` | PASS |
| `graphene_size_zero() to match a zero size` | PASS |
| `graphene_size_equal() works on the same pointer` | PASS |
| `graphene_size_equal() works when b is null` | PASS |
| `graphene_size_equal() works when a is null` | PASS |
| `graphene_size_scale() changes the width` | PASS |
| `graphene_size_scale() changes the height` | PASS |
| `lerp(a, b, 0.0) = a` | PASS |
| `lerp(a, b, 0.5) = half` | PASS |
| `lerp(a, b, 1.0) = b` | PASS |

<a id="on-15"></a>

## 15. sphere.test · 17 passed

Check bounding spheres.

```sh
/usr/libexec/installed-tests/graphene-1.0/sphere
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_sphere_t
# initialize
ok 1 - alloc to not return null
ok 2 - unit sphere not to be empty
ok 3 - init to set the center
ok 4 - init to set the radius
ok 5 - null center to be the origin
# contains point
ok 6 - unit sphere to contain origin
ok 7 - unit sphere to contain x=1
ok 8 - unit sphere to contain y=-1
ok 9 - unit sphere to contain z=1
ok 10 - unit sphere to not contain (1, 1, 1)
# bounding box
ok 11 - bounding box for a unit sphere centered in (1, 1, 1) is (0, 2)
ok 12 - bounding box for degenerate sphere is degenerate box
# distance
ok 13 - distance of unit sphere from (0, 0, 0) is 0.7320
ok 14 - distance of unit sphere from (1, 1, 1) is -1
# translate
ok 15 - translating a unit sphere from (1, 1, 1) by -1 puts it at (0, 0, 0)
# empty
ok 16 - sphere with a radius of zero is empty
ok 17 - unit sphere is not empty
1..17
```

</details>

| Case | Result |
|---|---|
| `alloc to not return null` | PASS |
| `unit sphere not to be empty` | PASS |
| `init to set the center` | PASS |
| `init to set the radius` | PASS |
| `null center to be the origin` | PASS |
| `unit sphere to contain origin` | PASS |
| `unit sphere to contain x=1` | PASS |
| `unit sphere to contain y=-1` | PASS |
| `unit sphere to contain z=1` | PASS |
| `unit sphere to not contain (1, 1, 1)` | PASS |
| `bounding box for a unit sphere centered in (1, 1, 1) is (0, 2)` | PASS |
| `bounding box for degenerate sphere is degenerate box` | PASS |
| `distance of unit sphere from (0, 0, 0) is 0.7320` | PASS |
| `distance of unit sphere from (1, 1, 1) is -1` | PASS |
| `translating a unit sphere from (1, 1, 1) by -1 puts it at (0, 0, 0)` | PASS |
| `sphere with a radius of zero is empty` | PASS |
| `unit sphere is not empty` | PASS |

<a id="on-16"></a>

## 16. triangle.test · 56 passed

Check triangle geometry.

```sh
/usr/libexec/installed-tests/graphene-1.0/triangle
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_triangle_t
# initializes from points
ok 1 - triangle.a to match first point
ok 2 - triangle.b to match second point
ok 3 - triangle.c to match third point
ok 4 - a unit triangle to have an area of 2
ok 5 - triangle.a to be 0 when initialized to NULL
ok 6 - triangle.b to be 0 when initialized to NULL
ok 7 - triangle.c to be 0 when initialized to NULL
ok 8 - degenerate triangle to have an area of zero
# initializes from vectors
ok 9 - triangle.a to match first vector
ok 10 - triangle.b to match second vector
ok 11 - triangle.c to match third vector
ok 12 - a unit triangle to have an area of 2
ok 13 - triangle.a to be 0 when initialized to NULL
ok 14 - triangle.b to be 0 when initialized to NULL
ok 15 - triangle.c to be 0 when initialized to NULL
ok 16 - degenerate triangle to have an area of zero
# initialized from float arrays
ok 17 - triangle.a to match first vector
ok 18 - triangle.b to match second vector
ok 19 - triangle.c to match third vector
ok 20 - a unit triangle to have an area of 2
# contains points
ok 21 - triangle contains (0, 0, 0)
ok 22 - triangle does not contain (1, 1, 1)
ok 23 - triangle contains its midpoint
# defines planes
ok 24 - degenerate triangle point A sits on the triangle's plane
ok 25 - degenerate triangle point B sits on the triangle's plane
ok 26 - degenerate triangle point C sits on the triangle's plane
ok 27 - degenerate triangle normal is zero vector
ok 28 - degenerate triangle normal is equal to the plane normal
ok 29 - unit triangle point A sits on the triangle's plane
ok 30 - unit triangle point B sits on the triangle's plane
ok 31 - unit triangle point C sits on the triangle's plane
ok 32 - unit triangle normal is equal to the plane normal
ok 33 - triangle point A sits on the triangle's plane
ok 34 - triangle point B sits on the triangle's plane
ok 35 - triangle point C sits on the triangle's plane
ok 36 - triangle normal is equal to the plane normal
# defines barycoords
ok 37 - barycoords for unit triangle point A to exist
ok 38 - barycoords for unit triangle point A to be (0, 0)
ok 39 - barycoords for unit triangle point B to exist
ok 40 - barycoords for unit triangle point B to be (0, 1)
ok 41 - barycoords for unit triangle point C to exist
ok 42 - barycoords for unit triangle point C to be (1, 0)
ok 43 - barycoords for inside point (0.5, 0, 0) to exists
ok 44 - barycoords for inside point (0.5, 0, 0) to be (0, 0.5)
ok 45 - barycoords for inside point (0.5, 0.5, 0) to exists
ok 46 - barycoords for inside point (0.5, 0.5, 0) to be (0.5, 0)
ok 47 - barycoords for inside point (1, 0.5, 0) to exists
ok 48 - barycoords for inside point (1, 0.5, 0) to be (0.5, 0.5)
ok 49 - barycoords for outside point (2, 1, 0) to exists
ok 50 - barycoords for outside point (2, 1, 0) to be (1, 1)
ok 51 - barycoords for outside point (-1, 0, 0) to exists
ok 52 - barycoords for outside point (-1, 0, 0) to be (0, -1)
ok 53 - barycoords for point outside triangle plane to exist
ok 54 - barycoords for point outside triangle plane to be (0, 0)
# defines areas
ok 55 - area of unit triangle constructed counterclockwise to be 0.5
ok 56 - area of unit triangle constructed clockwise to be 0.5
1..56
```

</details>

| Case | Result |
|---|---|
| `triangle.a to match first point` | PASS |
| `triangle.b to match second point` | PASS |
| `triangle.c to match third point` | PASS |
| `a unit triangle to have an area of 2` | PASS |
| `triangle.a to be 0 when initialized to NULL` | PASS |
| `triangle.b to be 0 when initialized to NULL` | PASS |
| `triangle.c to be 0 when initialized to NULL` | PASS |
| `degenerate triangle to have an area of zero` | PASS |
| `triangle.a to match first vector` | PASS |
| `triangle.b to match second vector` | PASS |
| `triangle.c to match third vector` | PASS |
| `a unit triangle to have an area of 2` | PASS |
| `triangle.a to be 0 when initialized to NULL` | PASS |
| `triangle.b to be 0 when initialized to NULL` | PASS |
| `triangle.c to be 0 when initialized to NULL` | PASS |
| `degenerate triangle to have an area of zero` | PASS |
| `triangle.a to match first vector` | PASS |
| `triangle.b to match second vector` | PASS |
| `triangle.c to match third vector` | PASS |
| `a unit triangle to have an area of 2` | PASS |
| `triangle contains (0, 0, 0)` | PASS |
| `triangle does not contain (1, 1, 1)` | PASS |
| `triangle contains its midpoint` | PASS |
| `degenerate triangle point A sits on the triangle's plane` | PASS |
| `degenerate triangle point B sits on the triangle's plane` | PASS |
| `degenerate triangle point C sits on the triangle's plane` | PASS |
| `degenerate triangle normal is zero vector` | PASS |
| `degenerate triangle normal is equal to the plane normal` | PASS |
| `unit triangle point A sits on the triangle's plane` | PASS |
| `unit triangle point B sits on the triangle's plane` | PASS |
| `unit triangle point C sits on the triangle's plane` | PASS |
| `unit triangle normal is equal to the plane normal` | PASS |
| `triangle point A sits on the triangle's plane` | PASS |
| `triangle point B sits on the triangle's plane` | PASS |
| `triangle point C sits on the triangle's plane` | PASS |
| `triangle normal is equal to the plane normal` | PASS |
| `barycoords for unit triangle point A to exist` | PASS |
| `barycoords for unit triangle point A to be (0, 0)` | PASS |
| `barycoords for unit triangle point B to exist` | PASS |
| `barycoords for unit triangle point B to be (0, 1)` | PASS |
| `barycoords for unit triangle point C to exist` | PASS |
| `barycoords for unit triangle point C to be (1, 0)` | PASS |
| `barycoords for inside point (0.5, 0, 0) to exists` | PASS |
| `barycoords for inside point (0.5, 0, 0) to be (0, 0.5)` | PASS |
| `barycoords for inside point (0.5, 0.5, 0) to exists` | PASS |
| `barycoords for inside point (0.5, 0.5, 0) to be (0.5, 0)` | PASS |
| `barycoords for inside point (1, 0.5, 0) to exists` | PASS |
| `barycoords for inside point (1, 0.5, 0) to be (0.5, 0.5)` | PASS |
| `barycoords for outside point (2, 1, 0) to exists` | PASS |
| `barycoords for outside point (2, 1, 0) to be (1, 1)` | PASS |
| `barycoords for outside point (-1, 0, 0) to exists` | PASS |
| `barycoords for outside point (-1, 0, 0) to be (0, -1)` | PASS |
| `barycoords for point outside triangle plane to exist` | PASS |
| `barycoords for point outside triangle plane to be (0, 0)` | PASS |
| `area of unit triangle constructed counterclockwise to be 0.5` | PASS |
| `area of unit triangle constructed clockwise to be 0.5` | PASS |

<a id="on-17"></a>

## 17. vec2.test · 37 passed

Exercise two-component vectors.

```sh
/usr/libexec/installed-tests/graphene-1.0/vec2
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_vec2_t
# has constant vectors
ok 1 - zero() vec2 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - length(zero()) to be 0
ok 6 - one() to not return null
ok 7 - one() to return the same pointer
ok 8 - one().x to be 1
ok 9 - one().y to be 1
ok 10 - x_axis() to not return null
ok 11 - x_axis() to return the same pointer
ok 12 - x_axis().x to be 1
ok 13 - y_axis() to not return null
ok 14 - y_axis() to return the same pointer
ok 15 - y_axis().y to be 1
# initializes channels
ok 16 - init() to initialize x component
ok 17 - init() to initialize y component
ok 18 - init_from_vec2() to initialize x component
ok 19 - init_from_vec2() to initialize y component
ok 20 - init_from_float() to initialize x component
ok 21 - init_from_float() to initialize y component
ok 22 - roundtrip between init_from_float() and to_float()
# can add
ok 23 - add() to subtract each component
# can subtract
ok 24 - sub() to subtract each component
# can multiply
ok 25 - mul() to multiply each component
# can divide
ok 26 - divide() to divide each component
# can compute the dot product
ok 27 - dot() to compute the dot product of all component
# can scale
ok 28 - scale() to scale every component
# can negate
ok 29 - negate() to flip the sign on every component
# can compute the length
ok 30 - length() to be the square distance on all components
# can normalize
ok 31 - normalize() to scale components with the inverse of the length
# can compare
ok 32 - min() to return the minimum value in each channel
ok 33 - max() to return the maximum value in each channel
# can check for equality
ok 34 - a vector to be equal to itself
ok 35 - a vector not to be equal to null
ok 36 - null not to be equal to a vector
ok 37 - two different vectors to not be equal
1..37
```

</details>

| Case | Result |
|---|---|
| `zero() vec2 to not be null` | PASS |
| `zero() to return the same pointer` | PASS |
| `zero().x to be 0` | PASS |
| `zero().y to be 0` | PASS |
| `length(zero()) to be 0` | PASS |
| `one() to not return null` | PASS |
| `one() to return the same pointer` | PASS |
| `one().x to be 1` | PASS |
| `one().y to be 1` | PASS |
| `x_axis() to not return null` | PASS |
| `x_axis() to return the same pointer` | PASS |
| `x_axis().x to be 1` | PASS |
| `y_axis() to not return null` | PASS |
| `y_axis() to return the same pointer` | PASS |
| `y_axis().y to be 1` | PASS |
| `init() to initialize x component` | PASS |
| `init() to initialize y component` | PASS |
| `init_from_vec2() to initialize x component` | PASS |
| `init_from_vec2() to initialize y component` | PASS |
| `init_from_float() to initialize x component` | PASS |
| `init_from_float() to initialize y component` | PASS |
| `roundtrip between init_from_float() and to_float()` | PASS |
| `add() to subtract each component` | PASS |
| `sub() to subtract each component` | PASS |
| `mul() to multiply each component` | PASS |
| `divide() to divide each component` | PASS |
| `dot() to compute the dot product of all component` | PASS |
| `scale() to scale every component` | PASS |
| `negate() to flip the sign on every component` | PASS |
| `length() to be the square distance on all components` | PASS |
| `normalize() to scale components with the inverse of the length` | PASS |
| `min() to return the minimum value in each channel` | PASS |
| `max() to return the maximum value in each channel` | PASS |
| `a vector to be equal to itself` | PASS |
| `a vector not to be equal to null` | PASS |
| `null not to be equal to a vector` | PASS |
| `two different vectors to not be equal` | PASS |

<a id="on-18"></a>

## 18. vec3.test · 51 passed

Exercise three-component vectors.

```sh
/usr/libexec/installed-tests/graphene-1.0/vec3
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_vec3_t
# has constant vectors
ok 1 - zero() vec3 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - zero().z to be 0
ok 6 - length(zero()) to be 0
ok 7 - one() to not return null
ok 8 - one() to return the same pointer
ok 9 - one().x to be 1
ok 10 - one().y to be 1
ok 11 - one().z to be 1
ok 12 - x_axis() to not return null
ok 13 - x_axis() to return the same pointer
ok 14 - x_axis().x to be 1
ok 15 - y_axis() to not return null
ok 16 - y_axis() to return the same pointer
ok 17 - y_axis().y to be 1
ok 18 - z_axis() to not return null
ok 19 - z_axis() to return the same pointer
ok 20 - z_axis().z to be 1
# initializes channels
ok 21 - init() to initialize x component
ok 22 - init() to initialize y component
ok 23 - init() to initialize z component
ok 24 - init_from_vec3() to initialize x component
ok 25 - init_from_vec3() to initialize y component
ok 26 - init_from_vec3() to initialize z component
ok 27 - init_from_float() to initialize x component
ok 28 - init_from_float() to initialize y component
ok 29 - init_from_float() to initialize z component
ok 30 - roundtrip between init_from_float() and to_float()
# can add
ok 31 - add() to subtract each component
# can subtract
ok 32 - sub() to subtract each component
# can multiply
ok 33 - mul() to multiply each component
# can divide
ok 34 - divide() to divide each component
# can compute the dot product
ok 35 - dot() to compute the dot product of all component
# can compute the cross product
ok 36 - cross() to compute the cross product of all component
# can scale
ok 37 - scale() to scale every component
# can negate
ok 38 - negate() to flip the sign on every component
# can compute the length
ok 39 - length() to be the square distance on all components
# can normalize
ok 40 - normalize() to scale components with the inverse of the length
# can compare
ok 41 - min() to return the minimum value in each channel
ok 42 - max() to return the maximum value in each channel
# can convert to other vector types
ok 43 - get_xy() to use the first two components
ok 44 - get_xy0() to use the first two components, and set the third to 0
ok 45 - get_xyz0() to use all three components, and set the fourth to 0
ok 46 - get_xyz1() to use all three components, and set the fourth to 1
ok 47 - get_xyzw() to use all three components, and set the fourth to the w argument
# can check for equality
ok 48 - a vector to be equal to itself
ok 49 - a vector not to be equal to null
ok 50 - null not to be equal to a vector
ok 51 - two different vectors to not be equal
1..51
```

</details>

| Case | Result |
|---|---|
| `zero() vec3 to not be null` | PASS |
| `zero() to return the same pointer` | PASS |
| `zero().x to be 0` | PASS |
| `zero().y to be 0` | PASS |
| `zero().z to be 0` | PASS |
| `length(zero()) to be 0` | PASS |
| `one() to not return null` | PASS |
| `one() to return the same pointer` | PASS |
| `one().x to be 1` | PASS |
| `one().y to be 1` | PASS |
| `one().z to be 1` | PASS |
| `x_axis() to not return null` | PASS |
| `x_axis() to return the same pointer` | PASS |
| `x_axis().x to be 1` | PASS |
| `y_axis() to not return null` | PASS |
| `y_axis() to return the same pointer` | PASS |
| `y_axis().y to be 1` | PASS |
| `z_axis() to not return null` | PASS |
| `z_axis() to return the same pointer` | PASS |
| `z_axis().z to be 1` | PASS |
| `init() to initialize x component` | PASS |
| `init() to initialize y component` | PASS |
| `init() to initialize z component` | PASS |
| `init_from_vec3() to initialize x component` | PASS |
| `init_from_vec3() to initialize y component` | PASS |
| `init_from_vec3() to initialize z component` | PASS |
| `init_from_float() to initialize x component` | PASS |
| `init_from_float() to initialize y component` | PASS |
| `init_from_float() to initialize z component` | PASS |
| `roundtrip between init_from_float() and to_float()` | PASS |
| `add() to subtract each component` | PASS |
| `sub() to subtract each component` | PASS |
| `mul() to multiply each component` | PASS |
| `divide() to divide each component` | PASS |
| `dot() to compute the dot product of all component` | PASS |
| `cross() to compute the cross product of all component` | PASS |
| `scale() to scale every component` | PASS |
| `negate() to flip the sign on every component` | PASS |
| `length() to be the square distance on all components` | PASS |
| `normalize() to scale components with the inverse of the length` | PASS |
| `min() to return the minimum value in each channel` | PASS |
| `max() to return the maximum value in each channel` | PASS |
| `get_xy() to use the first two components` | PASS |
| `get_xy0() to use the first two components, and set the third to 0` | PASS |
| `get_xyz0() to use all three components, and set the fourth to 0` | PASS |
| `get_xyz1() to use all three components, and set the fourth to 1` | PASS |
| `get_xyzw() to use all three components, and set the fourth to the w argument` | PASS |
| `a vector to be equal to itself` | PASS |
| `a vector not to be equal to null` | PASS |
| `null not to be equal to a vector` | PASS |
| `two different vectors to not be equal` | PASS |

<a id="on-19"></a>

## 19. vec4.test · 63 passed

Exercise four-component vectors.

```sh
/usr/libexec/installed-tests/graphene-1.0/vec4
```

<details>
<summary>Command output · exit 0</summary>

```text
# graphene_vec4_t
# has constant vectors
ok 1 - zero() vec4 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - zero().z to be 0
ok 6 - zero().w to be 0
ok 7 - length(zero()) to be 0
ok 8 - one() to not return null
ok 9 - one() to return the same pointer
ok 10 - one().x to be 1
ok 11 - one().y to be 1
ok 12 - one().z to be 1
ok 13 - one().w to be 1
ok 14 - x_axis() to not return null
ok 15 - x_axis() to return the same pointer
ok 16 - x_axis().x to be 1
ok 17 - y_axis() to not return null
ok 18 - y_axis() to return the same pointer
ok 19 - y_axis().y to be 1
ok 20 - z_axis() to not return null
ok 21 - z_axis() to return the same pointer
ok 22 - z_axis().z to be 1
ok 23 - w_axis() to not return null
ok 24 - w_axis() to return the same pointer
ok 25 - w_axis().w to be 1
# initializes channels
ok 26 - init() to initialize x component
ok 27 - init() to initialize y component
ok 28 - init() to initialize z component
ok 29 - init() to initialize w component
ok 30 - init_from_vec4() to initialize x component
ok 31 - init_from_vec4() to initialize y component
ok 32 - init_from_vec4() to initialize z component
ok 33 - init_from_vec4() to initialize w component
ok 34 - init_from_vec3() to initialize x component
ok 35 - init_from_vec3() to initialize y component
ok 36 - init_from_vec3() to initialize z component
ok 37 - init_from_vec3() to initialize w component
ok 38 - init_from_vec2() to initialize x component
ok 39 - init_from_vec2() to initialize y component
ok 40 - init_from_vec2() to initialize z component
ok 41 - init_from_vec4() to initialize w component
ok 42 - init_from_float() to initialize x component
ok 43 - init_from_float() to initialize y component
ok 44 - init_from_float() to initialize z component
ok 45 - init_from_float() to initialize w component
ok 46 - roundtrip between init_from_float() and to_float()
# can add
ok 47 - add() to subtract each component
# can subtract
ok 48 - sub() to subtract each component
# can multiply
ok 49 - mul() to multiply each component
# can divide
ok 50 - divide() to divide each component
# can compute the dot product
ok 51 - dot() to compute the dot product of all component
# can scale
ok 52 - scale() to scale every component
# can negate
ok 53 - negate() to flip the sign on every component
# can compute the length
ok 54 - length() to be the square distance on all components
# can normalize
ok 55 - normalize() to scale components with the inverse of the length
# can compare
ok 56 - min() to return the minimum value in each channel
ok 57 - max() to return the maximum value in each channel
# can convert to other vector types
ok 58 - get_xy() to return the first two channels of a vec4
ok 59 - get_xyz() to return the first three channels of a vec4
# can check for equality
ok 60 - a vector to be equal to itself
ok 61 - a vector not to be equal to null
ok 62 - null not to be equal to a vector
ok 63 - two different vectors to not be equal
1..63
```

</details>

| Case | Result |
|---|---|
| `zero() vec4 to not be null` | PASS |
| `zero() to return the same pointer` | PASS |
| `zero().x to be 0` | PASS |
| `zero().y to be 0` | PASS |
| `zero().z to be 0` | PASS |
| `zero().w to be 0` | PASS |
| `length(zero()) to be 0` | PASS |
| `one() to not return null` | PASS |
| `one() to return the same pointer` | PASS |
| `one().x to be 1` | PASS |
| `one().y to be 1` | PASS |
| `one().z to be 1` | PASS |
| `one().w to be 1` | PASS |
| `x_axis() to not return null` | PASS |
| `x_axis() to return the same pointer` | PASS |
| `x_axis().x to be 1` | PASS |
| `y_axis() to not return null` | PASS |
| `y_axis() to return the same pointer` | PASS |
| `y_axis().y to be 1` | PASS |
| `z_axis() to not return null` | PASS |
| `z_axis() to return the same pointer` | PASS |
| `z_axis().z to be 1` | PASS |
| `w_axis() to not return null` | PASS |
| `w_axis() to return the same pointer` | PASS |
| `w_axis().w to be 1` | PASS |
| `init() to initialize x component` | PASS |
| `init() to initialize y component` | PASS |
| `init() to initialize z component` | PASS |
| `init() to initialize w component` | PASS |
| `init_from_vec4() to initialize x component` | PASS |
| `init_from_vec4() to initialize y component` | PASS |
| `init_from_vec4() to initialize z component` | PASS |
| `init_from_vec4() to initialize w component` | PASS |
| `init_from_vec3() to initialize x component` | PASS |
| `init_from_vec3() to initialize y component` | PASS |
| `init_from_vec3() to initialize z component` | PASS |
| `init_from_vec3() to initialize w component` | PASS |
| `init_from_vec2() to initialize x component` | PASS |
| `init_from_vec2() to initialize y component` | PASS |
| `init_from_vec2() to initialize z component` | PASS |
| `init_from_vec4() to initialize w component` | PASS |
| `init_from_float() to initialize x component` | PASS |
| `init_from_float() to initialize y component` | PASS |
| `init_from_float() to initialize z component` | PASS |
| `init_from_float() to initialize w component` | PASS |
| `roundtrip between init_from_float() and to_float()` | PASS |
| `add() to subtract each component` | PASS |
| `sub() to subtract each component` | PASS |
| `mul() to multiply each component` | PASS |
| `divide() to divide each component` | PASS |
| `dot() to compute the dot product of all component` | PASS |
| `scale() to scale every component` | PASS |
| `negate() to flip the sign on every component` | PASS |
| `length() to be the square distance on all components` | PASS |
| `normalize() to scale components with the inverse of the length` | PASS |
| `min() to return the minimum value in each channel` | PASS |
| `max() to return the maximum value in each channel` | PASS |
| `get_xy() to return the first two channels of a vec4` | PASS |
| `get_xyz() to return the first three channels of a vec4` | PASS |
| `a vector to be equal to itself` | PASS |
| `a vector not to be equal to null` | PASS |
| `null not to be equal to a vector` | PASS |
| `two different vectors to not be equal` | PASS |
