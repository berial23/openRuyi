# graphene 1.10.8 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/graphene)

Check geometry primitives, vector operations, matrices and introspection bindings.

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/graphene/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/graphene/_log?nostream=1) | PASS | present | PASS | 19 entries (19 passed) · 647 cases (647 passed) |

<a id="x86_64-off"></a>

## Tests OFF

Build-time checks · ok 1, fail 0.

[Build log](evidence/x86_64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/graphene/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/graphene-1.10.8-4.1.nor.it20261201off.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' graphene
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgraphene-1.0.so.0'"'"'); print("library load OK")'
```

</details>

<a id="x86_64-on"></a>

## Tests ON

Build-time checks · ok 22, fail 0.

[Build log](evidence/x86_64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/graphene/appendix.md)

### Installed tests · ON

19 of 19 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>box.test</code>](#on-1) | PASS | 65 | 65 passed | Check 3D bounding boxes |
| [<code>euler.test</code>](#on-2) | PASS | 10 | 10 passed | Represent rotations with Euler angles |
| [<code>frustum.test</code>](#on-3) | PASS | 21 | 21 passed | Check viewing volumes |
| [<code>introspection.py.test</code>](#on-4) | PASS | 1 | 1 passed | Access Graphene via Python introspection |
| [<code>matrix.test</code>](#on-5) | PASS | 70 | 70 passed | Exercise matrix operations and transforms |
| [<code>plane.test</code>](#on-6) | PASS | 13 | 13 passed | Represent planes and point distances |
| [<code>point.test</code>](#on-7) | PASS | 24 | 24 passed | Calculate with 2D points |
| [<code>point3d.test</code>](#on-8) | PASS | 36 | 36 passed | Calculate with 3D points |
| [<code>quad.test</code>](#on-9) | PASS | 12 | 12 passed | Check quadrilaterals |
| [<code>quaternion.test</code>](#on-10) | PASS | 24 | 24 passed | Represent rotations with quaternions |
| [<code>ray.test</code>](#on-11) | PASS | 26 | 26 passed | Check ray geometry and intersections |
| [<code>rect.test</code>](#on-12) | PASS | 69 | 69 passed | Check rectangle geometry |
| [<code>simd.test</code>](#on-13) | PASS | 35 | 35 passed | Exercise vectorized arithmetic |
| [<code>size.test</code>](#on-14) | PASS | 17 | 17 passed | Compare and scale dimensions |
| [<code>sphere.test</code>](#on-15) | PASS | 17 | 17 passed | Check bounding spheres |
| [<code>triangle.test</code>](#on-16) | PASS | 56 | 56 passed | Check triangle geometry |
| [<code>vec2.test</code>](#on-17) | PASS | 37 | 37 passed | Exercise two-component vectors |
| [<code>vec3.test</code>](#on-18) | PASS | 51 | 51 passed | Exercise three-component vectors |
| [<code>vec4.test</code>](#on-19) | PASS | 63 | 63 passed | Exercise four-component vectors |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

</details>

<a id="on-1"></a>

### 1. box.test

**PASS** · exit 0 · 65 TAP results · 65 passed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/box
```


Case results · [1–65](cases/x86_64-on-1-1.md)

<a id="on-2"></a>

### 2. euler.test

**PASS** · exit 0 · 10 TAP results · 10 passed · E1 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/euler
```


| Case | Result |
|---|---|
| <code>graphene_euler_init() to set the x component</code> | PASS |
| <code>graphene_euler_init() to set the y component</code> | PASS |
| <code>graphene_euler_init() to set the z component</code> | PASS |
| <code>graphene_euler_to_vec3() to return a zero vector</code> | PASS |
| <code>roundtrip: quaternion → euler → quaternion</code> | PASS |
| <code>roundtrip: quaternion → euler → quaternion</code> | PASS |
| <code>roundtrip: quaternion → euler → quaternion</code> | PASS |
| <code>roundtrip: matrix → euler → matrix</code> | PASS |
| <code>roundtrip: matrix → euler → matrix</code> | PASS |
| <code>roundtrip: matrix → euler → matrix</code> | PASS |

<a id="on-3"></a>

### 3. frustum.test

**PASS** · exit 0 · 21 TAP results · 21 passed · E1 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/frustum
```


| Case | Result |
|---|---|
| <code>init to use the given planes</code> | PASS |
| <code>(0, 0, 0) to be outside the frustum</code> | PASS |
| <code>(0, 0, -50) to be inside the frustum</code> | PASS |
| <code>(0, 0, -1.001) to be inside the frustum</code> | PASS |
| <code>(-1, -1, -1.001) to be inside the frustum</code> | PASS |
| <code>(-1.1, -1.1, -1.001) to be outside the frustum</code> | PASS |
| <code>(1, 1, -1.001) to be inside the frustum</code> | PASS |
| <code>(1.1, 1.1, -1.001) to be outside the frustum</code> | PASS |
| <code>(0, 0, -100) to be inside the frustum</code> | PASS |
| <code>(-1, -1, -100) to be inside the frustum</code> | PASS |
| <code>(-1.1, -1.1, -100) to be outside the frustum</code> | PASS |
| <code>(1, 1, -100) to be inside the frustum</code> | PASS |
| <code>(1.1, 1.1, -100) to be outside the frustum</code> | PASS |
| <code>(0, 0, -101) to be outside the frustum</code> | PASS |
| <code>(0, 0, 0) is to be outside the frustum</code> | PASS |
| <code>(0, 0, -50) to be inside the frustum</code> | PASS |
| <code>(0, 0, -1.001) to be inside the frustum</code> | PASS |
| <code>(-1, -1, -1.001) to be inside the frustum</code> | PASS |
| <code>(-1.1, -1.1, -1.001) to be outside the frustum</code> | PASS |
| <code>(1, 1, -1.001) to be inside the frustum</code> | PASS |
| <code>(1.1, 1.1, -1.001) to be outside the frustum</code> | PASS |

<a id="on-4"></a>

### 4. introspection.py.test

**PASS** · exit 0 · 1 TAP results · 1 passed · E1 · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/introspection.py
```

The TAP record groups Python unittest checks. The runner did not emit a separate TAP result per method.


| Case | Result |
|---|---|
| <code>&lt;unittest.runner.TextTestResult run=2 errors=0 failures=0&gt;</code> | PASS |

<a id="on-5"></a>

### 5. matrix.test

**PASS** · exit 0 · 70 TAP results · 70 passed · E1 · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/matrix
```


Case results · [1–70](cases/x86_64-on-5-1.md)

<a id="on-6"></a>

### 6. plane.test

**PASS** · exit 0 · 13 TAP results · 13 passed · E1 · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/plane
```


| Case | Result |
|---|---|
| <code>init to set normal field</code> | PASS |
| <code>init to set constant field</code> | PASS |
| <code>init with null normal defaults to X axis</code> | PASS |
| <code>plane normal is set</code> | PASS |
| <code>plane constant is set</code> | PASS |
| <code>plane normal to be the X axis</code> | PASS |
| <code>length of plane normal to be 1</code> | PASS |
| <code>plane constant to be 1</code> | PASS |
| <code>distance(4, 0, 0) to be 3</code> | PASS |
| <code>distance(1, 0, 0) to be 0</code> | PASS |
| <code>distance(4, 0, 0) to be -3 after negating</code> | PASS |
| <code>distance(1, 0, 0) to be 0 after negating</code> | PASS |
| <code>distance(4, 0, 0) to be 5</code> | PASS |

<a id="on-7"></a>

### 7. point.test

**PASS** · exit 0 · 24 TAP results · 24 passed · E1 · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/point
```


| Case | Result |
|---|---|
| <code>allocation to not fail</code> | PASS |
| <code>init_from_point to copy the source</code> | PASS |
| <code>init to set the X coordinate</code> | PASS |
| <code>init to set the Y coordinate</code> | PASS |
| <code>init from vec2 to set the X coordinate</code> | PASS |
| <code>init from vec2 to set the Y coordinate</code> | PASS |
| <code>graphene_point_zero() to not return null</code> | PASS |
| <code>graphene_point_zero() to return the same pointer</code> | PASS |
| <code>graphene_point_zero() to return (0, 0)</code> | PASS |
| <code>a point to be equal to itself</code> | PASS |
| <code>a point to not be equal to null</code> | PASS |
| <code>null to not be equal to a point</code> | PASS |
| <code>two points initialized to the same coordinates to be equal</code> | PASS |
| <code>two points initialized to different coordinates not to be equal</code> | PASS |
| <code>a point to be near itself</code> | PASS |
| <code>(0.1, 0.1) to be within 0.2 units from (0, 0)</code> | PASS |
| <code>(0.1, 0.1) to not be within 0.001 from (0, 0)</code> | PASS |
| <code>the distance of a point from itself to be zero</code> | PASS |
| <code>the distance between (0, 0) and (1, 1) to be sqrt(2)</code> | PASS |
| <code>the distance between (0, 0) and (1, 1) to be 1 on the X axis</code> | PASS |
| <code>the distance between (0, 0) and (1, 1) to be 1 on the Y axis</code> | PASS |
| <code>lerp(0, 1, 0.0) = 0</code> | PASS |
| <code>lerp(0, 1, 0.5) = 0.5</code> | PASS |
| <code>lerp(0, 1, 1.0) = 1</code> | PASS |

<a id="on-8"></a>

### 8. point3d.test

**PASS** · exit 0 · 36 TAP results · 36 passed · E1 · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/point3d
```


| Case | Result |
|---|---|
| <code>allocation to not fail</code> | PASS |
| <code>init_from_point to copy the source</code> | PASS |
| <code>init to set the X coordinate</code> | PASS |
| <code>init to set the Y coordinate</code> | PASS |
| <code>init to set the Z coordinate</code> | PASS |
| <code>init from vec3 to set the X coordinate</code> | PASS |
| <code>init from vec3 to set the Y coordinate</code> | PASS |
| <code>init from vec3 to set the Z coordinate</code> | PASS |
| <code>graphene_point3d_zero() to not return null</code> | PASS |
| <code>graphene_point3d_zero() to return the same pointer</code> | PASS |
| <code>graphene_point3d_zero() to return (0, 0, 0)</code> | PASS |
| <code>a point to be equal to itself</code> | PASS |
| <code>a point to not be equal to null</code> | PASS |
| <code>null to not be equal to a point</code> | PASS |
| <code>two points initialized to the same coordinates to be equal</code> | PASS |
| <code>two points initialized to different coordinates not to be equal</code> | PASS |
| <code>a point to be near itself</code> | PASS |
| <code>(0.1, 0.1, 0.1) to be within 0.2 units from (0, 0, 0)</code> | PASS |
| <code>(0.1, 0.1, 0.1) to not be within 0.001 from (0, 0, 0)</code> | PASS |
| <code>lerp(0, 1, 0.0) = 0</code> | PASS |
| <code>lerp(0, 1, 0.5) = 0.5</code> | PASS |
| <code>lerp(0, 1, 1.0) = 1</code> | PASS |
| <code>scale(2) scales the X coordinate</code> | PASS |
| <code>scale(2) scales the Y coordinate</code> | PASS |
| <code>scale(2) scales the Z coordinate</code> | PASS |
| <code>scale(0.5) scales the X coordinate</code> | PASS |
| <code>scale(0.5) scales the Y coordinate</code> | PASS |
| <code>scale(0.5) scales the Z coordinate</code> | PASS |
| <code>cross(a, b) matches both point3d and vec3</code> | PASS |
| <code>dot(a, b) matches both point3d and vec3</code> | PASS |
| <code>length is the square root of the sum components squared</code> | PASS |
| <code>normalization to change the point</code> | PASS |
| <code>original point and normalized point not to match</code> | PASS |
| <code>normalized X coordinate to be [-1, 1)</code> | PASS |
| <code>normalized Y coordinate to be [-1, 1)</code> | PASS |
| <code>normalized Z coordinate to be [-1, 1)</code> | PASS |

<a id="on-9"></a>

### 9. quad.test

**PASS** · exit 0 · 12 TAP results · 12 passed · E1 · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/quad
```


| Case | Result |
|---|---|
| <code>converting rect corners into a quad yields the same bounds</code> | PASS |
| <code>converting a rect into a quad yields the same bounds</code> | PASS |
| <code>point[0] to be top left</code> | PASS |
| <code>point[1] to be top right</code> | PASS |
| <code>point[2] to be bottom right</code> | PASS |
| <code>point[3] to be bottom left</code> | PASS |
| <code>quad to contain p[0]</code> | PASS |
| <code>quad to contain p[1]</code> | PASS |
| <code>quad to contain p[2]</code> | PASS |
| <code>quad to contain p[3]</code> | PASS |
| <code>quad to contain (0.5, 0.5)</code> | PASS |
| <code>quad to not contain (10, 10)</code> | PASS |

<a id="on-10"></a>

### 10. quaternion.test

**PASS** · exit 0 · 24 TAP results · 24 passed · E1 · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/quaternion
```


| Case | Result |
|---|---|
| <code>identity to set (0, 0, 0, 1)</code> | PASS |
| <code>initialization sets all fields</code> | PASS |
| <code>initialization from quaternion makes a copy</code> | PASS |
| <code>inverting identity gives back an identity</code> | PASS |
| <code>inverting a quaternion flips the sign of the first three fields</code> | PASS |
| <code>dot(q, inv(q)) with q = (1, 1, 1, 1) to be -2</code> | PASS |
| <code>a quaternion to be equal to itself</code> | PASS |
| <code>a quaternion not to be equal to null</code> | PASS |
| <code>null not to be equal to a quaternion</code> | PASS |
| <code>two different quaternions not to be equal</code> | PASS |
| <code>a quaternion to be equal to its invert</code> | PASS |
| <code>normalizing a quaternion is the same as normalizing the equivalent vec4</code> | PASS |
| <code>roundtrip between init_from_angles and to_angles to yield the same yaw</code> | PASS |
| <code>roundtrip between init_from_angles and to_angles to yield the same pitch</code> | PASS |
| <code>roundtrip between init_from_angles and to_angles to yield the same roll</code> | PASS |
| <code>roundtrip between init_from_vec4 and to_vec4 to yield the same vector</code> | PASS |
| <code>initializing from an identity matrix yields an identity quaternion</code> | PASS |
| <code>initializing from a rotation matrix does not yield an identity quaternion</code> | PASS |
| <code>rotating a matrix with a quaternion yields the same quaternion</code> | PASS |
| <code>roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same angle</code> | PASS |
| <code>roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same axis</code> | PASS |
| <code>initial and final states are different</code> | PASS |
| <code>interpolated result is different from the initial state</code> | PASS |
| <code>interpolated result is different from the final state</code> | PASS |

<a id="on-11"></a>

### 11. ray.test

**PASS** · exit 0 · 26 TAP results · 26 passed · E1 · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/ray
```


| Case | Result |
|---|---|
| <code>initializing origin to null sets it to (0, 0, 0)</code> | PASS |
| <code>initializing direction to null uses a zero vector</code> | PASS |
| <code>querying a distance of 0 to return the origin</code> | PASS |
| <code>querying a negative distance to return a point behind the origin</code> | PASS |
| <code>querying a positive distance to return a point on the ray</code> | PASS |
| <code>closest approach from (0, 0, 0) to be sqrt(3)</code> | PASS |
| <code>closest approach on the origin of the ray to be zero</code> | PASS |
| <code>closest approach from (0, 0, 50) to be sqrt(2)</code> | PASS |
| <code>closest point behind the origin is the origin</code> | PASS |
| <code>closest point in front of the ray to be on the ray</code> | PASS |
| <code>closest point on the ray to be the same point</code> | PASS |
| <code>transforming a ray with an identity matrix does not change the ray</code> | PASS |
| <code>transforming a ray on the Z axis with a rotation on the Z axis does not change the ray</code> | PASS |
| <code>no intersection if ray's direction is zero</code> | PASS |
| <code>intersection with backside faces</code> | PASS |
| <code>intersection without backside faces</code> | PASS |
| <code>intersection distance to be valid</code> | PASS |
| <code>intersection kind should be NONE</code> | PASS |
| <code>intersection kind should still be NONE</code> | PASS |
| <code>intersection kind should be ENTER</code> | PASS |
| <code>intersection kind should still be ENTER</code> | PASS |
| <code>picking left of the box should not be in the box</code> | PASS |
| <code>picking right of the box should not be in the box</code> | PASS |
| <code>picking above the box should not be in the box</code> | PASS |
| <code>picking below the box should not be in the box</code> | PASS |
| <code>picking in the box should be a hit</code> | PASS |

<a id="on-12"></a>

### 12. rect.test

**PASS** · exit 0 · 69 TAP results · 69 passed · E1 · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/rect
```


Case results · [1–69](cases/x86_64-on-12-1.md)

<a id="on-13"></a>

### 13. simd.test

**PASS** · exit 0 · 35 TAP results · 35 passed · E1 · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/simd
```


| Case | Result |
|---|---|
| <code>dup_4f() to work with an array</code> | PASS |
| <code>dup_4f() to work with a structure</code> | PASS |
| <code>dup_3f() to work with an array</code> | PASS |
| <code>dup_3f() to work with a structure</code> | PASS |
| <code>dup_2f() to work with an array</code> | PASS |
| <code>dup_2f() to work with a structure</code> | PASS |
| <code>to be equal to itself</code> | PASS |
| <code>two vectors with the same values to be equal</code> | PASS |
| <code>two different vectors to be different</code> | PASS |
| <code>two different vectors to not be equal</code> | PASS |
| <code>a &lt; b to be true if all components satisfy the order relation</code> | PASS |
| <code>a &lt; b to be false if any component does not satify the order relation</code> | PASS |
| <code>a ≤ b to be true if all components satisfy the order relation</code> | PASS |
| <code>a ≤ b to be false if any component does not satify the order relation</code> | PASS |
| <code>a ≤ b to be true if all components satisfy the order relation</code> | PASS |
| <code>a ≤ b to be false if any component does not satify the order relation</code> | PASS |
| <code>a ≤ b to be true if all components satisfy the order relation</code> | PASS |
| <code>a ≤ b to be false if any component does not satify the order relation</code> | PASS |
| <code>dot2() to compute the dot product of the first 2 components</code> | PASS |
| <code>dot3() to compute the dot product of the first 3 components</code> | PASS |
| <code>dot4() to compute the dot product of all four components</code> | PASS |
| <code>min() to return the minimum of each component</code> | PASS |
| <code>min_val() to put the minimum value in the X component</code> | PASS |
| <code>max() to return the maximum of each component</code> | PASS |
| <code>max_val() to put the maximum value in the X component</code> | PASS |
| <code>reciprocal() to return the reciprocal of the X component</code> | PASS |
| <code>reciprocal() to return the reciprocal of the Y component</code> | PASS |
| <code>reciprocal() to return the reciprocal of the Z component</code> | PASS |
| <code>reciprocal() to return the reciprocal of the W component</code> | PASS |
| <code>reciprocal() to return the approximate reciprocal of the X component</code> | PASS |
| <code>reciprocal() to return the approximate reciprocal of the Y component</code> | PASS |
| <code>reciprocal() to return the approximate reciprocal of the Z component</code> | PASS |
| <code>reciprocal() to return the approximate reciprocal of the W component</code> | PASS |
| <code>reciprocal() to return positive infinity in the X component</code> | PASS |
| <code>reciprocal() to return negative infinity in the Y component</code> | PASS |

<a id="on-14"></a>

### 14. size.test

**PASS** · exit 0 · 17 TAP results · 17 passed · E1 · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/size
```


| Case | Result |
|---|---|
| <code>graphene_size_init() does not return null</code> | PASS |
| <code>graphene_size_init() sets the width</code> | PASS |
| <code>graphene_size_init() sets the height</code> | PASS |
| <code>graphene_size_zero() to not be null</code> | PASS |
| <code>graphene_size_zero().width is zero</code> | PASS |
| <code>graphene_size_zero().height is zero</code> | PASS |
| <code>graphene_size_zero() to return the same pointer</code> | PASS |
| <code>graphene_size_zero() to return its own pointer</code> | PASS |
| <code>graphene_size_zero() to match a zero size</code> | PASS |
| <code>graphene_size_equal() works on the same pointer</code> | PASS |
| <code>graphene_size_equal() works when b is null</code> | PASS |
| <code>graphene_size_equal() works when a is null</code> | PASS |
| <code>graphene_size_scale() changes the width</code> | PASS |
| <code>graphene_size_scale() changes the height</code> | PASS |
| <code>lerp(a, b, 0.0) = a</code> | PASS |
| <code>lerp(a, b, 0.5) = half</code> | PASS |
| <code>lerp(a, b, 1.0) = b</code> | PASS |

<a id="on-15"></a>

### 15. sphere.test

**PASS** · exit 0 · 17 TAP results · 17 passed · E1 · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/sphere
```


| Case | Result |
|---|---|
| <code>alloc to not return null</code> | PASS |
| <code>unit sphere not to be empty</code> | PASS |
| <code>init to set the center</code> | PASS |
| <code>init to set the radius</code> | PASS |
| <code>null center to be the origin</code> | PASS |
| <code>unit sphere to contain origin</code> | PASS |
| <code>unit sphere to contain x=1</code> | PASS |
| <code>unit sphere to contain y=-1</code> | PASS |
| <code>unit sphere to contain z=1</code> | PASS |
| <code>unit sphere to not contain (1, 1, 1)</code> | PASS |
| <code>bounding box for a unit sphere centered in (1, 1, 1) is (0, 2)</code> | PASS |
| <code>bounding box for degenerate sphere is degenerate box</code> | PASS |
| <code>distance of unit sphere from (0, 0, 0) is 0.7320</code> | PASS |
| <code>distance of unit sphere from (1, 1, 1) is -1</code> | PASS |
| <code>translating a unit sphere from (1, 1, 1) by -1 puts it at (0, 0, 0)</code> | PASS |
| <code>sphere with a radius of zero is empty</code> | PASS |
| <code>unit sphere is not empty</code> | PASS |

<a id="on-16"></a>

### 16. triangle.test

**PASS** · exit 0 · 56 TAP results · 56 passed · E1 · UID 2000 · <code>entry-00015.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/triangle
```


| Case | Result |
|---|---|
| <code>triangle.a to match first point</code> | PASS |
| <code>triangle.b to match second point</code> | PASS |
| <code>triangle.c to match third point</code> | PASS |
| <code>a unit triangle to have an area of 2</code> | PASS |
| <code>triangle.a to be 0 when initialized to NULL</code> | PASS |
| <code>triangle.b to be 0 when initialized to NULL</code> | PASS |
| <code>triangle.c to be 0 when initialized to NULL</code> | PASS |
| <code>degenerate triangle to have an area of zero</code> | PASS |
| <code>triangle.a to match first vector</code> | PASS |
| <code>triangle.b to match second vector</code> | PASS |
| <code>triangle.c to match third vector</code> | PASS |
| <code>a unit triangle to have an area of 2</code> | PASS |
| <code>triangle.a to be 0 when initialized to NULL</code> | PASS |
| <code>triangle.b to be 0 when initialized to NULL</code> | PASS |
| <code>triangle.c to be 0 when initialized to NULL</code> | PASS |
| <code>degenerate triangle to have an area of zero</code> | PASS |
| <code>triangle.a to match first vector</code> | PASS |
| <code>triangle.b to match second vector</code> | PASS |
| <code>triangle.c to match third vector</code> | PASS |
| <code>a unit triangle to have an area of 2</code> | PASS |
| <code>triangle contains (0, 0, 0)</code> | PASS |
| <code>triangle does not contain (1, 1, 1)</code> | PASS |
| <code>triangle contains its midpoint</code> | PASS |
| <code>degenerate triangle point A sits on the triangle's plane</code> | PASS |
| <code>degenerate triangle point B sits on the triangle's plane</code> | PASS |
| <code>degenerate triangle point C sits on the triangle's plane</code> | PASS |
| <code>degenerate triangle normal is zero vector</code> | PASS |
| <code>degenerate triangle normal is equal to the plane normal</code> | PASS |
| <code>unit triangle point A sits on the triangle's plane</code> | PASS |
| <code>unit triangle point B sits on the triangle's plane</code> | PASS |
| <code>unit triangle point C sits on the triangle's plane</code> | PASS |
| <code>unit triangle normal is equal to the plane normal</code> | PASS |
| <code>triangle point A sits on the triangle's plane</code> | PASS |
| <code>triangle point B sits on the triangle's plane</code> | PASS |
| <code>triangle point C sits on the triangle's plane</code> | PASS |
| <code>triangle normal is equal to the plane normal</code> | PASS |
| <code>barycoords for unit triangle point A to exist</code> | PASS |
| <code>barycoords for unit triangle point A to be (0, 0)</code> | PASS |
| <code>barycoords for unit triangle point B to exist</code> | PASS |
| <code>barycoords for unit triangle point B to be (0, 1)</code> | PASS |
| <code>barycoords for unit triangle point C to exist</code> | PASS |
| <code>barycoords for unit triangle point C to be (1, 0)</code> | PASS |
| <code>barycoords for inside point (0.5, 0, 0) to exists</code> | PASS |
| <code>barycoords for inside point (0.5, 0, 0) to be (0, 0.5)</code> | PASS |
| <code>barycoords for inside point (0.5, 0.5, 0) to exists</code> | PASS |
| <code>barycoords for inside point (0.5, 0.5, 0) to be (0.5, 0)</code> | PASS |
| <code>barycoords for inside point (1, 0.5, 0) to exists</code> | PASS |
| <code>barycoords for inside point (1, 0.5, 0) to be (0.5, 0.5)</code> | PASS |
| <code>barycoords for outside point (2, 1, 0) to exists</code> | PASS |
| <code>barycoords for outside point (2, 1, 0) to be (1, 1)</code> | PASS |
| <code>barycoords for outside point (-1, 0, 0) to exists</code> | PASS |
| <code>barycoords for outside point (-1, 0, 0) to be (0, -1)</code> | PASS |
| <code>barycoords for point outside triangle plane to exist</code> | PASS |
| <code>barycoords for point outside triangle plane to be (0, 0)</code> | PASS |
| <code>area of unit triangle constructed counterclockwise to be 0.5</code> | PASS |
| <code>area of unit triangle constructed clockwise to be 0.5</code> | PASS |

<a id="on-17"></a>

### 17. vec2.test

**PASS** · exit 0 · 37 TAP results · 37 passed · E1 · UID 2000 · <code>entry-00016.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/vec2
```


| Case | Result |
|---|---|
| <code>zero() vec2 to not be null</code> | PASS |
| <code>zero() to return the same pointer</code> | PASS |
| <code>zero().x to be 0</code> | PASS |
| <code>zero().y to be 0</code> | PASS |
| <code>length(zero()) to be 0</code> | PASS |
| <code>one() to not return null</code> | PASS |
| <code>one() to return the same pointer</code> | PASS |
| <code>one().x to be 1</code> | PASS |
| <code>one().y to be 1</code> | PASS |
| <code>x_axis() to not return null</code> | PASS |
| <code>x_axis() to return the same pointer</code> | PASS |
| <code>x_axis().x to be 1</code> | PASS |
| <code>y_axis() to not return null</code> | PASS |
| <code>y_axis() to return the same pointer</code> | PASS |
| <code>y_axis().y to be 1</code> | PASS |
| <code>init() to initialize x component</code> | PASS |
| <code>init() to initialize y component</code> | PASS |
| <code>init_from_vec2() to initialize x component</code> | PASS |
| <code>init_from_vec2() to initialize y component</code> | PASS |
| <code>init_from_float() to initialize x component</code> | PASS |
| <code>init_from_float() to initialize y component</code> | PASS |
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
| <code>a vector to be equal to itself</code> | PASS |
| <code>a vector not to be equal to null</code> | PASS |
| <code>null not to be equal to a vector</code> | PASS |
| <code>two different vectors to not be equal</code> | PASS |

<a id="on-18"></a>

### 18. vec3.test

**PASS** · exit 0 · 51 TAP results · 51 passed · E1 · UID 2000 · <code>entry-00017.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/vec3
```


| Case | Result |
|---|---|
| <code>zero() vec3 to not be null</code> | PASS |
| <code>zero() to return the same pointer</code> | PASS |
| <code>zero().x to be 0</code> | PASS |
| <code>zero().y to be 0</code> | PASS |
| <code>zero().z to be 0</code> | PASS |
| <code>length(zero()) to be 0</code> | PASS |
| <code>one() to not return null</code> | PASS |
| <code>one() to return the same pointer</code> | PASS |
| <code>one().x to be 1</code> | PASS |
| <code>one().y to be 1</code> | PASS |
| <code>one().z to be 1</code> | PASS |
| <code>x_axis() to not return null</code> | PASS |
| <code>x_axis() to return the same pointer</code> | PASS |
| <code>x_axis().x to be 1</code> | PASS |
| <code>y_axis() to not return null</code> | PASS |
| <code>y_axis() to return the same pointer</code> | PASS |
| <code>y_axis().y to be 1</code> | PASS |
| <code>z_axis() to not return null</code> | PASS |
| <code>z_axis() to return the same pointer</code> | PASS |
| <code>z_axis().z to be 1</code> | PASS |
| <code>init() to initialize x component</code> | PASS |
| <code>init() to initialize y component</code> | PASS |
| <code>init() to initialize z component</code> | PASS |
| <code>init_from_vec3() to initialize x component</code> | PASS |
| <code>init_from_vec3() to initialize y component</code> | PASS |
| <code>init_from_vec3() to initialize z component</code> | PASS |
| <code>init_from_float() to initialize x component</code> | PASS |
| <code>init_from_float() to initialize y component</code> | PASS |
| <code>init_from_float() to initialize z component</code> | PASS |
| <code>roundtrip between init_from_float() and to_float()</code> | PASS |
| <code>add() to subtract each component</code> | PASS |
| <code>sub() to subtract each component</code> | PASS |
| <code>mul() to multiply each component</code> | PASS |
| <code>divide() to divide each component</code> | PASS |
| <code>dot() to compute the dot product of all component</code> | PASS |
| <code>cross() to compute the cross product of all component</code> | PASS |
| <code>scale() to scale every component</code> | PASS |
| <code>negate() to flip the sign on every component</code> | PASS |
| <code>length() to be the square distance on all components</code> | PASS |
| <code>normalize() to scale components with the inverse of the length</code> | PASS |
| <code>min() to return the minimum value in each channel</code> | PASS |
| <code>max() to return the maximum value in each channel</code> | PASS |
| <code>get_xy() to use the first two components</code> | PASS |
| <code>get_xy0() to use the first two components, and set the third to 0</code> | PASS |
| <code>get_xyz0() to use all three components, and set the fourth to 0</code> | PASS |
| <code>get_xyz1() to use all three components, and set the fourth to 1</code> | PASS |
| <code>get_xyzw() to use all three components, and set the fourth to the w argument</code> | PASS |
| <code>a vector to be equal to itself</code> | PASS |
| <code>a vector not to be equal to null</code> | PASS |
| <code>null not to be equal to a vector</code> | PASS |
| <code>two different vectors to not be equal</code> | PASS |

<a id="on-19"></a>

### 19. vec4.test

**PASS** · exit 0 · 63 TAP results · 63 passed · E1 · UID 2000 · <code>entry-00018.log</code>

```sh
/usr/libexec/installed-tests/graphene-1.0/vec4
```


Case results · [1–63](cases/x86_64-on-19-1.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/graphene-1.10.8-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/graphene-devel-1.10.8-4.1.nor.it20261201on.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' graphene graphene-devel
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V graphene graphene-devel
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgraphene-1.0.so.0'"'"'); print("library load OK")'
```

</details>
