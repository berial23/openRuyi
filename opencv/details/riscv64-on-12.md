# opencv · riscv64 · ON

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99",
    "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
    "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
  }
}
```

</details>

<a id="on-12"></a>

## 12. opencv_test_ptcloud · 675 passed

Point cloud operations.

```sh
/usr/bin/opencv_test_ptcloud
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 675 tests from 33 test cases.
[----------] Global test environment set-up.
[----------] 4 tests from Viz3D
[ RUN      ] Viz3D.grid_tick_step
[       OK ] Viz3D.grid_tick_step (2 ms)
[ RUN      ] Viz3D.render_scene_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_scene_smoke (0 ms)
[ RUN      ] Viz3D.render_splats_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_splats_smoke (0 ms)
[ RUN      ] Viz3D.render_single_splat
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_single_splat (0 ms)
[----------] 4 tests from Viz3D (2 ms total)

[----------] 13 tests from Splat
[ RUN      ] Splat.covariance_identity
[       OK ] Splat.covariance_identity (0 ms)
[ RUN      ] Splat.covariance_scale_and_normalization
[       OK ] Splat.covariance_scale_and_normalization (0 ms)
[ RUN      ] Splat.covariance_rotation
[       OK ] Splat.covariance_rotation (0 ms)
[ RUN      ] Splat.covariance_symmetric
[       OK ] Splat.covariance_symmetric (0 ms)
[ RUN      ] Splat.decode_activations
[       OK ] Splat.decode_activations (0 ms)
[ RUN      ] Splat.sort_far_to_near
[       OK ] Splat.sort_far_to_near (1 ms)
[ RUN      ] Splat.sort_by_view_depth_not_distance
[       OK ] Splat.sort_by_view_depth_not_distance (0 ms)
[ RUN      ] Splat.depth_column_matches_row_vector_transform
[       OK ] Splat.depth_column_matches_row_vector_transform (0 ms)
[ RUN      ] Splat.load_ply
[       OK ] Splat.load_ply (0 ms)
[ RUN      ] Splat.load_ply_rejects_plain_cloud
[ERROR:0@0.015] global io_ply.cpp:480 readNamedProperties Vertex property f_dc_0 is not present in the file
[ERROR:0@0.015] global load_point_cloud.cpp:112 loadGaussianSplats '/tmp/__opencv_temp.YdCvSK.plain.ply' is not a 3D Gaussian Splatting PLY file
[       OK ] Splat.load_ply_rejects_plain_cloud (0 ms)
[ RUN      ] Splat.load_ply_rejects_huge_vertex_count
[ERROR:0@0.015] global io_ply.cpp:487 readNamedProperties PLY vertex count 4294967297 is too large
[ERROR:0@0.015] global load_point_cloud.cpp:112 loadGaussianSplats '/tmp/__opencv_temp.MpZjKI.huge.ply' is not a 3D Gaussian Splatting PLY file
[       OK ] Splat.load_ply_rejects_huge_vertex_count (0 ms)
[ RUN      ] Splat.load_splat
[       OK ] Splat.load_splat (1 ms)
[ RUN      ] Splat.load_splat_rejects_partial_record
[ERROR:0@0.016] global io_splat.cpp:32 readSplatFile '/tmp/__opencv_temp.124cWa.partial.splat' is not a .splat file: size 40 is not a positive multiple of 32
[       OK ] Splat.load_splat_rejects_partial_record (0 ms)
[----------] 13 tests from Splat (3 ms total)

[----------] 5 tests from SLAM_VisualOdometry
[ RUN      ] SLAM_VisualOdometry.create_validates_arguments
[       OK ] SLAM_VisualOdometry.create_validates_arguments (0 ms)
[ RUN      ] SLAM_VisualOdometry.bootstrap_initializes_map
[       OK ] SLAM_VisualOdometry.bootstrap_initializes_map (94 ms)
[ RUN      ] SLAM_VisualOdometry.tracks_after_bootstrap
[       OK ] SLAM_VisualOdometry.tracks_after_bootstrap (99 ms)
[ RUN      ] SLAM_VisualOdometry.promotes_keyframes_during_tracking
[       OK ] SLAM_VisualOdometry.promotes_keyframes_during_tracking (131 ms)
[ RUN      ] SLAM_VisualOdometry.reset_clears_state
[       OK ] SLAM_VisualOdometry.reset_clears_state (92 ms)
[----------] 5 tests from SLAM_VisualOdometry (416 ms total)

[----------] 1 test from Volume
[ RUN      ] Volume.issue_29763
[       OK ] Volume.issue_29763 (17 ms)
[----------] 1 test from Volume (17 ms total)

[----------] 2 tests from RGBD_DepthRegistration
[ RUN      ] RGBD_DepthRegistration.compute
[       OK ] RGBD_DepthRegistration.compute (74 ms)
[ RUN      ] RGBD_DepthRegistration.issue_2234
[       OK ] RGBD_DepthRegistration.issue_2234 (2 ms)
[----------] 2 tests from RGBD_DepthRegistration (76 ms total)

[----------] 6 tests from Ptcloud_BPA
[ RUN      ] Ptcloud_BPA.reconstructs_sphere
[       OK ] Ptcloud_BPA.reconstructs_sphere (187 ms)
[ RUN      ] Ptcloud_BPA.explicit_radii
[       OK ] Ptcloud_BPA.explicit_radii (175 ms)
[ RUN      ] Ptcloud_BPA.mean_spacing_grid
[       OK ] Ptcloud_BPA.mean_spacing_grid (5 ms)
[ RUN      ] Ptcloud_BPA.manifold_on_noisy_sphere
[       OK ] Ptcloud_BPA.manifold_on_noisy_sphere (505 ms)
[ RUN      ] Ptcloud_BPA.empty_and_tiny
[       OK ] Ptcloud_BPA.empty_and_tiny (1 ms)
[ RUN      ] Ptcloud_BPA.three_points_no_miniflann_assert
[       OK ] Ptcloud_BPA.three_points_no_miniflann_assert (0 ms)
[----------] 6 tests from Ptcloud_BPA (874 ms total)

