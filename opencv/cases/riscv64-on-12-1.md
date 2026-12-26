# opencv_test_ptcloud · 1–675

[Back to the test item](../riscv64-commands-and-output.md#on-12)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/bin/opencv_test_ptcloud
```

675 passed.

| Case | Result |
|---|---|
| <code>Viz3D.grid_tick_step</code> | PASS |
| <code>Viz3D.render_scene_smoke</code> | PASS |
| <code>Viz3D.render_splats_smoke</code> | PASS |
| <code>Viz3D.render_single_splat</code> | PASS |
| <code>Splat.covariance_identity</code> | PASS |
| <code>Splat.covariance_scale_and_normalization</code> | PASS |
| <code>Splat.covariance_rotation</code> | PASS |
| <code>Splat.covariance_symmetric</code> | PASS |
| <code>Splat.decode_activations</code> | PASS |
| <code>Splat.sort_far_to_near</code> | PASS |
| <code>Splat.sort_by_view_depth_not_distance</code> | PASS |
| <code>Splat.depth_column_matches_row_vector_transform</code> | PASS |
| <code>Splat.load_ply</code> | PASS |
| <code>Splat.load_ply_rejects_plain_cloud</code> | PASS |
| <code>Splat.load_ply_rejects_huge_vertex_count</code> | PASS |
| <code>Splat.load_splat</code> | PASS |
| <code>Splat.load_splat_rejects_partial_record</code> | PASS |
| <code>SLAM_VisualOdometry.create_validates_arguments</code> | PASS |
| <code>SLAM_VisualOdometry.bootstrap_initializes_map</code> | PASS |
| <code>SLAM_VisualOdometry.tracks_after_bootstrap</code> | PASS |
| <code>SLAM_VisualOdometry.promotes_keyframes_during_tracking</code> | PASS |
| <code>SLAM_VisualOdometry.reset_clears_state</code> | PASS |
| <code>Volume.issue_29763</code> | PASS |
| <code>RGBD_DepthRegistration.compute</code> | PASS |
| <code>RGBD_DepthRegistration.issue_2234</code> | PASS |
| <code>Ptcloud_BPA.reconstructs_sphere</code> | PASS |
| <code>Ptcloud_BPA.explicit_radii</code> | PASS |
| <code>Ptcloud_BPA.mean_spacing_grid</code> | PASS |
| <code>Ptcloud_BPA.manifold_on_noisy_sphere</code> | PASS |
| <code>Ptcloud_BPA.empty_and_tiny</code> | PASS |
| <code>Ptcloud_BPA.three_points_no_miniflann_assert</code> | PASS |
| <code>Ptcloud_Bounds.aabb_known_box</code> | PASS |
| <code>Ptcloud_Bounds.obb_recovers_rotated_box</code> | PASS |
| <code>Ptcloud_Bounds.sphere_encloses_all</code> | PASS |
| <code>Ptcloud_Bounds.empty_and_tiny</code> | PASS |
| <code>Ptcloud_Normals.orient_to_viewpoint</code> | PASS |
| <code>Ptcloud_Normals.consistent_on_sphere_is_outward</code> | PASS |
| <code>Ptcloud_Normals.empty_input</code> | PASS |
| <code>Ptcloud_OutlierRemoval.statistical_drops_isolated_points</code> | PASS |
| <code>Ptcloud_OutlierRemoval.radius_drops_isolated_points</code> | PASS |
| <code>Ptcloud_OutlierRemoval.empty_input</code> | PASS |
| <code>Ptcloud_OutlierRemoval.accepts_nx3_layout</code> | PASS |
| <code>PoseGraph.sphereG2O</code> | PASS |
| <code>PoseGraph.simple</code> | PASS |
| <code>PoseGraphMST.optimization</code> | PASS |
| <code>LevMarq.Rosenbrock</code> | PASS |
| <code>PointCloud.LoadPointCloudObj</code> | PASS |
| <code>PointCloud.LoadObjNoNormals</code> | PASS |
| <code>PointCloud.SaveObj</code> | PASS |
| <code>PointCloud.LoadSavePly</code> | PASS |
| <code>PointCloud.LoadSaveMeshObj</code> | PASS |
| <code>PointCloud.NonexistentFile</code> | PASS |
| <code>PointCloud.LoadBadExtension</code> | PASS |
| <code>PointCloud.SaveBadExtension</code> | PASS |
| <code>PointCloud.SaveEmptyVertices</code> | PASS |
| <code>PointCloud.LoadPlyEmptyFormatLine</code> | PASS |
| <code>PointCloud.LoadPlyFormatLineNoSeparator</code> | PASS |
| <code>PointCloud.LoadPlyMalformedElementLine</code> | PASS |
| <code>PointCloud.LoadObjFaceExtraSlashFields</code> | PASS |
| <code>RGBD_Odometry_Rgb.algorithmic</code> | PASS |
| <code>RGBD_Odometry_Rgb.UMats</code> | PASS |
| <code>RGBD_Odometry_Rgb.prepareFrame</code> | PASS |
| <code>RGBD_Odometry_Rgb.processedDepth</code> | PASS |
| <code>RGBD_Odometry_ICP.algorithmic</code> | PASS |
| <code>RGBD_Odometry_ICP.UMats</code> | PASS |
| <code>RGBD_Odometry_ICP.prepareFrame</code> | PASS |
| <code>RGBD_Odometry_ICP.processedDepth</code> | PASS |
| <code>RGBD_Odometry_RgbdICP.algorithmic</code> | PASS |
| <code>RGBD_Odometry_RgbdICP.UMats</code> | PASS |
| <code>RGBD_Odometry_RgbdICP.prepareFrame</code> | PASS |
| <code>RGBD_Odometry_RgbdICP.processedDepth</code> | PASS |
| <code>RGBD_Odometry_FastICP.algorithmic</code> | PASS |
| <code>RGBD_Odometry_FastICP.UMats</code> | PASS |
| <code>RGBD_Odometry_FastICP.prepareFrame</code> | PASS |
| <code>RGBD_Odometry_FastICP.processedDepth</code> | PASS |
| <code>RGBD_Odometry_WarpFrame.identity</code> | PASS |
| <code>RGBD_Odometry_WarpFrame.noRgb</code> | PASS |
| <code>RGBD_Odometry_WarpFrame.nansAreMasked</code> | PASS |
| <code>RGBD_Odometry_WarpFrame.bigScale</code> | PASS |
| <code>RGBD_DepthTo3D.mask</code> | PASS |
| <code>OctreeTest.BasicFunctionTest</code> | PASS |
| <code>OctreeTest.RadiusSearchTest</code> | PASS |
| <code>OctreeTest.KNNSearchTest</code> | PASS |
| <code>OctreeTest.restoreTest</code> | PASS |
| <code>RGBD_Plane.regression2309ValgrindCheck</code> | PASS |
| <code>RGBD_Plane.regression_3channel_matches_4channel</code> | PASS |
| <code>SLAM_Map.registers_and_clears</code> | PASS |
| <code>SLAM_Map.wires_and_removes_observations</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.valid_points/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.raycast_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_points_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/0, where GetParam() = ((PlatformType::CPU, TSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/1, where GetParam() = ((PlatformType::CPU, TSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/2, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/3, where GetParam() = ((PlatformType::CPU, TSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/4, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/5, where GetParam() = ((PlatformType::CPU, HashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/6, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/7, where GetParam() = ((PlatformType::CPU, HashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/8, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/9, where GetParam() = ((PlatformType::CPU, ColorTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/10, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/11, where GetParam() = ((PlatformType::CPU, ColorTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/12, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/13, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/14, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/15, where GetParam() = ((PlatformType::CPU, ColorHashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/16, where GetParam() = ((PlatformType::GPU, TSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/17, where GetParam() = ((PlatformType::GPU, TSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/18, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/19, where GetParam() = ((PlatformType::GPU, TSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/20, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/21, where GetParam() = ((PlatformType::GPU, HashTSDF), UMat, CustomSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/22, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, DefaultSize)</code> | PASS |
| <code>Volume/VolumeTestFixture.fetch_normals/23, where GetParam() = ((PlatformType::GPU, HashTSDF), OdometryFrame, CustomSize)</code> | PASS |
| <code>Volume/StaticVolumeBoundingBox.staticBoundingBox/0, where GetParam() = (PlatformType::CPU, TSDF)</code> | PASS |
| <code>Volume/StaticVolumeBoundingBox.staticBoundingBox/1, where GetParam() = (PlatformType::CPU, ColorTSDF)</code> | PASS |
| <code>Volume/StaticVolumeBoundingBox.staticBoundingBox/2, where GetParam() = (PlatformType::GPU, TSDF)</code> | PASS |
| <code>Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/0, where GetParam() = (PlatformType::CPU, HashTSDF)</code> | PASS |
| <code>Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/1, where GetParam() = (PlatformType::CPU, ColorHashTSDF)</code> | PASS |
| <code>Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/2, where GetParam() = (PlatformType::GPU, HashTSDF)</code> | PASS |
| <code>Volume/ReproduceVolPoseRotTest.reproduce_volPoseRot/3, where GetParam() = (PlatformType::GPU, ColorHashTSDF)</code> | PASS |
| <code>Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/0, where GetParam() = (PlatformType::CPU, Growth::OFF, HashTSDF)</code> | PASS |
| <code>Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/1, where GetParam() = (PlatformType::CPU, Growth::OFF, ColorHashTSDF)</code> | PASS |
| <code>Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/2, where GetParam() = (PlatformType::CPU, Growth::ON, HashTSDF)</code> | PASS |
| <code>Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/3, where GetParam() = (PlatformType::CPU, Growth::ON, ColorHashTSDF)</code> | PASS |
| <code>Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/4, where GetParam() = (PlatformType::GPU, Growth::OFF, HashTSDF)</code> | PASS |
| <code>Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/5, where GetParam() = (PlatformType::GPU, Growth::OFF, ColorHashTSDF)</code> | PASS |
| <code>Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/6, where GetParam() = (PlatformType::GPU, Growth::ON, HashTSDF)</code> | PASS |
| <code>Volume/BoundingBoxEnableGrowthTest.boundingBoxEnableGrowth/7, where GetParam() = (PlatformType::GPU, Growth::ON, ColorHashTSDF)</code> | PASS |
| <code>Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/0, where GetParam() = (PlatformType::CPU, HashTSDF)</code> | PASS |
| <code>Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/1, where GetParam() = (PlatformType::CPU, ColorHashTSDF)</code> | PASS |
| <code>Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/2, where GetParam() = (PlatformType::GPU, HashTSDF)</code> | PASS |
| <code>Volume/HugeSceneGrowthTest.boundingBoxEnableGrowth/3, where GetParam() = (PlatformType::GPU, ColorHashTSDF)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.noArrays/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.floatParams/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.accuracy/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.keepDrawnData/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/0, where GetParam() = ((320, 240), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/1, where GetParam() = ((256, 256), Shaded, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/2, where GetParam() = ((256, 256), White, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/3, where GetParam() = ((640, 480), Flat, None, Centered, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/4, where GetParam() = ((320, 240), Flat, CW, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/5, where GetParam() = ((320, 240), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/6, where GetParam() = ((256, 256), Shaded, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/7, where GetParam() = ((256, 256), White, None, Color, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/8, where GetParam() = ((320, 240), Flat, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/9, where GetParam() = ((320, 240), Shaded, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/10, where GetParam() = ((256, 256), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/11, where GetParam() = ((256, 256), Shaded, CW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/12, where GetParam() = ((640, 480), White, None, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/13, where GetParam() = ((700, 700), Flat, CCW, Clipping, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/14, where GetParam() = ((320, 240), Shaded, CCW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/15, where GetParam() = ((700, 700), Shaded, CW, File, CV_32F, CV_32S)</code> | PASS |
| <code>Rendering/RenderingTest.glCompatibleDepth/16, where GetParam() = ((700, 700), White, None, File, CV_32F, CV_32S)</code> | PASS |
| <code>PointCloud/PlyTest.LoadSaveMesh/0, where GetParam() = "pointcloudio/orig.ply"</code> | PASS |
| <code>PointCloud/PlyTest.LoadSaveMesh/1, where GetParam() = "pointcloudio/orig_ascii_fidx.ply"</code> | PASS |
| <code>PointCloud/PlyTest.LoadSaveMesh/2, where GetParam() = "pointcloudio/orig_bin_fidx.ply"</code> | PASS |
| <code>PointCloud/PlyTest.LoadSaveMesh/3, where GetParam() = "pointcloudio/orig_ascii_vidx.ply"</code> | PASS |
| <code>PointCloud/PlyTest.LoadSaveMesh/4, where GetParam() = "pointcloudio/orig_bin.ply"</code> | PASS |
| <code>PointCloud/PlyTest.LoadSaveMesh/5, where GetParam() = "viz/dragon.ply"</code> | PASS |
| <code>RGBD_Odometry/WarpFrameInputs.checkTypes/0, where GetParam() = (2, 64)</code> | PASS |
| <code>RGBD_Odometry/WarpFrameInputs.checkTypes/1, where GetParam() = (5, 64)</code> | PASS |
| <code>RGBD_Odometry/WarpFrameInputs.checkTypes/2, where GetParam() = (6, 64)</code> | PASS |
| <code>RGBD_Odometry/WarpFrameInputs.checkTypes/3, where GetParam() = (5, 0)</code> | PASS |
| <code>RGBD_Odometry/WarpFrameInputs.checkTypes/4, where GetParam() = (5, 96)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check1plane16u/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/0, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/1, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/2, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/3, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/4, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00362, 0.1, 0.02175, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/5, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/6, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/7, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/8, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/9, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00374, 0.10309, 0.02, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/10, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/11, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/12, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/13, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/14, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, true, 0.00023, 0.00037, 0.01805, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/15, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/16, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/17, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/18, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/19, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_FALS, false, 0.00023, 0.00037, 0.01805, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/20, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/21, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/22, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/23, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/24, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.00186, 0.08974, 0.04528, 0.2122, 0.17314), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/25, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/26, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/27, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/28, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/29, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00157, 0.01225, 0.04528, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/30, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/31, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/32, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/33, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/34, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, true, 0.0016, 0.06526, 0.04371, 0.28837, 0.28918), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/35, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/36, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/37, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/38, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/39, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, false, 0.00154, 0.06877, 0.04323, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/40, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/41, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/42, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/43, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/44, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01987, 1.5708, 0.036, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/45, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/46, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/47, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/48, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/49, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01962, 1.5708, 0.037, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/50, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/51, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/52, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/53, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/54, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, true, 0.01958, 1.5708, 0.037, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/55, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/56, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/57, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/58, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/59, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_SRI, false, 0.01995, 1.5708, 0.036, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/60, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/61, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/62, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/63, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/64, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.00023, 0.00038, 0.0045, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/65, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/66, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/67, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/68, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/69, where GetParam() = ((CV_32F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.00023, 0.00038, 0.00478, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/70, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/71, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/72, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/73, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/74, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, true, 0.000221, 0.00038, 0.00469, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/75, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 0)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/76, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 1)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/77, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 2)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/78, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 3)</code> | PASS |
| <code>RGBD_Normals/NormalsRandomPlanes.check3planes16u/79, where GetParam() = ((CV_64F, RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, false, 0.000238, 0.00038, 0.00477, 0, 0), 4)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/0, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), true)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/1, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), false)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/2, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), true)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/3, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), false)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/4, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), true)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/5, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), false)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/6, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), true)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/7, where GetParam() = (CV_32F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), false)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/8, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), true)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/9, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_FALS, (81.8218, 0)), false)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/10, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), true)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/11, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_LINEMOD, (107.271, 29168)), false)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/12, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), true)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/13, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_SRI, (73.2027, 17693)), false)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/14, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), true)</code> | PASS |
| <code>RGBD_Normals/RenderedNormals.check/15, where GetParam() = (CV_64F, (RgbdNormals::RGBD_NORMALS_METHOD_CROSS_PRODUCT, (57.9832, 2531)), false)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/0, where GetParam() = (0, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/1, where GetParam() = (0, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/2, where GetParam() = (0, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/3, where GetParam() = (0, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/4, where GetParam() = (1, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/5, where GetParam() = (1, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/6, where GetParam() = (1, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/7, where GetParam() = (1, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/8, where GetParam() = (2, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/9, where GetParam() = (2, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/10, where GetParam() = (2, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/11, where GetParam() = (2, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/12, where GetParam() = (3, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/13, where GetParam() = (3, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/14, where GetParam() = (3, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/15, where GetParam() = (3, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/16, where GetParam() = (4, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/17, where GetParam() = (4, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/18, where GetParam() = (4, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/19, where GetParam() = (4, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/20, where GetParam() = (5, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/21, where GetParam() = (5, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/22, where GetParam() = (5, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/23, where GetParam() = (5, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/24, where GetParam() = (6, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/25, where GetParam() = (6, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/26, where GetParam() = (6, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/27, where GetParam() = (6, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/28, where GetParam() = (7, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/29, where GetParam() = (7, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/30, where GetParam() = (7, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/31, where GetParam() = (7, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/32, where GetParam() = (8, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/33, where GetParam() = (8, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/34, where GetParam() = (8, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/35, where GetParam() = (8, true, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/36, where GetParam() = (9, false, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/37, where GetParam() = (9, false, 3)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/38, where GetParam() = (9, true, 1)</code> | PASS |
| <code>RGBD_Plane/RgbdPlaneGenerate.compute/39, where GetParam() = (9, true, 3)</code> | PASS |
