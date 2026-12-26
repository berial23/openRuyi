# opencv_test_videoio · 1–596

[Back to the test item](../riscv64-commands-and-output.md#on-16)

One invocation produced these results. Its exit status was <code>1</code>.

```sh
/usr/bin/opencv_test_videoio
```

555 passed, 41 failed.

| Case | Result |
|---|---|
| <code>Videoio.exceptions</code> | PASS |
| <code>Videoio_MJPEG.put_bits_no_heap_overflow</code> | PASS |
| <code>videoio_ffmpeg.camera_index</code> | PASS |
| <code>videoio_ffmpeg.image</code> | PASS |
| <code>videoio_ffmpeg.parallel</code> | PASS |
| <code>videoio_ffmpeg.ffmpeg_check_extra_data</code> | PASS |
| <code>videoio_ffmpeg.open_with_property</code> | PASS |
| <code>videoio_ffmpeg.create_with_property</code> | PASS |
| <code>videoio_ffmpeg.create_with_property_badarg</code> | PASS |
| <code>videoio_ffmpeg.open_with_format_cv8uc3</code> | PASS |
| <code>videoio_ffmpeg.seek_with_negative_dts</code> | PASS |
| <code>videoio_ffmpeg.interlaced_frame_conversion_30299</code> | PASS |
| <code>VideoIO_Plugins.query</code> | PASS |
| <code>videoio_mfx.read_invalid</code> | PASS |
| <code>videoio_mfx.write_invalid</code> | PASS |
| <code>videoio_images.basic_read</code> | PASS |
| <code>videoio_images.basic_write</code> | PASS |
| <code>videoio_images.bad</code> | PASS |
| <code>videoio_images.write_returns_status</code> | PASS |
| <code>videoio_images.seek</code> | PASS |
| <code>videoio_images.pattern_overflow</code> | PASS |
| <code>videoio_images.pattern_max</code> | PASS |
| <code>videoio_images.extract_pattern</code> | PASS |
| <code>videoio_images.bug_26457</code> | PASS |
| <code>videoio_gstreamer.unsupported_pipeline</code> | PASS |
| <code>videoio_gstreamer.gray16_writing</code> | PASS |
| <code>videoio_gstreamer.timeout_property</code> | PASS |
| <code>videoio_gstreamer_encoder_props.bitrate_changes_size</code> | PASS |
| <code>videoio_gstreamer_encoder_props.crf_changes_size</code> | PASS |
| <code>videoio_gstreamer_encoder_props.gop_limits_key_frame_interval</code> | PASS |
| <code>videoio_gstreamer_encoder_props.preset_round_trip</code> | PASS |
| <code>videoio_gstreamer_encoder_props.unsupported_property_fails_open</code> | PASS |
| <code>videoio_gstreamer_encoder_props.fourcc_path_encodes</code> | FAIL |
| <code>videoio_encapsulate_set_idr.write</code> | PASS |
| <code>ffmpeg_cap_properties.set_pos_get_msec</code> | PASS |
| <code>videoio_ffmpeg_encoder_props.crf_changes_size</code> | PASS |
| <code>videoio_ffmpeg_encoder_props.bitrate_is_not_inflated</code> | PASS |
| <code>videoio_ffmpeg_encoder_props.gop_and_preset_round_trip</code> | PASS |
| <code>videoio_ffmpeg_encoder_props.pixel_format_round_trips_with_capture_property</code> | PASS |
| <code>videoio_ffmpeg_encoder_props.unsupported_property_fails_open</code> | PASS |
| <code>videoio_ffmpeg_encoder_props.no_regression_without_properties</code> | FAIL |
| <code>videoio_dynamic.basic_write</code> | PASS |
| <code>videoio_dynamic.write_invalid</code> | PASS |
| <code>videoio_builtin.basic_avi</code> | PASS |
| <code>videoio_builtin.invalid_avi</code> | PASS |
| <code>videoio_builtin.read_write_avi</code> | PASS |
| <code>AudioOpenCheck.bad_arg_invalid_audio_stream</code> | PASS |
| <code>AudioOpenCheck.bad_arg_invalid_audio_stream_video</code> | PASS |
| <code>AudioOpenCheck.MSMF_bad_arg_invalid_audio_sample_per_second</code> | PASS |
| <code>AudioOpenCheck.bad_arg_invalid_audio_sample_per_second</code> | PASS |
| <code>videoio/videoio_bunny.read_position/wmv_GSTREAMER, where GetParam() = ("wmv", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/wmv_FFMPEG, where GetParam() = ("wmv", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/wmv_CV_MJPEG, where GetParam() = ("wmv", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mov_GSTREAMER, where GetParam() = ("mov", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mov_FFMPEG, where GetParam() = ("mov", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mov_CV_MJPEG, where GetParam() = ("mov", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mp4_GSTREAMER, where GetParam() = ("mp4", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mp4_FFMPEG, where GetParam() = ("mp4", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mp4_CV_MJPEG, where GetParam() = ("mp4", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mpg_GSTREAMER, where GetParam() = ("mpg", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mpg_FFMPEG, where GetParam() = ("mpg", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mpg_CV_MJPEG, where GetParam() = ("mpg", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/avi_GSTREAMER, where GetParam() = ("avi", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/avi_FFMPEG, where GetParam() = ("avi", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/avi_CV_MJPEG, where GetParam() = ("avi", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/h264_GSTREAMER, where GetParam() = ("h264", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/h265_GSTREAMER, where GetParam() = ("h265", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mjpg_avi_GSTREAMER, where GetParam() = ("mjpg.avi", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mjpg_avi_FFMPEG, where GetParam() = ("mjpg.avi", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.read_position/mjpg_avi_CV_MJPEG, where GetParam() = ("mjpg.avi", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/wmv_GSTREAMER, where GetParam() = ("wmv", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/wmv_FFMPEG, where GetParam() = ("wmv", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/wmv_CV_MJPEG, where GetParam() = ("wmv", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mov_GSTREAMER, where GetParam() = ("mov", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mov_FFMPEG, where GetParam() = ("mov", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mov_CV_MJPEG, where GetParam() = ("mov", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mp4_GSTREAMER, where GetParam() = ("mp4", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mp4_FFMPEG, where GetParam() = ("mp4", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mp4_CV_MJPEG, where GetParam() = ("mp4", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mpg_GSTREAMER, where GetParam() = ("mpg", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mpg_FFMPEG, where GetParam() = ("mpg", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mpg_CV_MJPEG, where GetParam() = ("mpg", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/avi_GSTREAMER, where GetParam() = ("avi", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/avi_FFMPEG, where GetParam() = ("avi", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/avi_CV_MJPEG, where GetParam() = ("avi", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/h264_GSTREAMER, where GetParam() = ("h264", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/h265_GSTREAMER, where GetParam() = ("h265", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mjpg_avi_GSTREAMER, where GetParam() = ("mjpg.avi", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mjpg_avi_FFMPEG, where GetParam() = ("mjpg.avi", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_count/mjpg_avi_CV_MJPEG, where GetParam() = ("mjpg.avi", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/wmv_GSTREAMER, where GetParam() = ("wmv", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/wmv_FFMPEG, where GetParam() = ("wmv", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/wmv_CV_MJPEG, where GetParam() = ("wmv", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mov_GSTREAMER, where GetParam() = ("mov", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mov_FFMPEG, where GetParam() = ("mov", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mov_CV_MJPEG, where GetParam() = ("mov", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mp4_GSTREAMER, where GetParam() = ("mp4", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mp4_FFMPEG, where GetParam() = ("mp4", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mp4_CV_MJPEG, where GetParam() = ("mp4", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mpg_GSTREAMER, where GetParam() = ("mpg", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mpg_FFMPEG, where GetParam() = ("mpg", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mpg_CV_MJPEG, where GetParam() = ("mpg", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/avi_GSTREAMER, where GetParam() = ("avi", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/avi_FFMPEG, where GetParam() = ("avi", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/avi_CV_MJPEG, where GetParam() = ("avi", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/h264_GSTREAMER, where GetParam() = ("h264", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/h265_GSTREAMER, where GetParam() = ("h265", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mjpg_avi_GSTREAMER, where GetParam() = ("mjpg.avi", GSTREAMER)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mjpg_avi_FFMPEG, where GetParam() = ("mjpg.avi", FFMPEG)</code> | PASS |
| <code>videoio/videoio_bunny.frame_timestamp/mjpg_avi_CV_MJPEG, where GetParam() = ("mjpg.avi", CV_MJPEG)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_XVID_FFMPEG, where GetParam() = (640x480, FOURCC(XVID), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_FFMPEG, where GetParam() = (640x480, FOURCC(MPEG), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_IYUV_FFMPEG, where GetParam() = (640x480, FOURCC(IYUV), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_FFMPEG, where GetParam() = (640x480, FOURCC(MJPG), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_mkv_XVID_FFMPEG, where GetParam() = (640x480, FOURCC(XVID), .mkv, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_FFMPEG, where GetParam() = (640x480, FOURCC(MPEG), .mkv, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_FFMPEG, where GetParam() = (640x480, FOURCC(MJPG), .mkv, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_FFV1_FFMPEG, where GetParam() = (640x480, FOURCC(FFV1), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_mkv_FFV1_FFMPEG, where GetParam() = (640x480, FOURCC(FFV1), .mkv, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .avi, GSTREAMER, 28dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_CV_MJPEG, where GetParam() = (640x480, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_XVID_FFMPEG, where GetParam() = (976x768, FOURCC(XVID), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_FFMPEG, where GetParam() = (976x768, FOURCC(MPEG), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_IYUV_FFMPEG, where GetParam() = (976x768, FOURCC(IYUV), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_FFMPEG, where GetParam() = (976x768, FOURCC(MJPG), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_mkv_XVID_FFMPEG, where GetParam() = (976x768, FOURCC(XVID), .mkv, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_FFMPEG, where GetParam() = (976x768, FOURCC(MPEG), .mkv, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_FFMPEG, where GetParam() = (976x768, FOURCC(MJPG), .mkv, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_FFV1_FFMPEG, where GetParam() = (976x768, FOURCC(FFV1), .avi, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_mkv_FFV1_FFMPEG, where GetParam() = (976x768, FOURCC(FFV1), .mkv, FFMPEG, 30dB)</code> | PASS |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .avi, GSTREAMER, 28dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)</code> | FAIL |
| <code>videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_CV_MJPEG, where GetParam() = (976x768, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/avi_XVID_FFMPEG, where GetParam() = (FOURCC(XVID), "avi", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/avi_MPEG_FFMPEG, where GetParam() = (FOURCC(MPEG), "avi", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/avi_IYUV_FFMPEG, where GetParam() = (FOURCC(IYUV), "avi", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/avi_MJPG_FFMPEG, where GetParam() = (FOURCC(MJPG), "avi", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/mkv_XVID_FFMPEG, where GetParam() = (FOURCC(XVID), "mkv", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/mkv_MPEG_FFMPEG, where GetParam() = (FOURCC(MPEG), "mkv", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/mkv_MJPG_FFMPEG, where GetParam() = (FOURCC(MJPG), "mkv", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/avi_FFV1_FFMPEG, where GetParam() = (FOURCC(FFV1), "avi", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/mkv_FFV1_FFMPEG, where GetParam() = (FOURCC(FFV1), "mkv", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER)</code> | FAIL |
| <code>videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)</code> | FAIL |
| <code>videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)</code> | FAIL |
| <code>videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)</code> | FAIL |
| <code>videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER)</code> | FAIL |
| <code>videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER)</code> | FAIL |
| <code>videoio/Videoio_Writer.write_nothing/avi_MJPG_CV_MJPEG, where GetParam() = (FOURCC(MJPG), "avi", CV_MJPEG)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/nv12_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)NV12 ! filesink location=test.nv12", GSTREAMER)</code> | PASS |
| <code>videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER)</code> | FAIL |
| <code>videoio/Videoio_Writer_bad_fourcc.nocrash/avi_aaaa_FFMPEG, where GetParam() = (FOURCC(aaaa), "avi", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer_bad_fourcc.nocrash/mkv_aaaa_FFMPEG, where GetParam() = (FOURCC(aaaa), "mkv", FFMPEG)</code> | PASS |
| <code>videoio/Videoio_Writer_bad_fourcc.nocrash/avi_aaaa_GSTREAMER, where GetParam() = (FOURCC(aaaa), "avi", GSTREAMER)</code> | PASS |
| <code>videoio/Videoio_Writer_bad_fourcc.nocrash/mkv_aaaa_GSTREAMER, where GetParam() = (FOURCC(aaaa), "mkv", GSTREAMER)</code> | PASS |
| <code>videoio/Videoio_Writer_bad_fourcc.nocrash/avi_aaaa_CV_MJPEG, where GetParam() = (FOURCC(aaaa), "avi", CV_MJPEG)</code> | PASS |
| <code>videoio/safe_capture.frames_independency/FFMPEG, where GetParam() = FFMPEG</code> | PASS |
| <code>videoio/safe_capture.frames_independency/GSTREAMER, where GetParam() = GSTREAMER</code> | PASS |
| <code>videoio/safe_capture.frames_independency/BACKEND_1400, where GetParam() = UnknownVideoAPI(1400)</code> | PASS |
| <code>videoio/safe_capture.frames_independency/BACKEND_1200, where GetParam() = UnknownVideoAPI(1200)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, DRM, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, NONE, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, NONE, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, ANY, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, ANY, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, MFX, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, MFX, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, VAAPI, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, VAAPI, true)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, DRM, false)</code> | PASS |
| <code>videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, DRM, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, NONE, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, NONE, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, ANY, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, ANY, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, MFX, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, MFX, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, VAAPI, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, VAAPI, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, DRM, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, DRM, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, NONE, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, NONE, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, ANY, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, ANY, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, MFX, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, MFX, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, VAAPI, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, VAAPI, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, DRM, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, DRM, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, NONE, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, NONE, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, ANY, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, ANY, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, MFX, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, MFX, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, VAAPI, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, VAAPI, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, DRM, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, DRM, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, NONE, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, NONE, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, ANY, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, ANY, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, MFX, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, MFX, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, VAAPI, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, VAAPI, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, DRM, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, DRM, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, NONE, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, NONE, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, ANY, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, ANY, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, MFX, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, MFX, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, VAAPI, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, VAAPI, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, DRM, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, DRM, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_NONE_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, NONE, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_NONE_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, NONE, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_ANY_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, ANY, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_ANY_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, ANY, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_MFX_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, MFX, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_MFX_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, MFX, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_VAAPI_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, VAAPI, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_VAAPI_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, VAAPI, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_DRM_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, DRM, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_DRM_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, DRM, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_NONE_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, NONE, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_NONE_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, NONE, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_ANY_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, ANY, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_ANY_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, ANY, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_MFX_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, MFX, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_MFX_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, MFX, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_VAAPI_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, VAAPI, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_VAAPI_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, VAAPI, true)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_DRM_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, DRM, false)</code> | PASS |
| <code>videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_DRM_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, DRM, true)</code> | PASS |
| <code>videoio/stream_capture.read/wmv_GSTREAMER, where GetParam() = ("wmv", GSTREAMER)</code> | PASS |
| <code>videoio/stream_capture.read/wmv_FFMPEG, where GetParam() = ("wmv", FFMPEG)</code> | PASS |
| <code>videoio/stream_capture.read/wmv_CV_MJPEG, where GetParam() = ("wmv", CV_MJPEG)</code> | PASS |
| <code>videoio/stream_capture.read/mov_GSTREAMER, where GetParam() = ("mov", GSTREAMER)</code> | PASS |
| <code>videoio/stream_capture.read/mov_FFMPEG, where GetParam() = ("mov", FFMPEG)</code> | PASS |
| <code>videoio/stream_capture.read/mov_CV_MJPEG, where GetParam() = ("mov", CV_MJPEG)</code> | PASS |
| <code>videoio/stream_capture.read/mp4_GSTREAMER, where GetParam() = ("mp4", GSTREAMER)</code> | PASS |
| <code>videoio/stream_capture.read/mp4_FFMPEG, where GetParam() = ("mp4", FFMPEG)</code> | PASS |
| <code>videoio/stream_capture.read/mp4_CV_MJPEG, where GetParam() = ("mp4", CV_MJPEG)</code> | PASS |
| <code>videoio/stream_capture.read/mpg_GSTREAMER, where GetParam() = ("mpg", GSTREAMER)</code> | PASS |
| <code>videoio/stream_capture.read/mpg_FFMPEG, where GetParam() = ("mpg", FFMPEG)</code> | PASS |
| <code>videoio/stream_capture.read/mpg_CV_MJPEG, where GetParam() = ("mpg", CV_MJPEG)</code> | PASS |
| <code>videoio/stream_capture.read/avi_GSTREAMER, where GetParam() = ("avi", GSTREAMER)</code> | PASS |
| <code>videoio/stream_capture.read/avi_FFMPEG, where GetParam() = ("avi", FFMPEG)</code> | PASS |
| <code>videoio/stream_capture.read/avi_CV_MJPEG, where GetParam() = ("avi", CV_MJPEG)</code> | PASS |
| <code>videoio/stream_capture.read/h264_GSTREAMER, where GetParam() = ("h264", GSTREAMER)</code> | PASS |
| <code>videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)</code> | FAIL |
| <code>videoio/stream_capture.read/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)</code> | PASS |
| <code>videoio/stream_capture.read/h265_GSTREAMER, where GetParam() = ("h265", GSTREAMER)</code> | PASS |
| <code>videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)</code> | FAIL |
| <code>videoio/stream_capture.read/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)</code> | PASS |
| <code>videoio/stream_capture.read/mjpg_avi_GSTREAMER, where GetParam() = ("mjpg.avi", GSTREAMER)</code> | PASS |
| <code>videoio/stream_capture.read/mjpg_avi_FFMPEG, where GetParam() = ("mjpg.avi", FFMPEG)</code> | PASS |
| <code>videoio/stream_capture.read/mjpg_avi_CV_MJPEG, where GetParam() = ("mjpg.avi", CV_MJPEG)</code> | PASS |
| <code>videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264"</code> | FAIL |
| <code>videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"</code> | FAIL |
| <code>videoio/stream_capture_ffmpeg.raw/mjpg_avi, where GetParam() = "mjpg.avi"</code> | PASS |
| <code>videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG</code> | FAIL |
| <code>videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/BACKEND_1400, where GetParam() = UnknownVideoAPI(1400)</code> | PASS |
| <code>videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/BACKEND_1200, where GetParam() = UnknownVideoAPI(1200)</code> | PASS |
| <code>videoio_v4l2.formats/YV12, where GetParam() = 16-byte object &lt;59-56 31-32 01-00 00-00 00-00 80-3F 00-00 C0-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/YU12, where GetParam() = 16-byte object &lt;59-55 31-32 01-00 00-00 00-00 80-3F 00-00 C0-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/NV12, where GetParam() = 16-byte object &lt;4E-56 31-32 01-00 00-00 00-00 80-3F 00-00 C0-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/NV21, where GetParam() = 16-byte object &lt;4E-56 32-31 01-00 00-00 00-00 80-3F 00-00 C0-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/411P, where GetParam() = 16-byte object &lt;34-31 31-50 03-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/YUYV, where GetParam() = 16-byte object &lt;59-55 59-56 02-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/UYVY, where GetParam() = 16-byte object &lt;55-59 56-59 02-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/S910, where GetParam() = 16-byte object &lt;53-39 31-30 03-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/RGGB, where GetParam() = 16-byte object &lt;52-47 47-42 01-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/BA81, where GetParam() = 16-byte object &lt;42-41 38-31 01-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/GBRG, where GetParam() = 16-byte object &lt;47-42 52-47 01-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/GRBG, where GetParam() = 16-byte object &lt;47-52 42-47 01-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/RGB3, where GetParam() = 16-byte object &lt;52-47 42-33 03-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/Y16_, where GetParam() = 16-byte object &lt;59-31 36-20 01-02 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/Y16x, where GetParam() = 16-byte object &lt;59-31 36-A0 01-02 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/Y10_, where GetParam() = 16-byte object &lt;59-31 30-20 01-02 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/GREY, where GetParam() = 16-byte object &lt;47-52 45-59 01-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/BGR3, where GetParam() = 16-byte object &lt;42-47 52-33 03-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/XR24, where GetParam() = 16-byte object &lt;58-52 32-34 04-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio_v4l2.formats/AR24, where GetParam() = 16-byte object &lt;41-52 32-34 04-00 00-00 00-00 80-3F 00-00 80-3F&gt;</code> | PASS |
| <code>videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG</code> | FAIL |
| <code>videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG</code> | FAIL |
| <code>videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG</code> | FAIL |
| <code>videoio/videoio_mfx.read_write_raw/480p_1FPS_mpeg2, where GetParam() = (640x480, 1, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/480p_1FPS_264, where GetParam() = (640x480, 1, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/480p_1FPS_265, where GetParam() = (640x480, 1, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/480p_30FPS_mpeg2, where GetParam() = (640x480, 30, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/480p_30FPS_264, where GetParam() = (640x480, 30, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/480p_30FPS_265, where GetParam() = (640x480, 30, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/480p_100FPS_mpeg2, where GetParam() = (640x480, 100, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/480p_100FPS_264, where GetParam() = (640x480, 100, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/480p_100FPS_265, where GetParam() = (640x480, 100, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_1FPS_mpeg2, where GetParam() = (638x478, 1, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_1FPS_264, where GetParam() = (638x478, 1, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_1FPS_265, where GetParam() = (638x478, 1, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_30FPS_mpeg2, where GetParam() = (638x478, 30, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_30FPS_264, where GetParam() = (638x478, 30, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_30FPS_265, where GetParam() = (638x478, 30, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_100FPS_mpeg2, where GetParam() = (638x478, 100, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_100FPS_264, where GetParam() = (638x478, 100, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/478p_100FPS_265, where GetParam() = (638x478, 100, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_1FPS_mpeg2, where GetParam() = (636x476, 1, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_1FPS_264, where GetParam() = (636x476, 1, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_1FPS_265, where GetParam() = (636x476, 1, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_30FPS_mpeg2, where GetParam() = (636x476, 30, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_30FPS_264, where GetParam() = (636x476, 30, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_30FPS_265, where GetParam() = (636x476, 30, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_100FPS_mpeg2, where GetParam() = (636x476, 100, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_100FPS_264, where GetParam() = (636x476, 100, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/476p_100FPS_265, where GetParam() = (636x476, 100, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_1FPS_mpeg2, where GetParam() = (1920x1080, 1, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_1FPS_264, where GetParam() = (1920x1080, 1, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_1FPS_265, where GetParam() = (1920x1080, 1, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_30FPS_mpeg2, where GetParam() = (1920x1080, 30, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_30FPS_264, where GetParam() = (1920x1080, 30, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_30FPS_265, where GetParam() = (1920x1080, 30, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_100FPS_mpeg2, where GetParam() = (1920x1080, 100, 0x2acd85c8c8 pointing to ".mpeg2")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_100FPS_264, where GetParam() = (1920x1080, 100, 0x2acd85c8d0 pointing to ".264")</code> | PASS |
| <code>videoio/videoio_mfx.read_write_raw/1080p_100FPS_265, where GetParam() = (1920x1080, 100, 0x2acd85c8d8 pointing to ".265")</code> | PASS |
| <code>videoio_images/videoio_image_seq_start.open/0, where GetParam() = CV_IMAGES</code> | PASS |
| <code>videoio_images/videoio_image_seq_start.open/1, where GetParam() = FFMPEG</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/0, where GetParam() = ("video/x-raw, format=BGR", 640x480, 640x480, 4)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/1, where GetParam() = ("video/x-raw, format=BGRA", 640x480, 640x480, 3)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/2, where GetParam() = ("video/x-raw, format=RGBA", 640x480, 640x480, 1)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/3, where GetParam() = ("video/x-raw, format=BGRx", 640x480, 640x480, 3)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/4, where GetParam() = ("video/x-raw, format=RGBx", 640x480, 640x480, 1)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/5, where GetParam() = ("video/x-raw, format=GRAY8", 640x480, 640x480, 8)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/6, where GetParam() = ("video/x-raw, format=UYVY", 640x480, 640x480, 107)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/7, where GetParam() = ("video/x-raw, format=YUY2", 640x480, 640x480, 115)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/8, where GetParam() = ("video/x-raw, format=YVYU", 640x480, 640x480, 117)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/9, where GetParam() = ("video/x-raw, format=NV12", 640x480, 640x720, 90)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/10, where GetParam() = ("video/x-raw, format=NV21", 640x480, 640x720, 92)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/11, where GetParam() = ("video/x-raw, format=YV12", 640x480, 640x720, 98)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/12, where GetParam() = ("video/x-raw, format=I420", 640x480, 640x720, 100)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/13, where GetParam() = ("video/x-bayer", 640x480, 640x480, 48)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4)</code> | FAIL |
| <code>videoio/videoio_gstreamer.read_check/15, where GetParam() = ("video/x-raw, format=BGR", 322x242, 322x242, 4)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/16, where GetParam() = ("video/x-raw, format=GRAY8", 322x242, 322x242, 8)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/17, where GetParam() = ("video/x-raw, format=NV12", 322x242, 322x363, 90)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/18, where GetParam() = ("video/x-raw, format=NV21", 322x242, 322x363, 92)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/19, where GetParam() = ("video/x-raw, format=YV12", 322x242, 322x363, 98)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/20, where GetParam() = ("video/x-raw, format=I420", 322x242, 322x363, 100)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/21, where GetParam() = ("video/x-raw, format=GRAY16_LE", 640x480, 640x480, 8)</code> | PASS |
| <code>videoio/videoio_gstreamer.read_check/22, where GetParam() = ("video/x-raw, format=GRAY16_BE", 640x480, 640x480, 8)</code> | PASS |
| <code>videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov"</code> | FAIL |
| <code>videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"</code> | FAIL |
| <code>videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"</code> | FAIL |
| <code>videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"</code> | FAIL |
| <code>videoio/videoio_ffmpeg.write_big/NONE_avi_4096p, where GetParam() = ("", "avi", 4096x4096)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/DX50_avi_4096p, where GetParam() = ("DX50", "avi", 4096x4096)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/FLV1_avi_4096p, where GetParam() = ("FLV1", "avi", 4096x4096)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/H261_avi_288p, where GetParam() = ("H261", "avi", 352x288)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/H263_avi_576p, where GetParam() = ("H263", "avi", 704x576)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/I420_avi_4096p, where GetParam() = ("I420", "avi", 4096x4096)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/MJPG_avi_4096p, where GetParam() = ("MJPG", "avi", 4096x4096)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/mp4v_avi_4096p, where GetParam() = ("mp4v", "avi", 4096x4096)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/MPEG_avi_576p, where GetParam() = ("MPEG", "avi", 720x576)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/XVID_avi_4096p, where GetParam() = ("XVID", "avi", 4096x4096)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/H264_mp4_2160p, where GetParam() = ("H264", "mp4", 4096x2160)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/FFV1_avi_4096p, where GetParam() = ("FFV1", "avi", 4096x4096)</code> | PASS |
| <code>videoio/videoio_ffmpeg.write_big/FFV1_mkv_4096p, where GetParam() = ("FFV1", "mkv", 4096x4096)</code> | PASS |
| <code>videoio_read.threads/h264_0_RAW, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 0, true)</code> | PASS |
| <code>videoio_read.threads/h264_0_ENC, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 0, false)</code> | PASS |
| <code>videoio_read.threads/h264_1_RAW, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 1, true)</code> | PASS |
| <code>videoio_read.threads/h264_1_ENC, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 1, false)</code> | PASS |
| <code>videoio_read.threads/h264_2_RAW, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 2, true)</code> | PASS |
| <code>videoio_read.threads/h264_2_ENC, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 2, false)</code> | PASS |
| <code>videoio_read.threads/h264_50_RAW, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 50, true)</code> | PASS |
| <code>videoio_read.threads/h264_50_ENC, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 50, false)</code> | PASS |
| <code>videoio_read.threads/mjpg_avi_0_RAW, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 0, true)</code> | PASS |
| <code>videoio_read.threads/mjpg_avi_0_ENC, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 0, false)</code> | PASS |
| <code>videoio_read.threads/mjpg_avi_1_RAW, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 1, true)</code> | PASS |
| <code>videoio_read.threads/mjpg_avi_1_ENC, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 1, false)</code> | PASS |
| <code>videoio_read.threads/mjpg_avi_2_RAW, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 2, true)</code> | PASS |
| <code>videoio_read.threads/mjpg_avi_2_ENC, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 2, false)</code> | PASS |
| <code>videoio_read.threads/mjpg_avi_50_RAW, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 50, true)</code> | PASS |
| <code>videoio_read.threads/mjpg_avi_50_ENC, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 50, false)</code> | PASS |
| <code>videoio_container.read/0, where GetParam() = (FFMPEG, "video/big_buck_bunny", "h264", "h264", "h264", "I420")</code> | PASS |
| <code>videoio_container.read/1, where GetParam() = (FFMPEG, "video/big_buck_bunny", "h265", "h265", "hevc", "I420")</code> | PASS |
| <code>videoio_container.read/2, where GetParam() = (FFMPEG, "video/big_buck_bunny", "mjpg.avi", "mjpg", "MJPG", "I420")</code> | PASS |
| <code>videoio_container.read/3, where GetParam() = (FFMPEG, "video/sample_322x242_15frames.yuv420p.libx264", "mp4", "h264", "h264", "I420")</code> | PASS |
| <code>videoio_container_get.read/0, where GetParam() = (FFMPEG, "video/big_buck_bunny.mp4", 384, 672, 125, 483, 24)</code> | PASS |
| <code>videoio_container_get.read/1, where GetParam() = (FFMPEG, "video/big_buck_bunny.mjpg.avi", 384, 672, 125, 2713, 24)</code> | PASS |
| <code>videoio_container_get.read/2, where GetParam() = (FFMPEG, "video/sample_322x242_15frames.yuv420p.libx264.mp4", 242, 322, 15, 542, 25)</code> | PASS |
| <code>videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false)</code> | FAIL |
| <code>videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)</code> | FAIL |
| <code>videoio_encapsulate.write/2, where GetParam() = ("video/big_buck_bunny.wmv", "wmv", 12, 13, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/3, where GetParam() = ("video/big_buck_bunny.mp4", "mp4", 12, 13, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/4, where GetParam() = ("video/big_buck_bunny.mjpg.avi", "mp4", 0, 4, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/5, where GetParam() = ("video/big_buck_bunny.mov", "mp4", 12, 13, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/6, where GetParam() = ("video/big_buck_bunny.avi", "mp4", 125, 125, false, false)</code> | PASS |
| <code>videoio_encapsulate.write/7, where GetParam() = ("video/big_buck_bunny.mpg", "mp4", 12, 13, true, true)</code> | PASS |
| <code>videoio_encapsulate.write/8, where GetParam() = ("video/VID00003-20100701-2204.wmv", "wmv", 12, 13, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/9, where GetParam() = ("video/VID00003-20100701-2204.mpg", "mp4", 12, 13, false, false)</code> | PASS |
| <code>videoio_encapsulate.write/10, where GetParam() = ("video/VID00003-20100701-2204.avi", "mp4", 12, 13, false, false)</code> | PASS |
| <code>videoio_encapsulate.write/11, where GetParam() = ("video/VID00003-20100701-2204.3GP", "mp4", 51, 52, false, false)</code> | PASS |
| <code>videoio_encapsulate.write/12, where GetParam() = ("video/sample_sorenson.avi", "mp4", 12, 13, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/13, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libxvid.mp4", "mp4", 3, 4, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/14, where GetParam() = ("video/sample_322x242_15frames.yuv420p.mpeg2video.mp4", "mpg", 12, 13, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/15, where GetParam() = ("video/sample_322x242_15frames.yuv420p.mjpeg.mp4", "mp4", 0, 5, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true)</code> | FAIL |
| <code>videoio_encapsulate.write/17, where GetParam() = ("../cv/tracking/faceocc2/data/faceocc2.webm", "webm", 128, 129, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/18, where GetParam() = ("../cv/video/1920x1080.avi", "mp4", 12, 13, false, true)</code> | PASS |
| <code>videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true)</code> | FAIL |
| <code>videoio/ffmpeg_cap_properties.can_read_property/0, where GetParam() = ("video/big_buck_bunny.avi", { (47, 5851), (5, 24), (4, 384), (3, 672) })</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/0_VP80, where GetParam() = ("../cv/tracking/faceocc2/data/faceocc2.webm", "VP80")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/1_hevc, where GetParam() = ("video/big_buck_bunny.h265", "hevc")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/2_h264, where GetParam() = ("video/big_buck_bunny.h264", "h264")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/3_VP90, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libvpx-vp9.mp4", "VP90")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/4_AV01, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libaom-av1.mp4", "AV01")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/5_FMP4, where GetParam() = ("video/big_buck_bunny.mp4", "FMP4")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/6_mpg2, where GetParam() = ("video/sample_322x242_15frames.yuv420p.mpeg2video.mp4", "mpg2")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/7_MJPG, where GetParam() = ("video/sample_322x242_15frames.yuv420p.mjpeg.mp4", "MJPG")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/8_FMP4, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libxvid.mp4", "FMP4")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/9_hevc, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx265.mp4", "hevc")</code> | PASS |
| <code>videoio/ffmpeg_get_fourcc.check_short_codecs/10_h264, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "h264")</code> | PASS |
| <code>videoio_ffmpeg_16bit.basic/FFV1_avi_GRAY_SUP, where GetParam() = ("FFV1", "avi", false, true)</code> | PASS |
| <code>videoio_ffmpeg_16bit.basic/FFV1_mkv_GRAY_SUP, where GetParam() = ("FFV1", "mkv", false, true)</code> | PASS |
| <code>videoio_ffmpeg_16bit.basic/FFV1_avi_COLOR_NOT, where GetParam() = ("FFV1", "avi", true, false)</code> | PASS |
| <code>videoio_ffmpeg_16bit.basic/FFV1_mkv_COLOR_NOT, where GetParam() = ("FFV1", "mkv", true, false)</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC1_expected_CV_8U_isColor_true, where GetParam() = (2, 0, true, false, "input_CV_16UC1_expected_CV_8U_isColor_true")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC1_expected_CV_8U_isColor_true, where GetParam() = (0, 0, true, false, "input_CV_8UC1_expected_CV_8U_isColor_true")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC3_expected_CV_8U_isColor_true_valid, where GetParam() = (64, 0, true, true, "input_CV_8UC3_expected_CV_8U_isColor_true_valid")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC3_expected_CV_8U_isColor_true_valid, where GetParam() = (66, 0, true, true, "input_CV_16UC3_expected_CV_8U_isColor_true_valid")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC3_expected_CV_8U_isColor_false, where GetParam() = (64, 0, false, false, "input_CV_8UC3_expected_CV_8U_isColor_false")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC3_expected_CV_8U_isColor_false, where GetParam() = (66, 0, false, false, "input_CV_16UC3_expected_CV_8U_isColor_false")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC3_expected_CV_16U_isColor_false, where GetParam() = (64, 2, false, false, "input_CV_8UC3_expected_CV_16U_isColor_false")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC3_expected_CV_16U_isColor_false, where GetParam() = (66, 2, false, false, "input_CV_16UC3_expected_CV_16U_isColor_false")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC1_expected_CV_16U_isColor_false_valid, where GetParam() = (0, 2, false, true, "input_CV_8UC1_expected_CV_16U_isColor_false_valid")</code> | PASS |
| <code>videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC1_expected_CV_8U_isColor_false_valid, where GetParam() = (2, 0, false, true, "input_CV_16UC1_expected_CV_8U_isColor_false_valid")</code> | PASS |
| <code>videoio_ffmpeg_alpha_channel.write_read/0, where GetParam() = ("FFV1", "mkv")</code> | PASS |
| <code>videoio_ffmpeg_alpha_channel.write_read/1, where GetParam() = ("FFV1", "avi")</code> | PASS |
| <code>Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER)</code> | FAIL |
| <code>Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)</code> | FAIL |
| <code>Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER)</code> | FAIL |