[----------] 4 tests from Ptcloud_Bounds
[ RUN      ] Ptcloud_Bounds.aabb_known_box
[       OK ] Ptcloud_Bounds.aabb_known_box (0 ms)
[ RUN      ] Ptcloud_Bounds.obb_recovers_rotated_box
[       OK ] Ptcloud_Bounds.obb_recovers_rotated_box (0 ms)
[ RUN      ] Ptcloud_Bounds.sphere_encloses_all
[       OK ] Ptcloud_Bounds.sphere_encloses_all (0 ms)
[ RUN      ] Ptcloud_Bounds.empty_and_tiny
[       OK ] Ptcloud_Bounds.empty_and_tiny (0 ms)
[----------] 4 tests from Ptcloud_Bounds (0 ms total)

[----------] 3 tests from Ptcloud_Normals
[ RUN      ] Ptcloud_Normals.orient_to_viewpoint
[       OK ] Ptcloud_Normals.orient_to_viewpoint (17 ms)
[ RUN      ] Ptcloud_Normals.consistent_on_sphere_is_outward
[       OK ] Ptcloud_Normals.consistent_on_sphere_is_outward (83 ms)
[ RUN      ] Ptcloud_Normals.empty_input
[       OK ] Ptcloud_Normals.empty_input (0 ms)
[----------] 3 tests from Ptcloud_Normals (100 ms total)

[----------] 4 tests from Ptcloud_OutlierRemoval
[ RUN      ] Ptcloud_OutlierRemoval.statistical_drops_isolated_points
[       OK ] Ptcloud_OutlierRemoval.statistical_drops_isolated_points (33 ms)
[ RUN      ] Ptcloud_OutlierRemoval.radius_drops_isolated_points
[       OK ] Ptcloud_OutlierRemoval.radius_drops_isolated_points (12 ms)
[ RUN      ] Ptcloud_OutlierRemoval.empty_input
[       OK ] Ptcloud_OutlierRemoval.empty_input (0 ms)
[ RUN      ] Ptcloud_OutlierRemoval.accepts_nx3_layout
[       OK ] Ptcloud_OutlierRemoval.accepts_nx3_layout (65 ms)
[----------] 4 tests from Ptcloud_OutlierRemoval (110 ms total)

[----------] 2 tests from PoseGraph
[ RUN      ] PoseGraph.sphereG2O
[       OK ] PoseGraph.sphereG2O (14921 ms)
[ RUN      ] PoseGraph.simple
[       OK ] PoseGraph.simple (4 ms)
[----------] 2 tests from PoseGraph (14925 ms total)

[----------] 1 test from PoseGraphMST
[ RUN      ] PoseGraphMST.optimization
[       OK ] PoseGraphMST.optimization (30921 ms)
[----------] 1 test from PoseGraphMST (30922 ms total)

[----------] 1 test from LevMarq
[ RUN      ] LevMarq.Rosenbrock
[       OK ] LevMarq.Rosenbrock (2 ms)
[----------] 1 test from LevMarq (2 ms total)

[----------] 13 tests from PointCloud
[ RUN      ] PointCloud.LoadPointCloudObj
[ WARN:0@47.458] global io_obj.cpp:180 readData Key mtllib not supported
[ WARN:0@47.458] global io_obj.cpp:180 readData Key o not supported
[ WARN:0@47.458] global io_obj.cpp:180 readData Key usemtl not supported
[ WARN:0@47.458] global io_obj.cpp:180 readData Key s not supported
[       OK ] PointCloud.LoadPointCloudObj (1 ms)
[ RUN      ] PointCloud.LoadObjNoNormals
[       OK ] PointCloud.LoadObjNoNormals (0 ms)
[ RUN      ] PointCloud.SaveObj
[       OK ] PointCloud.SaveObj (1 ms)
[ RUN      ] PointCloud.LoadSavePly
[       OK ] PointCloud.LoadSavePly (0 ms)
[ RUN      ] PointCloud.LoadSaveMeshObj
[       OK ] PointCloud.LoadSaveMeshObj (2 ms)
[ RUN      ] PointCloud.NonexistentFile
[ERROR:0@47.462] global io_obj.cpp:37 readData Impossible to open the file: /tmp/opencv-fixtures/opencv-extra/testdata/pointcloudio/fake.obj
[       OK ] PointCloud.NonexistentFile (0 ms)
[ RUN      ] PointCloud.LoadBadExtension
[ERROR:0@47.462] global load_point_cloud.cpp:59 loadPointCloud File extension 'fake' is not supported
[       OK ] PointCloud.LoadBadExtension (0 ms)
[ RUN      ] PointCloud.SaveBadExtension
[ERROR:0@47.462] global load_point_cloud.cpp:145 savePointCloud File extension 'fake' is not supported
[       OK ] PointCloud.SaveBadExtension (0 ms)
[ RUN      ] PointCloud.SaveEmptyVertices
[ WARN:0@47.462] global load_point_cloud.cpp:138 savePointCloud Have no vertices to save
[       OK ] PointCloud.SaveEmptyVertices (0 ms)
[ RUN      ] PointCloud.LoadPlyEmptyFormatLine
[ERROR:0@47.462] global io_ply.cpp:55 parseHeader Provided file doesn't have format
[       OK ] PointCloud.LoadPlyEmptyFormatLine (0 ms)
[ RUN      ] PointCloud.LoadPlyFormatLineNoSeparator
[ERROR:0@47.463] global io_ply.cpp:60 parseHeader Provided PLY file format is not supported
[       OK ] PointCloud.LoadPlyFormatLineNoSeparator (1 ms)
[ RUN      ] PointCloud.LoadPlyMalformedElementLine
[ERROR:0@47.463] global io_ply.cpp:114 parseHeader Element description has 1 words instead of at least 2
[       OK ] PointCloud.LoadPlyMalformedElementLine (0 ms)
[ RUN      ] PointCloud.LoadObjFaceExtraSlashFields
[       OK ] PointCloud.LoadObjFaceExtraSlashFields (0 ms)
[----------] 13 tests from PointCloud (5 ms total)

[----------] 4 tests from RGBD_Odometry_Rgb
[ RUN      ] RGBD_Odometry_Rgb.algorithmic
[       OK ] RGBD_Odometry_Rgb.algorithmic (10847 ms)
[ RUN      ] RGBD_Odometry_Rgb.UMats
[       OK ] RGBD_Odometry_Rgb.UMats (82 ms)
[ RUN      ] RGBD_Odometry_Rgb.prepareFrame
[       OK ] RGBD_Odometry_Rgb.prepareFrame (44 ms)
[ RUN      ] RGBD_Odometry_Rgb.processedDepth
[       OK ] RGBD_Odometry_Rgb.processedDepth (26 ms)
[----------] 4 tests from RGBD_Odometry_Rgb (10999 ms total)

[----------] 4 tests from RGBD_Odometry_ICP
[ RUN      ] RGBD_Odometry_ICP.algorithmic
[       OK ] RGBD_Odometry_ICP.algorithmic (15580 ms)
[ RUN      ] RGBD_Odometry_ICP.UMats
[       OK ] RGBD_Odometry_ICP.UMats (400 ms)
[ RUN      ] RGBD_Odometry_ICP.prepareFrame
[       OK ] RGBD_Odometry_ICP.prepareFrame (359 ms)
[ RUN      ] RGBD_Odometry_ICP.processedDepth
[       OK ] RGBD_Odometry_ICP.processedDepth (306 ms)
[----------] 4 tests from RGBD_Odometry_ICP (16645 ms total)

[----------] 4 tests from RGBD_Odometry_RgbdICP
[ RUN      ] RGBD_Odometry_RgbdICP.algorithmic
[       OK ] RGBD_Odometry_RgbdICP.algorithmic (21735 ms)
[ RUN      ] RGBD_Odometry_RgbdICP.UMats
[       OK ] RGBD_Odometry_RgbdICP.UMats (465 ms)
[ RUN      ] RGBD_Odometry_RgbdICP.prepareFrame
[       OK ] RGBD_Odometry_RgbdICP.prepareFrame (369 ms)
[ RUN      ] RGBD_Odometry_RgbdICP.processedDepth
[       OK ] RGBD_Odometry_RgbdICP.processedDepth (313 ms)
[----------] 4 tests from RGBD_Odometry_RgbdICP (22882 ms total)

[----------] 4 tests from RGBD_Odometry_FastICP
[ RUN      ] RGBD_Odometry_FastICP.algorithmic
[       OK ] RGBD_Odometry_FastICP.algorithmic (26074 ms)
[ RUN      ] RGBD_Odometry_FastICP.UMats
[       OK ] RGBD_Odometry_FastICP.UMats (490 ms)
[ RUN      ] RGBD_Odometry_FastICP.prepareFrame
[       OK ] RGBD_Odometry_FastICP.prepareFrame (357 ms)
[ RUN      ] RGBD_Odometry_FastICP.processedDepth
[       OK ] RGBD_Odometry_FastICP.processedDepth (308 ms)
[----------] 4 tests from RGBD_Odometry_FastICP (27230 ms total)

[----------] 4 tests from RGBD_Odometry_WarpFrame
[ RUN      ] RGBD_Odometry_WarpFrame.identity
[       OK ] RGBD_Odometry_WarpFrame.identity (23 ms)
[ RUN      ] RGBD_Odometry_WarpFrame.noRgb
[       OK ] RGBD_Odometry_WarpFrame.noRgb (19 ms)
[ RUN      ] RGBD_Odometry_WarpFrame.nansAreMasked
[       OK ] RGBD_Odometry_WarpFrame.nansAreMasked (34 ms)
[ RUN      ] RGBD_Odometry_WarpFrame.bigScale
[       OK ] RGBD_Odometry_WarpFrame.bigScale (34 ms)
[----------] 4 tests from RGBD_Odometry_WarpFrame (110 ms total)

[----------] 1 test from RGBD_DepthTo3D
[ RUN      ] RGBD_DepthTo3D.mask
[       OK ] RGBD_DepthTo3D.mask (12 ms)
[----------] 1 test from RGBD_DepthTo3D (12 ms total)

[----------] 4 tests from OctreeTest
[ RUN      ] OctreeTest.BasicFunctionTest
[       OK ] OctreeTest.BasicFunctionTest (14 ms)
[ RUN      ] OctreeTest.RadiusSearchTest
[       OK ] OctreeTest.RadiusSearchTest (13 ms)
[ RUN      ] OctreeTest.KNNSearchTest
[       OK ] OctreeTest.KNNSearchTest (14 ms)
[ RUN      ] OctreeTest.restoreTest
[       OK ] OctreeTest.restoreTest (21 ms)
[----------] 4 tests from OctreeTest (63 ms total)

[----------] 2 tests from RGBD_Plane
[ RUN      ] RGBD_Plane.regression2309ValgrindCheck
[       OK ] RGBD_Plane.regression2309ValgrindCheck (88 ms)
[ RUN      ] RGBD_Plane.regression_3channel_matches_4channel
[       OK ] RGBD_Plane.regression_3channel_matches_4channel (11 ms)
[----------] 2 tests from RGBD_Plane (99 ms total)

[----------] 2 tests from SLAM_Map
[ RUN      ] SLAM_Map.registers_and_clears
[       OK ] SLAM_Map.registers_and_clears (0 ms)
[ RUN      ] SLAM_Map.wires_and_removes_observations
[       OK ] SLAM_Map.wires_and_removes_observations (0 ms)
[----------] 2 tests from SLAM_Map (0 ms total)

[----------] 96 tests from Volume/VolumeTestFixture
[ RUN      ] Volume/VolumeTestFixture.valid_points/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/0 (275 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/1 (273 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/2 (272 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/3 (272 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/4 (1127 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/5 (1123 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/6 (1122 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/7 (1122 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/8 (307 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/9 (301 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/10 (303 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/11 (301 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/12 (1282 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/13 (1284 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/14 (1280 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/15 (1284 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/16 (273 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/17 (272 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/18 (274 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/19 (273 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/20 (1118 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/21 (1126 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.valid_points/22 (1123 ms)
[ RUN      ] Volume/VolumeTestFixture.valid_points/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.valid_points/23 (1125 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/0 (210 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/1 (208 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/2 (209 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/3 (208 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/4 (699 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/5 (700 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/6 (707 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/7 (698 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/8 (227 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/9 (236 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/10 (228 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/11 (232 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/12 (844 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/13 (839 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/14 (846 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/15 (847 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/16 (211 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/17 (211 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/18 (209 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/19 (208 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/20 (699 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/21 (697 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/22 (695 ms)
[ RUN      ] Volume/VolumeTestFixture.raycast_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.raycast_normals/23 (702 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/0 (111 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/1 (112 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/2 (110 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/3 (110 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/4 (277 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/5 (276 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/6 (274 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/7 (275 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/8 (115 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/9 (115 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/10 (117 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/11 (117 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/12 (412 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/13 (429 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/14 (445 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/15 (450 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/16 (119 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/17 (116 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/18 (121 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/19 (127 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/20 (280 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/21 (276 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/22 (276 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_points_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_points_normals/23 (276 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/0 (111 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/1 (111 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/2 (111 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/3 (111 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/4 (1565 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/5 (1565 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/6 (1564 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/7 (1567 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/8 (115 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/9 (115 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/10 (116 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/11 (123 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/12 (1719 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/13 (1704 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/14 (1706 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/15 (1709 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/16 (112 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/17 (111 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/18 (110 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/19 (109 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/20 (1565 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/21 (1559 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/22 (1563 ms)
[ RUN      ] Volume/VolumeTestFixture.fetch_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)
[       OK ] Volume/VolumeTestFixture.fetch_normals/23 (1569 ms)
[----------] 96 tests from Volume/VolumeTestFixture (55156 ms total)

[----------] 3 tests from Volume/StaticVolumeBoundingBox
[ RUN      ] Volume/StaticVolumeBoundingBox.staticBoundingBox/0, where GetParam() = (PlatformType::CPU, TSDF)
[       OK ] Volume/StaticVolumeBoundingBox.staticBoundingBox/0 (2 ms)
[ RUN      ] Volume/StaticVolumeBoundingBox.staticBoundingBox/1, where GetParam() = (PlatformType::CPU, ColorTSDF)
[       OK ] Volume/StaticVolumeBoundingBox.staticBoundingBox/1 (5 ms)
[ RUN      ] Volume/StaticVolumeBoundingBox.staticBoundingBox/2, where GetParam() = (PlatformType::GPU, TSDF)
[       OK ] Volume/StaticVolumeBoundingBox.staticBoundingBox/2 (2 ms)
[----------] 3 tests from Volume/StaticVolumeBoundingBox (9 ms total)

[----------] 4 tests from Volume/ReproduceVolPoseRotTest
[ RUN      ] Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/0, where GetParam() = (PlatformType::CPU, HashTSDF)
[       OK ] Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/0 (1669 ms)
[ RUN      ] Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/1, where GetParam() = (PlatformType::CPU, ColorHashTSDF)
[       OK ] Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/1 (2157 ms)
[ RUN      ] Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/2, where GetParam() = (PlatformType::GPU, HashTSDF)
[       OK ] Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/2 (1671 ms)
[ RUN      ] Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/3, where GetParam() = (PlatformType::GPU, ColorHashTSDF)
[       OK ] Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/3 (2150 ms)
[----------] 4 tests from Volume/ReproduceVolPoseRotTest (7647 ms total)

[----------] 8 tests from Volume/BoundingBoxEnableGrowthTest
[ RUN      ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/0, where GetParam() = (PlatformType::CPU, Growth::OFF, HashTSDF)
[       OK ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/0 (754 ms)
[ RUN      ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/1, where GetParam() = (PlatformType::CPU, Growth::OFF, ColorHashTSDF)
[       OK ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/1 (1077 ms)
[ RUN      ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/2, where GetParam() = (PlatformType::CPU, Growth::ON, HashTSDF)
[       OK ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/2 (972 ms)
[ RUN      ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/3, where GetParam() = (PlatformType::CPU, Growth::ON, ColorHashTSDF)
[       OK ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/3 (1324 ms)
[ RUN      ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/4, where GetParam() = (PlatformType::GPU, Growth::OFF, HashTSDF)
[       OK ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/4 (756 ms)
[ RUN      ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/5, where GetParam() = (PlatformType::GPU, Growth::OFF, ColorHashTSDF)
[       OK ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/5 (1079 ms)
[ RUN      ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/6, where GetParam() = (PlatformType::GPU, Growth::ON, HashTSDF)
[       OK ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/6 (974 ms)
[ RUN      ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/7, where GetParam() = (PlatformType::GPU, Growth::ON, ColorHashTSDF)
[       OK ] Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/7 (1322 ms)
[----------] 8 tests from Volume/BoundingBoxEnableGrowthTest (8412 ms total)

[----------] 4 tests from Volume/HugeSceneGrowthTest
[ RUN      ] Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/0, where GetParam() = (PlatformType::CPU, HashTSDF)
[       OK ] Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/0 (1317 ms)
[ RUN      ] Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/1, where GetParam() = (PlatformType::CPU, ColorHashTSDF)
[       OK ] Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/1 (2085 ms)
[ RUN      ] Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/2, where GetParam() = (PlatformType::GPU, HashTSDF)
[       OK ] Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/2 (1310 ms)
[ RUN      ] Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/3, where GetParam() = (PlatformType::GPU, ColorHashTSDF)
[       OK ] Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/3 (2086 ms)
[----------] 4 tests from Volume/HugeSceneGrowthTest (6811 ms total)

[----------] 85 tests from Rendering/RenderingTest
[ RUN      ] Rendering/RenderingTest.noArrays/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)
[ WARN:0@203.543] global matrix_expressions.cpp:1325 assign OpenCV/MatExpr: processing of multi-channel arrays might be changed in the future: https://github.com/opencv/opencv/issues/16739
[       OK ] Rendering/RenderingTest.noArrays/0 (6 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/1 (5 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/2 (5 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/3 (20 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/4 (5 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/5 (5 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/6 (5 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/7 (5 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/8 (5 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/9 (10 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/10 (7 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/11 (5 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/12 (33 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/13 (55 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/14 (385 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/15 (190 ms)
[ RUN      ] Rendering/RenderingTest.noArrays/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.noArrays/16 (228 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/0 (5 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/1 (4 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/2 (5 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/3 (18 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/4 (5 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/5 (5 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/6 (4 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/7 (5 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/8 (4 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/9 (7 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/10 (6 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/11 (3 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/12 (29 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/13 (46 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/14 (60 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/15 (149 ms)
[ RUN      ] Rendering/RenderingTest.floatParams/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.floatParams/16 (183 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/0 (4 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/1 (4 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/2 (3 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/3 (17 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/4 (11 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/5 (5 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/6 (4 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/7 (4 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/8 (4 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/9 (7 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/10 (5 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/11 (3 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/12 (28 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/13 (34 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/14 (32 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/15 (90 ms)
[ RUN      ] Rendering/RenderingTest.accuracy/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.accuracy/16 (103 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/0 (6 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/1 (5 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/2 (5 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/3 (21 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/4 (5 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/5 (6 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/6 (5 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/7 (5 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/8 (5 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/9 (8 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/10 (6 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/11 (5 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/12 (32 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/13 (50 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/14 (64 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/15 (148 ms)
[ RUN      ] Rendering/RenderingTest.keepDrawnData/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.keepDrawnData/16 (185 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/0 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/1 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/2 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/3 (11 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/4 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/5 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/6 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/7 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/8 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/9 (5 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/10 (4 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/11 (3 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/12 (21 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/13 (32 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/14 (47 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/15 (112 ms)
[ RUN      ] Rendering/RenderingTest.glCompatibleDepth/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)
[       OK ] Rendering/RenderingTest.glCompatibleDepth/16 (160 ms)
[----------] 85 tests from Rendering/RenderingTest (2938 ms total)

[----------] 6 tests from PointCloud/PlyTest
[ RUN      ] PointCloud/PlyTest.LoadSaveMesh/0, where GetParam() = "pointcloudio/orig.ply"
[       OK ] PointCloud/PlyTest.LoadSaveMesh/0 (1 ms)
[ RUN      ] PointCloud/PlyTest.LoadSaveMesh/1, where GetParam() = "pointcloudio/orig_ascii_fidx.ply"
[       OK ] PointCloud/PlyTest.LoadSaveMesh/1 (0 ms)
[ RUN      ] PointCloud/PlyTest.LoadSaveMesh/2, where GetParam() = "pointcloudio/orig_bin_fidx.ply"
[       OK ] PointCloud/PlyTest.LoadSaveMesh/2 (1 ms)
[ RUN      ] PointCloud/PlyTest.LoadSaveMesh/3, where GetParam() = "pointcloudio/orig_ascii_vidx.ply"
[       OK ] PointCloud/PlyTest.LoadSaveMesh/3 (1 ms)
[ RUN      ] PointCloud/PlyTest.LoadSaveMesh/4, where GetParam() = "pointcloudio/orig_bin.ply"
[       OK ] PointCloud/PlyTest.LoadSaveMesh/4 (1 ms)
[ RUN      ] PointCloud/PlyTest.LoadSaveMesh/5, where GetParam() = "viz/dragon.ply"
[       OK ] PointCloud/PlyTest.LoadSaveMesh/5 (1041 ms)
[----------] 6 tests from PointCloud/PlyTest (1045 ms total)

[----------] 5 tests from RGBD_Odometry/WarpFrameInputs
[ RUN      ] RGBD_Odometry/WarpFrameInputs.checkTypes/0, where GetParam() = (2, 64)
[       OK ] RGBD_Odometry/WarpFrameInputs.checkTypes/0 (35 ms)
[ RUN      ] RGBD_Odometry/WarpFrameInputs.checkTypes/1, where GetParam() = (5, 64)
[       OK ] RGBD_Odometry/WarpFrameInputs.checkTypes/1 (34 ms)
[ RUN      ] RGBD_Odometry/WarpFrameInputs.checkTypes/2, where GetParam() = (6, 64)
[       OK ] RGBD_Odometry/WarpFrameInputs.checkTypes/2 (38 ms)
[ RUN      ] RGBD_Odometry/WarpFrameInputs.checkTypes/3, where GetParam() = (5, 0)
[       OK ] RGBD_Odometry/WarpFrameInputs.checkTypes/3 (32 ms)
[ RUN      ] RGBD_Odometry/WarpFrameInputs.checkTypes/4, where GetParam() = (5, 96)
[       OK ] RGBD_Odometry/WarpFrameInputs.checkTypes/4 (35 ms)
[----------] 5 tests from RGBD_Odometry/WarpFrameInputs (174 ms total)

[----------] 320 tests from RGBD_Normals/NormalsRandomPlanes
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/0 (423 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/1 (420 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/2 (421 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/3 (421 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/4 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/5 (420 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/6 (418 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/7 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/8 (420 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/9 (418 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/10 (492 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/11 (472 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/12 (468 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/13 (465 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/14 (457 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/15 (441 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/16 (442 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/17 (462 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/18 (471 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/19 (461 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/20 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/21 (157 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/22 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/23 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/24 (159 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/25 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/26 (130 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/27 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/28 (159 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/29 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/30 (163 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/31 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/32 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/33 (135 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/34 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/35 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/36 (161 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/37 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/38 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/39 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/40 (270 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/41 (261 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/42 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/43 (259 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/44 (261 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/45 (262 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/46 (259 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/47 (261 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/48 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/49 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/50 (321 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/51 (339 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/52 (338 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/53 (338 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/54 (338 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/55 (340 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/56 (340 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/57 (338 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/58 (340 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/59 (341 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/60 (127 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/61 (150 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/62 (143 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/63 (126 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/64 (131 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/65 (121 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/66 (146 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/67 (117 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/68 (129 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/69 (141 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/70 (137 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/71 (135 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/72 (134 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/73 (129 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/74 (150 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/75 (135 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/76 (154 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/77 (146 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/78 (141 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane/79 (153 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/0 (422 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/1 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/2 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/3 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/4 (417 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/5 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/6 (418 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/7 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/8 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/9 (419 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/10 (455 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/11 (463 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/12 (463 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/13 (457 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/14 (458 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/15 (447 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/16 (451 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/17 (460 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/18 (464 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/19 (453 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/20 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/21 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/22 (160 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/23 (157 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/24 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/25 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/26 (149 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/27 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/28 (158 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/29 (159 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/30 (166 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/31 (161 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/32 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/33 (153 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/34 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/35 (161 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/36 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/37 (162 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/38 (161 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/39 (163 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/40 (268 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/41 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/42 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/43 (261 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/44 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/45 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/46 (266 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/47 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/48 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/49 (260 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/50 (321 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/51 (340 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/52 (339 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/53 (340 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/54 (339 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/55 (341 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/56 (337 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/57 (340 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/58 (340 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/59 (340 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/60 (136 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/61 (134 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/62 (132 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/63 (138 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/64 (133 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/65 (126 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/66 (140 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/67 (126 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/68 (135 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/69 (131 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/70 (149 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/71 (132 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/72 (139 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/73 (145 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/74 (146 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/75 (147 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/76 (138 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/77 (144 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/78 (147 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes/79 (154 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/0 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/1 (270 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/2 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/3 (271 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/4 (270 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/5 (268 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/6 (270 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/7 (272 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/8 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/9 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/10 (309 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/11 (309 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/12 (311 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/13 (313 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/14 (311 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/15 (313 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/16 (311 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/17 (312 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/18 (311 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/19 (311 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/20 (193 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/21 (180 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/22 (188 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/23 (180 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/24 (193 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/25 (1 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/26 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/27 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/28 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/29 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/30 (186 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/31 (193 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/32 (187 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/33 (174 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/34 (187 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/35 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/36 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/37 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/38 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/39 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/40 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/41 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/42 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/43 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/44 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/45 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/46 (105 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/47 (103 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/48 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/49 (103 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/50 (124 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/51 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/52 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/53 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/54 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/55 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/56 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/57 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/58 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/59 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/60 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/61 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/62 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/63 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/64 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/65 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/66 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/67 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/68 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/69 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/70 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/71 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/72 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/73 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/74 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/75 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/76 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/77 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/78 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check1plane16u/79 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/0 (268 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/1 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/2 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/3 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/4 (268 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/5 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/6 (269 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/7 (270 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/8 (270 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/9 (268 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/10 (300 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/11 (314 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/12 (313 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/13 (312 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/14 (313 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/15 (312 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/16 (313 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/17 (313 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/18 (313 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/19 (312 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/20 (200 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/21 (192 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/22 (198 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/23 (184 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/24 (186 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/25 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/26 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/27 (1 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/28 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/29 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/30 (189 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/31 (201 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/32 (189 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/33 (198 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/34 (210 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/35 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/36 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/37 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/38 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/39 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/40 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/41 (105 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/42 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/43 (105 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/44 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/45 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/46 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/47 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/48 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/49 (104 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/50 (124 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/51 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/52 (113 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/53 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/54 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/55 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/56 (113 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/57 (113 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/58 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/59 (114 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/60 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/61 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/62 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/63 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/64 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/65 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/66 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/67 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/68 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/69 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/70 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/71 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/72 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/73 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/74 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/75 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/76 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/77 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/78 (0 ms)
[ RUN      ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)
[     SKIP ] Not implemented for anything except LINEMOD with scale
[       OK ] RGBD_Normals/NormalsRandomPlanes.check3planes16u/79 (0 ms)
[----------] 320 tests from RGBD_Normals/NormalsRandomPlanes (62813 ms total)

[----------] 16 tests from RGBD_Normals/RenderedNormals
[ RUN      ] RGBD_Normals/RenderedNormals.check/0, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), true)
[ WARN:0@271.730] global matrix_expressions.cpp:1333 assign OpenCV/MatExpr: processing of multi-channel arrays might be changed in the future: https://github.com/opencv/opencv/issues/16739
[       OK ] RGBD_Normals/RenderedNormals.check/0 (1514 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/1, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), false)
[       OK ] RGBD_Normals/RenderedNormals.check/1 (1507 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/2, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), true)
[       OK ] RGBD_Normals/RenderedNormals.check/2 (1273 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/3, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), false)
[       OK ] RGBD_Normals/RenderedNormals.check/3 (1271 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/4, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), true)
[       OK ] RGBD_Normals/RenderedNormals.check/4 (1346 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/5, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), false)
[       OK ] RGBD_Normals/RenderedNormals.check/5 (1346 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/6, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), true)
[       OK ] RGBD_Normals/RenderedNormals.check/6 (1232 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/7, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), false)
[       OK ] RGBD_Normals/RenderedNormals.check/7 (1231 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/8, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), true)
[       OK ] RGBD_Normals/RenderedNormals.check/8 (1560 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/9, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), false)
[       OK ] RGBD_Normals/RenderedNormals.check/9 (1558 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/10, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), true)
[       OK ] RGBD_Normals/RenderedNormals.check/10 (1307 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/11, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), false)
[       OK ] RGBD_Normals/RenderedNormals.check/11 (1323 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/12, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), true)
[       OK ] RGBD_Normals/RenderedNormals.check/12 (1422 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/13, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), false)
[       OK ] RGBD_Normals/RenderedNormals.check/13 (1420 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/14, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), true)
[       OK ] RGBD_Normals/RenderedNormals.check/14 (1265 ms)
[ RUN      ] RGBD_Normals/RenderedNormals.check/15, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), false)
[       OK ] RGBD_Normals/RenderedNormals.check/15 (1247 ms)
[----------] 16 tests from RGBD_Normals/RenderedNormals (23552 ms total)

[----------] 40 tests from RGBD_Plane/RgbdPlaneGenerate
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/0, where GetParam() = (0, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/0 (107 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/1, where GetParam() = (0, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/1 (114 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/2, where GetParam() = (0, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/2 (390 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/3, where GetParam() = (0, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/3 (391 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/4, where GetParam() = (1, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/4 (108 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/5, where GetParam() = (1, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/5 (108 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/6, where GetParam() = (1, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/6 (389 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/7, where GetParam() = (1, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/7 (391 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/8, where GetParam() = (2, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/8 (107 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/9, where GetParam() = (2, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/9 (109 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/10, where GetParam() = (2, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/10 (388 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/11, where GetParam() = (2, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/11 (393 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/12, where GetParam() = (3, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/12 (107 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/13, where GetParam() = (3, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/13 (112 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/14, where GetParam() = (3, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/14 (388 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/15, where GetParam() = (3, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/15 (391 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/16, where GetParam() = (4, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/16 (107 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/17, where GetParam() = (4, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/17 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/18, where GetParam() = (4, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/18 (388 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/19, where GetParam() = (4, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/19 (395 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/20, where GetParam() = (5, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/20 (106 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/21, where GetParam() = (5, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/21 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/22, where GetParam() = (5, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/22 (396 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/23, where GetParam() = (5, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/23 (400 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/24, where GetParam() = (6, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/24 (106 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/25, where GetParam() = (6, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/25 (108 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/26, where GetParam() = (6, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/26 (391 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/27, where GetParam() = (6, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/27 (390 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/28, where GetParam() = (7, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/28 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/29, where GetParam() = (7, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/29 (108 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/30, where GetParam() = (7, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/30 (390 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/31, where GetParam() = (7, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/31 (392 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/32, where GetParam() = (8, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/32 (107 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/33, where GetParam() = (8, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/33 (109 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/34, where GetParam() = (8, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/34 (387 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/35, where GetParam() = (8, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/35 (392 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/36, where GetParam() = (9, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/36 (109 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/37, where GetParam() = (9, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/37 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/38, where GetParam() = (9, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/38 (392 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/39, where GetParam() = (9, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/39 (391 ms)
[----------] 40 tests from RGBD_Plane/RgbdPlaneGenerate (12035 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 143 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 143 tests
[==========] 675 tests from 33 test cases ran. (306084 ms total)
[  PASSED  ] 675 tests.
```

</details>

| Case | Result |
|---|---|
| `Viz3D.grid_tick_step` | PASS |
| `Viz3D.render_scene_smoke` | PASS |
| `Viz3D.render_splats_smoke` | PASS |
| `Viz3D.render_single_splat` | PASS |
| `Splat.covariance_identity` | PASS |
| `Splat.covariance_scale_and_normalization` | PASS |
| `Splat.covariance_rotation` | PASS |
| `Splat.covariance_symmetric` | PASS |
| `Splat.decode_activations` | PASS |
| `Splat.sort_far_to_near` | PASS |
| `Splat.sort_by_view_depth_not_distance` | PASS |
| `Splat.depth_column_matches_row_vector_transform` | PASS |
| `Splat.load_ply` | PASS |
| `Splat.load_ply_rejects_plain_cloud` | PASS |
| `Splat.load_ply_rejects_huge_vertex_count` | PASS |
| `Splat.load_splat` | PASS |
| `Splat.load_splat_rejects_partial_record` | PASS |
| `SLAM_VisualOdometry.create_validates_arguments` | PASS |
| `SLAM_VisualOdometry.bootstrap_initializes_map` | PASS |
| `SLAM_VisualOdometry.tracks_after_bootstrap` | PASS |
| `SLAM_VisualOdometry.promotes_keyframes_during_tracking` | PASS |
| `SLAM_VisualOdometry.reset_clears_state` | PASS |
| `Volume.issue_29763` | PASS |
| `RGBD_DepthRegistration.compute` | PASS |
| `RGBD_DepthRegistration.issue_2234` | PASS |
| `Ptcloud_BPA.reconstructs_sphere` | PASS |
| `Ptcloud_BPA.explicit_radii` | PASS |
| `Ptcloud_BPA.mean_spacing_grid` | PASS |
| `Ptcloud_BPA.manifold_on_noisy_sphere` | PASS |
| `Ptcloud_BPA.empty_and_tiny` | PASS |
| `Ptcloud_BPA.three_points_no_miniflann_assert` | PASS |
| `Ptcloud_Bounds.aabb_known_box` | PASS |
| `Ptcloud_Bounds.obb_recovers_rotated_box` | PASS |
| `Ptcloud_Bounds.sphere_encloses_all` | PASS |
| `Ptcloud_Bounds.empty_and_tiny` | PASS |
| `Ptcloud_Normals.orient_to_viewpoint` | PASS |
| `Ptcloud_Normals.consistent_on_sphere_is_outward` | PASS |
| `Ptcloud_Normals.empty_input` | PASS |
| `Ptcloud_OutlierRemoval.statistical_drops_isolated_points` | PASS |
| `Ptcloud_OutlierRemoval.radius_drops_isolated_points` | PASS |
| `Ptcloud_OutlierRemoval.empty_input` | PASS |
| `Ptcloud_OutlierRemoval.accepts_nx3_layout` | PASS |
| `PoseGraph.sphereG2O` | PASS |
| `PoseGraph.simple` | PASS |
| `PoseGraphMST.optimization` | PASS |
| `LevMarq.Rosenbrock` | PASS |
| `PointCloud.LoadPointCloudObj` | PASS |
| `PointCloud.LoadObjNoNormals` | PASS |
| `PointCloud.SaveObj` | PASS |
| `PointCloud.LoadSavePly` | PASS |
| `PointCloud.LoadSaveMeshObj` | PASS |
| `PointCloud.NonexistentFile` | PASS |
| `PointCloud.LoadBadExtension` | PASS |
| `PointCloud.SaveBadExtension` | PASS |
| `PointCloud.SaveEmptyVertices` | PASS |
| `PointCloud.LoadPlyEmptyFormatLine` | PASS |
| `PointCloud.LoadPlyFormatLineNoSeparator` | PASS |
| `PointCloud.LoadPlyMalformedElementLine` | PASS |
| `PointCloud.LoadObjFaceExtraSlashFields` | PASS |
| `RGBD_Odometry_Rgb.algorithmic` | PASS |
| `RGBD_Odometry_Rgb.UMats` | PASS |
| `RGBD_Odometry_Rgb.prepareFrame` | PASS |
| `RGBD_Odometry_Rgb.processedDepth` | PASS |
| `RGBD_Odometry_ICP.algorithmic` | PASS |
| `RGBD_Odometry_ICP.UMats` | PASS |
| `RGBD_Odometry_ICP.prepareFrame` | PASS |
| `RGBD_Odometry_ICP.processedDepth` | PASS |
| `RGBD_Odometry_RgbdICP.algorithmic` | PASS |
| `RGBD_Odometry_RgbdICP.UMats` | PASS |
| `RGBD_Odometry_RgbdICP.prepareFrame` | PASS |
| `RGBD_Odometry_RgbdICP.processedDepth` | PASS |
| `RGBD_Odometry_FastICP.algorithmic` | PASS |
| `RGBD_Odometry_FastICP.UMats` | PASS |
| `RGBD_Odometry_FastICP.prepareFrame` | PASS |
| `RGBD_Odometry_FastICP.processedDepth` | PASS |
| `RGBD_Odometry_WarpFrame.identity` | PASS |
| `RGBD_Odometry_WarpFrame.noRgb` | PASS |
| `RGBD_Odometry_WarpFrame.nansAreMasked` | PASS |
| `RGBD_Odometry_WarpFrame.bigScale` | PASS |
| `RGBD_DepthTo3D.mask` | PASS |
| `OctreeTest.BasicFunctionTest` | PASS |
| `OctreeTest.RadiusSearchTest` | PASS |
| `OctreeTest.KNNSearchTest` | PASS |
| `OctreeTest.restoreTest` | PASS |
| `RGBD_Plane.regression2309ValgrindCheck` | PASS |
| `RGBD_Plane.regression_3channel_matches_4channel` | PASS |
| `SLAM_Map.registers_and_clears` | PASS |
| `SLAM_Map.wires_and_removes_observations` | PASS |
| `Volume/VolumeTestFixture.valid_points/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.valid_points/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.raycast_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_points_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)` | PASS |
| `Volume/VolumeTestFixture.fetch_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)` | PASS |
| `Volume/StaticVolumeBoundingBox.staticBoundingBox/0, where GetParam() = (PlatformType::CPU, TSDF)` | PASS |
| `Volume/StaticVolumeBoundingBox.staticBoundingBox/1, where GetParam() = (PlatformType::CPU, ColorTSDF)` | PASS |
| `Volume/StaticVolumeBoundingBox.staticBoundingBox/2, where GetParam() = (PlatformType::GPU, TSDF)` | PASS |
| `Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/0, where GetParam() = (PlatformType::CPU, HashTSDF)` | PASS |
| `Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/1, where GetParam() = (PlatformType::CPU, ColorHashTSDF)` | PASS |
| `Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/2, where GetParam() = (PlatformType::GPU, HashTSDF)` | PASS |
| `Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/3, where GetParam() = (PlatformType::GPU, ColorHashTSDF)` | PASS |
| `Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/0, where GetParam() = (PlatformType::CPU, Growth::OFF, HashTSDF)` | PASS |
| `Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/1, where GetParam() = (PlatformType::CPU, Growth::OFF, ColorHashTSDF)` | PASS |
| `Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/2, where GetParam() = (PlatformType::CPU, Growth::ON, HashTSDF)` | PASS |
| `Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/3, where GetParam() = (PlatformType::CPU, Growth::ON, ColorHashTSDF)` | PASS |
| `Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/4, where GetParam() = (PlatformType::GPU, Growth::OFF, HashTSDF)` | PASS |
| `Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/5, where GetParam() = (PlatformType::GPU, Growth::OFF, ColorHashTSDF)` | PASS |
| `Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/6, where GetParam() = (PlatformType::GPU, Growth::ON, HashTSDF)` | PASS |
| `Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/7, where GetParam() = (PlatformType::GPU, Growth::ON, ColorHashTSDF)` | PASS |
| `Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/0, where GetParam() = (PlatformType::CPU, HashTSDF)` | PASS |
| `Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/1, where GetParam() = (PlatformType::CPU, ColorHashTSDF)` | PASS |
| `Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/2, where GetParam() = (PlatformType::GPU, HashTSDF)` | PASS |
| `Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/3, where GetParam() = (PlatformType::GPU, ColorHashTSDF)` | PASS |
| `Rendering/RenderingTest.noArrays/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.noArrays/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.floatParams/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.accuracy/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.keepDrawnData/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)` | PASS |
| `Rendering/RenderingTest.glCompatibleDepth/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)` | PASS |
| `PointCloud/PlyTest.LoadSaveMesh/0, where GetParam() = "pointcloudio/orig.ply"` | PASS |
| `PointCloud/PlyTest.LoadSaveMesh/1, where GetParam() = "pointcloudio/orig_ascii_fidx.ply"` | PASS |
| `PointCloud/PlyTest.LoadSaveMesh/2, where GetParam() = "pointcloudio/orig_bin_fidx.ply"` | PASS |
| `PointCloud/PlyTest.LoadSaveMesh/3, where GetParam() = "pointcloudio/orig_ascii_vidx.ply"` | PASS |
| `PointCloud/PlyTest.LoadSaveMesh/4, where GetParam() = "pointcloudio/orig_bin.ply"` | PASS |
| `PointCloud/PlyTest.LoadSaveMesh/5, where GetParam() = "viz/dragon.ply"` | PASS |
| `RGBD_Odometry/WarpFrameInputs.checkTypes/0, where GetParam() = (2, 64)` | PASS |
| `RGBD_Odometry/WarpFrameInputs.checkTypes/1, where GetParam() = (5, 64)` | PASS |
| `RGBD_Odometry/WarpFrameInputs.checkTypes/2, where GetParam() = (6, 64)` | PASS |
| `RGBD_Odometry/WarpFrameInputs.checkTypes/3, where GetParam() = (5, 0)` | PASS |
| `RGBD_Odometry/WarpFrameInputs.checkTypes/4, where GetParam() = (5, 96)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check1plane16u/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)` | PASS |
| `RGBD_Normals/NormalsRandomPlanes.check3planes16u/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)` | PASS |
| `RGBD_Normals/RenderedNormals.check/0, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), true)` | PASS |
| `RGBD_Normals/RenderedNormals.check/1, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), false)` | PASS |
| `RGBD_Normals/RenderedNormals.check/2, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), true)` | PASS |
| `RGBD_Normals/RenderedNormals.check/3, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), false)` | PASS |
| `RGBD_Normals/RenderedNormals.check/4, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), true)` | PASS |
| `RGBD_Normals/RenderedNormals.check/5, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), false)` | PASS |
| `RGBD_Normals/RenderedNormals.check/6, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), true)` | PASS |
| `RGBD_Normals/RenderedNormals.check/7, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), false)` | PASS |
| `RGBD_Normals/RenderedNormals.check/8, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), true)` | PASS |
| `RGBD_Normals/RenderedNormals.check/9, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), false)` | PASS |
| `RGBD_Normals/RenderedNormals.check/10, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), true)` | PASS |
| `RGBD_Normals/RenderedNormals.check/11, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), false)` | PASS |
| `RGBD_Normals/RenderedNormals.check/12, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), true)` | PASS |
| `RGBD_Normals/RenderedNormals.check/13, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), false)` | PASS |
| `RGBD_Normals/RenderedNormals.check/14, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), true)` | PASS |
| `RGBD_Normals/RenderedNormals.check/15, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), false)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/0, where GetParam() = (0, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/1, where GetParam() = (0, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/2, where GetParam() = (0, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/3, where GetParam() = (0, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/4, where GetParam() = (1, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/5, where GetParam() = (1, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/6, where GetParam() = (1, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/7, where GetParam() = (1, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/8, where GetParam() = (2, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/9, where GetParam() = (2, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/10, where GetParam() = (2, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/11, where GetParam() = (2, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/12, where GetParam() = (3, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/13, where GetParam() = (3, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/14, where GetParam() = (3, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/15, where GetParam() = (3, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/16, where GetParam() = (4, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/17, where GetParam() = (4, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/18, where GetParam() = (4, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/19, where GetParam() = (4, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/20, where GetParam() = (5, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/21, where GetParam() = (5, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/22, where GetParam() = (5, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/23, where GetParam() = (5, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/24, where GetParam() = (6, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/25, where GetParam() = (6, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/26, where GetParam() = (6, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/27, where GetParam() = (6, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/28, where GetParam() = (7, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/29, where GetParam() = (7, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/30, where GetParam() = (7, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/31, where GetParam() = (7, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/32, where GetParam() = (8, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/33, where GetParam() = (8, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/34, where GetParam() = (8, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/35, where GetParam() = (8, true, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/36, where GetParam() = (9, false, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/37, where GetParam() = (9, false, 3)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/38, where GetParam() = (9, true, 1)` | PASS |
| `RGBD_Plane/RgbdPlaneGenerate.compute/39, where GetParam() = (9, true, 3)` | PASS |
