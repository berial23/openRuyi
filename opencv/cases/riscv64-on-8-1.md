# opencv_test_imgcodecs · 1–790

[Back to the test item](../riscv64-commands-and-output.md#on-8)

One invocation produced these results. Its exit status was <code>1</code>.

```sh
/usr/bin/opencv_test_imgcodecs
```

775 passed, 15 failed.

| Case | Result |
|---|---|
| <code>Imgcodecs_WebP.encode_decode_lossless_webp</code> | PASS |
| <code>Imgcodecs_WebP.encode_decode_lossy_webp</code> | PASS |
| <code>Imgcodecs_WebP.encode_decode_with_alpha_webp</code> | PASS |
| <code>Imgcodecs_WebP.encode_decode_LOSSLESS_MODE</code> | PASS |
| <code>Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp</code> | PASS |
| <code>Imgcodecs_WebP.imwriteanimation_rgba</code> | PASS |
| <code>Imgcodecs_WebP.imwriteanimation_rgb</code> | PASS |
| <code>Imgcodecs_WebP.imwritemulti_rgba</code> | PASS |
| <code>Imgcodecs_WebP.imwritemulti_rgb</code> | PASS |
| <code>Imgcodecs_WebP.imencode_rgba</code> | PASS |
| <code>Imgcodecs_Tiff.decode_tile16384x16384</code> | PASS |
| <code>Imgcodecs_Tiff.write_read_16bit_big_little_endian</code> | PASS |
| <code>Imgcodecs_Tiff.decode_tile_remainder</code> | PASS |
| <code>Imgcodecs_Tiff.decode_10_12_14</code> | PASS |
| <code>Imgcodecs_Tiff.decode_infinite_rowsperstrip</code> | PASS |
| <code>Imgcodecs_Tiff.readWrite_unsigned</code> | PASS |
| <code>Imgcodecs_Tiff.regression_29615_16UC4</code> | PASS |
| <code>Imgcodecs_Tiff.readWrite_32FC1</code> | PASS |
| <code>Imgcodecs_Tiff.readWrite_64FC1</code> | PASS |
| <code>Imgcodecs_Tiff.readWrite_32FC3_SGILOG</code> | PASS |
| <code>Imgcodecs_Tiff.readWrite_32FC3_RAW</code> | PASS |
| <code>Imgcodecs_Tiff.read_palette_color_image</code> | PASS |
| <code>Imgcodecs_Tiff.read_palette_color_image_rgb_and_bgr</code> | PASS |
| <code>Imgcodecs_Tiff.read_16bit_rgb_and_bgr</code> | PASS |
| <code>Imgcodecs_Tiff.read_4_bit_palette_color_image</code> | PASS |
| <code>Imgcodecs_Tiff.readWrite_predictor</code> | PASS |
| <code>Imgcodecs_Tiff.imdecode_no_exception_temporary_file_removed</code> | PASS |
| <code>Imgcodecs_Tiff.decode_black_and_write_image_pr12989_grayscale</code> | PASS |
| <code>Imgcodecs_Tiff.decode_black_and_write_image_pr12989_default</code> | PASS |
| <code>Imgcodecs_Tiff.decode_black_and_write_image_pr17275_grayscale</code> | PASS |
| <code>Imgcodecs_Tiff.decode_black_and_write_image_pr17275_default</code> | PASS |
| <code>Imgcodecs_Tiff.count_multipage</code> | PASS |
| <code>Imgcodecs_Tiff.read_multipage_indexed</code> | PASS |
| <code>Imgcodecs_Tiff.read_bigtiff_images</code> | PASS |
| <code>Imgcodecs_Tiff.read_junk</code> | PASS |
| <code>Imgcodecs_Tiff.support_webp</code> | PASS |
| <code>Imgcodecs_Tiff_Modes.write_multipage</code> | PASS |
| <code>Imgcodecs_SunRaster.invalid_maptype_returns_empty_29150</code> | PASS |
| <code>Imgcodecs_SunRaster.invalid_rastype_returns_empty</code> | PASS |
| <code>Imgcodecs_SunRaster.maptype_2_returns_empty</code> | PASS |
| <code>Imgcodecs_SunRaster.maptype_max_returns_empty</code> | PASS |
| <code>Imgcodecs_SunRaster.truncated_header_returns_empty</code> | PASS |
| <code>Imgcodecs_SunRaster.valid_8bpp_grayscale_decodes</code> | PASS |
| <code>Imgcodecs_Image.read_write_bmp</code> | PASS |
| <code>Imgcodecs_Image.regression_9376</code> | PASS |
| <code>Imgcodecs_Image.imread_overload</code> | PASS |
| <code>Imgcodecs_Image.write_umat</code> | PASS |
| <code>Imgcodecs_Image.multipage_collection_size</code> | PASS |
| <code>Imgcodecs_Image.multipage_collection_read_pages_iterator</code> | PASS |
| <code>Imgcodecs_Image.multipage_collection_two_iterator</code> | PASS |
| <code>Imgcodecs_Image.multipage_collection_operator_plusplus</code> | PASS |
| <code>Imgcodecs_Image.multipage_collection_backward_decoding</code> | PASS |
| <code>ImgCodecs.multipage_collection_decoding_range_based_for_loop_test</code> | PASS |
| <code>ImgCodecs.multipage_collection_two_iterator_operatorpp</code> | PASS |
| <code>Imgcodecs.imencodemulti_regression_26207</code> | PASS |
| <code>Imgcodecs.imencode_regression_26207_extra</code> | PASS |
| <code>Imgcodecs.imwrite_regression_26207_extra</code> | PASS |
| <code>Imgcodecs.decode_over2GB</code> | PASS |
| <code>Imgcodecs.non_regular_file</code> | PASS |
| <code>Imgcodecs.write_parameter_type</code> | PASS |
| <code>Imgcodecs.imdecode_user_buffer</code> | PASS |
| <code>Imgcodecs_Params.imwrite_regression_22752</code> | PASS |
| <code>Imgcodecs_Params.imencode_regression_22752</code> | PASS |
| <code>Imgcodecs_Png.write_big</code> | PASS |
| <code>Imgcodecs_Png.encode</code> | PASS |
| <code>Imgcodecs_Png.regression_ImreadVSCvtColor</code> | PASS |
| <code>Imgcodecs_Png.read_color_palette_with_alpha</code> | PASS |
| <code>Imgcodecs_Png.decode_regression27295</code> | PASS |
| <code>Imgcodecs_Png.decode_regression27744</code> | PASS |
| <code>Imgcodecs_Png.Read_Write_With_Exif</code> | PASS |
| <code>Imgcodecs_Png.Read_Write_With_Exif_Xmp_Iccp_cICP</code> | PASS |
| <code>Imgcodecs_Png.Read_Exif_From_Text</code> | PASS |
| <code>Imgcodecs_Png.Read_Exif_From_Text_oversized_length_rejected</code> | PASS |
| <code>Imgcodecs_Jpeg.encode_empty</code> | PASS |
| <code>Imgcodecs_Jpeg.encode_decode_progressive_jpeg</code> | PASS |
| <code>Imgcodecs_Jpeg.encode_decode_optimize_jpeg</code> | PASS |
| <code>Imgcodecs_Jpeg.encode_decode_rst_jpeg</code> | PASS |
| <code>Imgcodecs_Jpeg.encode_subsamplingfactor_default</code> | PASS |
| <code>Imgcodecs_Jpeg.encode_subsamplingfactor_usersetting_valid</code> | PASS |
| <code>Imgcodecs_Jpeg.encode_subsamplingfactor_usersetting_invalid</code> | PASS |
| <code>Imgcodecs_Jpeg.Read_Write_With_Exif</code> | PASS |
| <code>Imgcodecs_Bmp.read_rle8</code> | PASS |
| <code>Imgcodecs_Bmp.read_32bit_rgb</code> | PASS |
| <code>Imgcodecs_Bmp.rgba_bit_mask</code> | PASS |
| <code>Imgcodecs_Bmp.read_32bit_xrgb</code> | PASS |
| <code>Imgcodecs_Bmp.rgba_scale</code> | PASS |
| <code>Imgcodecs_Hdr.regression</code> | PASS |
| <code>Imgcodecs_Hdr.regression_imencode</code> | PASS |
| <code>Imgcodecs_Pam.read_write</code> | PASS |
| <code>Imgcodecs_Pam.decode_graya_as_gray</code> | PASS |
| <code>Imgcodecs_Pfm.read_write</code> | PASS |
| <code>Imgcodecs_Gif.read_gif_multi</code> | PASS |
| <code>Imgcodecs_Gif.read_gif_big</code> | PASS |
| <code>Imgcodecs_Gif.read_gif_multi_bgra</code> | PASS |
| <code>Imgcodecs_Gif.read_gif_special</code> | PASS |
| <code>Imgcodecs_Gif.write_gif_flags</code> | PASS |
| <code>Imgcodecs_Gif.write_gif_big</code> | PASS |
| <code>Imgcodecs_Gif.write_gif_multi</code> | PASS |
| <code>Imgcodecs_Gif.encode_IMREAD_GRAYSCALE</code> | PASS |
| <code>Imgcodecs_Gif.decode_disposal_method</code> | PASS |
| <code>Imgcodecs_Gif.imwriteanimation_rgba</code> | PASS |
| <code>Imgcodecs_EXR.readWrite_32FC1</code> | PASS |
| <code>Imgcodecs_EXR.readWrite_32FC3</code> | PASS |
| <code>Imgcodecs_EXR.readWrite_32FC7</code> | PASS |
| <code>Imgcodecs_EXR.readWrite_32FC1_half</code> | PASS |
| <code>Imgcodecs_EXR.readWrite_32FC3_half</code> | PASS |
| <code>Imgcodecs_EXR.readWrite_32FC1_PIZ</code> | PASS |
| <code>Imgcodecs_EXR.read_YA_ignore_alpha</code> | PASS |
| <code>Imgcodecs_EXR.read_YA_unchanged</code> | PASS |
| <code>Imgcodecs_EXR.read_YC_changeDepth</code> | PASS |
| <code>Imgcodecs_EXR.readwrite_YCA_ignore_alpha</code> | PASS |
| <code>Imgcodecs_EXR.read_YC_unchanged</code> | PASS |
| <code>Imgcodecs_EXR.readwrite_YCA_unchanged</code> | PASS |
| <code>Imgcodecs_EXR.readwrite_RGBA_togreyscale</code> | PASS |
| <code>Imgcodecs_EXR.read_RGBA_ignore_alpha</code> | PASS |
| <code>Imgcodecs_EXR.read_RGBA_unchanged</code> | PASS |
| <code>Imgcodecs_EXR.imencode_regression_26207_extra</code> | PASS |
| <code>Imgcodecs_EXR.imwrite_regression_26207_extra</code> | PASS |
| <code>Imgcodecs_Bool.imwrite_true_maps_to_255</code> | PASS |
| <code>Imgcodecs_BMP.encode_decode_over1GB_regression27789</code> | PASS |
| <code>Imgcodecs_BMP.write_read_over1GB_regression27789</code> | PASS |
| <code>Imgcodecs_APNG.imwriteanimation_rgba</code> | PASS |
| <code>Imgcodecs_APNG.imwriteanimation_rgba16u</code> | PASS |
| <code>Imgcodecs_APNG.imwriteanimation_rgb</code> | PASS |
| <code>Imgcodecs_APNG.imwriteanimation_gray</code> | PASS |
| <code>Imgcodecs_APNG.imwritemulti_rgba</code> | PASS |
| <code>Imgcodecs_APNG.imwritemulti_rgb</code> | PASS |
| <code>Imgcodecs_APNG.imwritemulti_gray</code> | PASS |
| <code>Imgcodecs_APNG.imwriteanimation_bgcolor</code> | PASS |
| <code>Imgcodecs_APNG.imencode_rgba</code> | PASS |
| <code>Imgcodecs_APNG.imdecode_animation</code> | PASS |
| <code>Imgcodecs_APNG.imencode_animation</code> | PASS |
| <code>Imgcodecs_APNG.animation_has_hidden_frame</code> | PASS |
| <code>Imgcodecs_APNG.animation_imread_preview</code> | PASS |
| <code>Imgcodecs_APNG.imread_animation_16u</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_qomit_LOSSLESS, where GetParam() = (-1, -1, 1)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_q80_LOSSY, where GetParam() = (-1, 80, 0)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_q101_LOSSLESS, where GetParam() = (-1, 101, 1)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_qomit_LOSSLESS, where GetParam() = (0, -1, 1)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_q80_LOSSY, where GetParam() = (0, 80, 0)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_q101_LOSSLESS, where GetParam() = (0, 101, 1)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_qomit_LOSSLESS, where GetParam() = (1, -1, 1)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_q80_LOSSLESS, where GetParam() = (1, 80, 1)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_q101_LOSSLESS, where GetParam() = (1, 101, 1)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_qomit_EXACT, where GetParam() = (2, -1, 2)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_q80_EXACT, where GetParam() = (2, 80, 2)</code> | PASS |
| <code>Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_q101_EXACT, where GetParam() = (2, 101, 2)</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge.regression/0, where GetParam() = (1073479680, 8UC1, IMREAD_COLOR)</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge.regression/1, where GetParam() = (2147483648, 16UC4, IMREAD_COLOR)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/0, where GetParam() = (8UC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/1, where GetParam() = (8UC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/2, where GetParam() = (8UC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/3, where GetParam() = (8SC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/4, where GetParam() = (8SC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/5, where GetParam() = (8SC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/6, where GetParam() = (16UC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/7, where GetParam() = (16UC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/8, where GetParam() = (16UC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/9, where GetParam() = (16SC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/10, where GetParam() = (16SC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/11, where GetParam() = (16SC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/12, where GetParam() = (32UC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/13, where GetParam() = (32UC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/14, where GetParam() = (32UC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/15, where GetParam() = (32SC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/16, where GetParam() = (32SC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/17, where GetParam() = (32SC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/18, where GetParam() = (64UC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/19, where GetParam() = (64UC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/20, where GetParam() = (64UC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/21, where GetParam() = (64SC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/22, where GetParam() = (64SC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/23, where GetParam() = (64SC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/24, where GetParam() = (32FC1, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/25, where GetParam() = (32FC3, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/26, where GetParam() = (32FC4, true)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/27, where GetParam() = (64FC1, false)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/28, where GetParam() = (64FC3, false)</code> | PASS |
| <code>AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/29, where GetParam() = (64FC4, false)</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage/0, where GetParam() = -1</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage/1, where GetParam() = 0</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage/2, where GetParam() = 1</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage/3, where GetParam() = 256</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage/4, where GetParam() = 2</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage/5, where GetParam() = 4</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/0, where GetParam() = -1</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/1, where GetParam() = 0</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/2, where GetParam() = 1</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/3, where GetParam() = 256</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/4, where GetParam() = 2</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/5, where GetParam() = 4</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/0, where GetParam() = -1</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/1, where GetParam() = 0</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/2, where GetParam() = 1</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/3, where GetParam() = 256</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/4, where GetParam() = 2</code> | PASS |
| <code>AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/5, where GetParam() = 4</code> | PASS |
| <code>compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/0, where GetParam() = -1</code> | PASS |
| <code>compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/1, where GetParam() = 1</code> | PASS |
| <code>compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/2, where GetParam() = 5</code> | PASS |
| <code>compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/3, where GetParam() = 8</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/UNKNOWN_0, where GetParam() = UNKNOWN_0</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/NONE, where GetParam() = NONE</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/LZW, where GetParam() = LZW</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/DEFLATE, where GetParam() = DEFLATE</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/ADOBE_DEFLATE, where GetParam() = ADOBE_DEFLATE</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/LZMA, where GetParam() = LZMA</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/ZSTD, where GetParam() = ZSTD</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/WEBP, where GetParam() = WEBP</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/JXL, where GetParam() = JXL</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/PIXARFILM, where GetParam() = PIXARFILM</code> | PASS |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9)</code> | FAIL |
| <code>Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)</code> | FAIL |
| <code>Imgcodecs_Resize.imread_reduce_flags/0, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_UNCHANGED, 1))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/1, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/2, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/3, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/4, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/5, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/6, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/7, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_UNCHANGED, 1))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/8, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/9, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/10, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/11, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/12, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/13, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/14, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_UNCHANGED, 1))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/15, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/16, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/17, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/18, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/19, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/20, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/0, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_UNCHANGED, 1))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/1, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/2, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/3, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/4, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/5, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/6, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/7, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_UNCHANGED, 1))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/8, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/9, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/10, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/11, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/12, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/13, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/14, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_UNCHANGED, 1))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/15, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/16, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/17, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/18, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/19, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/20, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_BGR/0, where GetParam() = "png"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_BGR/1, where GetParam() = "tiff"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_BGR/2, where GetParam() = "jpg"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_BGR/3, where GetParam() = "jp2"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_BGR/4, where GetParam() = "bmp"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_BGR/5, where GetParam() = "ppm"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_BGR/6, where GetParam() = "ras"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/0, where GetParam() = "png"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/1, where GetParam() = "tiff"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/2, where GetParam() = "jpg"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/3, where GetParam() = "jp2"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/4, where GetParam() = "bmp"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/5, where GetParam() = "ppm"</code> | PASS |
| <code>imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/6, where GetParam() = "ras"</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/0, where GetParam() = (0, 0)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/1, where GetParam() = (0, 1)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/2, where GetParam() = (0, 2)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/3, where GetParam() = (64, 0)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/4, where GetParam() = (64, 1)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/5, where GetParam() = (64, 2)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/6, where GetParam() = (2, 0)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/7, where GetParam() = (2, 1)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.decode/8, where GetParam() = (2, 2)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/0, where GetParam() = (0, 0)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/1, where GetParam() = (0, 1)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/2, where GetParam() = (0, 2)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/3, where GetParam() = (64, 0)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/4, where GetParam() = (64, 1)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/5, where GetParam() = (64, 2)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/6, where GetParam() = (2, 0)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/7, where GetParam() = (2, 1)</code> | PASS |
| <code>Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/8, where GetParam() = (2, 2)</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/0, where GetParam() = "basi0g01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/1, where GetParam() = "basi0g02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/2, where GetParam() = "basi0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/3, where GetParam() = "basi0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/4, where GetParam() = "basi0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/5, where GetParam() = "basi2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/6, where GetParam() = "basi2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/7, where GetParam() = "basi3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/8, where GetParam() = "basi3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/9, where GetParam() = "basi3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/10, where GetParam() = "basi3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/11, where GetParam() = "basi4a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/12, where GetParam() = "basi4a16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/13, where GetParam() = "basi6a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/14, where GetParam() = "basi6a16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/15, where GetParam() = "basn0g01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/16, where GetParam() = "basn0g02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/17, where GetParam() = "basn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/18, where GetParam() = "basn0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/19, where GetParam() = "basn0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/20, where GetParam() = "basn2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/21, where GetParam() = "basn2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/22, where GetParam() = "basn3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/23, where GetParam() = "basn3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/24, where GetParam() = "basn3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/25, where GetParam() = "basn3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/26, where GetParam() = "basn4a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/27, where GetParam() = "basn4a16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/28, where GetParam() = "basn6a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/29, where GetParam() = "basn6a16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/30, where GetParam() = "bgai4a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/31, where GetParam() = "bgai4a16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/32, where GetParam() = "bgan6a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/33, where GetParam() = "bgan6a16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/34, where GetParam() = "bgbn4a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/35, where GetParam() = "bggn4a16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/36, where GetParam() = "bgwn6a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/37, where GetParam() = "bgyn6a16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/38, where GetParam() = "ccwn2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/39, where GetParam() = "ccwn3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/40, where GetParam() = "cdfn2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/41, where GetParam() = "cdhn2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/42, where GetParam() = "cdsn2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/43, where GetParam() = "cdun2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/44, where GetParam() = "ch1n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/45, where GetParam() = "ch2n3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/46, where GetParam() = "cm0n0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/47, where GetParam() = "cm7n0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/48, where GetParam() = "cm9n0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/49, where GetParam() = "cs3n2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/50, where GetParam() = "cs3n3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/51, where GetParam() = "cs5n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/52, where GetParam() = "cs5n3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/53, where GetParam() = "cs8n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/54, where GetParam() = "cs8n3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/55, where GetParam() = "ct0n0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/56, where GetParam() = "ct1n0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/57, where GetParam() = "cten0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/58, where GetParam() = "ctfn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/59, where GetParam() = "ctgn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/60, where GetParam() = "cthn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/61, where GetParam() = "ctjn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/62, where GetParam() = "ctzn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/63, where GetParam() = "exif2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/64, where GetParam() = "f00n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/65, where GetParam() = "f00n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/66, where GetParam() = "f01n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/67, where GetParam() = "f01n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/68, where GetParam() = "f02n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/69, where GetParam() = "f02n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/70, where GetParam() = "f03n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/71, where GetParam() = "f03n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/72, where GetParam() = "f04n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/73, where GetParam() = "f04n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/74, where GetParam() = "f99n0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/75, where GetParam() = "g03n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/76, where GetParam() = "g04n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/77, where GetParam() = "g05n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/78, where GetParam() = "g07n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/79, where GetParam() = "g10n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/80, where GetParam() = "g10n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/81, where GetParam() = "g10n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/82, where GetParam() = "g25n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/83, where GetParam() = "oi1n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/84, where GetParam() = "oi1n2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/85, where GetParam() = "oi2n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/86, where GetParam() = "oi2n2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/87, where GetParam() = "oi4n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/88, where GetParam() = "oi4n2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/89, where GetParam() = "oi9n0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/90, where GetParam() = "oi9n2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/91, where GetParam() = "pp0n2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/92, where GetParam() = "pp0n6a08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/93, where GetParam() = "ps1n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/94, where GetParam() = "ps1n2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/95, where GetParam() = "ps2n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/96, where GetParam() = "ps2n2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/97, where GetParam() = "s01i3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/98, where GetParam() = "s01n3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/99, where GetParam() = "s02i3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/100, where GetParam() = "s02n3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/101, where GetParam() = "s03i3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/102, where GetParam() = "s03n3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/103, where GetParam() = "s04i3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/104, where GetParam() = "s04n3p01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/105, where GetParam() = "s05i3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/106, where GetParam() = "s05n3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/107, where GetParam() = "s06i3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/108, where GetParam() = "s06n3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/109, where GetParam() = "s07i3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/110, where GetParam() = "s07n3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/111, where GetParam() = "s08i3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/112, where GetParam() = "s08n3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/113, where GetParam() = "s09i3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/114, where GetParam() = "s09n3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/115, where GetParam() = "s32i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/116, where GetParam() = "s32n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/117, where GetParam() = "s33i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/118, where GetParam() = "s33n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/119, where GetParam() = "s34i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/120, where GetParam() = "s34n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/121, where GetParam() = "s35i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/122, where GetParam() = "s35n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/123, where GetParam() = "s36i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/124, where GetParam() = "s36n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/125, where GetParam() = "s37i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/126, where GetParam() = "s37n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/127, where GetParam() = "s38i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/128, where GetParam() = "s38n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/129, where GetParam() = "s39i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/130, where GetParam() = "s39n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/131, where GetParam() = "s40i3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/132, where GetParam() = "s40n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/133, where GetParam() = "tbbn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/134, where GetParam() = "tbbn2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/135, where GetParam() = "tbbn3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/136, where GetParam() = "tbgn2c16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/137, where GetParam() = "tbgn3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/138, where GetParam() = "tbrn2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/139, where GetParam() = "tbwn0g16"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/140, where GetParam() = "tbwn3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/141, where GetParam() = "tbyn3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/142, where GetParam() = "tm3n3p02"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/143, where GetParam() = "tp0n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/144, where GetParam() = "tp0n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/145, where GetParam() = "tp0n3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/146, where GetParam() = "tp1n3p08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/147, where GetParam() = "z00n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/148, where GetParam() = "z03n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/149, where GetParam() = "z06n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite.decode/150, where GetParam() = "z09n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/0, where GetParam() = "g03n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/1, where GetParam() = "g03n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/2, where GetParam() = "g04n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/3, where GetParam() = "g04n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/4, where GetParam() = "g05n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/5, where GetParam() = "g05n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/6, where GetParam() = "g07n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/7, where GetParam() = "g07n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/8, where GetParam() = "g25n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Gamma.decode/9, where GetParam() = "g25n3p04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/0, where GetParam() = "xc1n0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/1, where GetParam() = "xc9n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/2, where GetParam() = "xcrn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/3, where GetParam() = "xcsn0g01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/4, where GetParam() = "xd0n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/5, where GetParam() = "xd3n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/6, where GetParam() = "xd9n2c08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/7, where GetParam() = "xdtn0g01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/8, where GetParam() = "xhdn0g08"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/9, where GetParam() = "xlfn0g04"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/10, where GetParam() = "xs1n0g01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/11, where GetParam() = "xs2n0g01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/12, where GetParam() = "xs4n0g01"</code> | PASS |
| <code>Imgcodecs_Png_PngSuite_Corrupted.decode/13, where GetParam() = "xs7n0g01"</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)</code> | FAIL |
| <code>Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)</code> | FAIL |
| <code>Imgcodecs_Png_Encode.params/2, where GetParam() = ("f01n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_SUB, 6)</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/3, where GetParam() = ("f01n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_SUB, 6)</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/4, where GetParam() = ("f02n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_UP, 6)</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/5, where GetParam() = ("f02n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_UP, 6)</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)</code> | FAIL |
| <code>Imgcodecs_Png_Encode.params/7, where GetParam() = ("f03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/8, where GetParam() = ("f04n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_PAETH, 6)</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/9, where GetParam() = ("f04n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_PAETH, 6)</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3)</code> | FAIL |
| <code>Imgcodecs_Png_Encode.params/11, where GetParam() = ("z06n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 6)</code> | PASS |
| <code>Imgcodecs_Png_Encode.params/12, where GetParam() = ("z09n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 9)</code> | PASS |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/0, where GetParam() = ("../perf/512x512.png", 0, 788279)</code> | PASS |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503)</code> | FAIL |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)</code> | FAIL |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)</code> | FAIL |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)</code> | FAIL |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)</code> | FAIL |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)</code> | FAIL |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)</code> | FAIL |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)</code> | FAIL |
| <code>Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)</code> | FAIL |
| <code>Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/0, where GetParam() = 5</code> | PASS |
| <code>Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/1, where GetParam() = 6</code> | PASS |
| <code>Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/2, where GetParam() = 8192</code> | PASS |
| <code>Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/3, where GetParam() = 131072</code> | PASS |
| <code>Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/4, where GetParam() = 262144</code> | PASS |
| <code>Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/5, where GetParam() = 1048576</code> | PASS |
| <code>Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/6, where GetParam() = 1048577</code> | PASS |
| <code>Imgcodecs_Jpeg_decode_cmyk.regression25274/0, where GetParam() = 1</code> | PASS |
| <code>Imgcodecs_Jpeg_decode_cmyk.regression25274/1, where GetParam() = 256</code> | PASS |
| <code>Imgcodecs_Jpeg_decode_cmyk.regression25274/2, where GetParam() = 0</code> | PASS |
| <code>Imgcodecs_Jpeg_decode_cmyk.regression25274/3, where GetParam() = 4</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/0, where GetParam() = (70, 70)</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/1, where GetParam() = (70, 95)</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/2, where GetParam() = (70, 100)</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/3, where GetParam() = (95, 70)</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/4, where GetParam() = (95, 95)</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/5, where GetParam() = (95, 100)</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/6, where GetParam() = (100, 70)</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/7, where GetParam() = (100, 95)</code> | PASS |
| <code>Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/8, where GetParam() = (100, 100)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/0, where GetParam() = ("readwrite/Rome.jp2", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/1, where GetParam() = ("readwrite/Rome.jp2", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/2, where GetParam() = ("readwrite/Rome.jp2", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/3, where GetParam() = ("readwrite/Rome.jp2", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/4, where GetParam() = ("readwrite/Rome.jp2", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/5, where GetParam() = ("readwrite/Rome.jp2", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/6, where GetParam() = ("readwrite/Bretagne2.jp2", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/7, where GetParam() = ("readwrite/Bretagne2.jp2", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/8, where GetParam() = ("readwrite/Bretagne2.jp2", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/9, where GetParam() = ("readwrite/Bretagne2.jp2", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/10, where GetParam() = ("readwrite/Bretagne2.jp2", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/11, where GetParam() = ("readwrite/Bretagne2.jp2", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/12, where GetParam() = ("readwrite/Bretagne2.jp2", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/13, where GetParam() = ("readwrite/Bretagne2.jp2", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/14, where GetParam() = ("readwrite/Bretagne2.jp2", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/15, where GetParam() = ("readwrite/Bretagne2.jp2", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/16, where GetParam() = ("readwrite/Bretagne2.jp2", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/17, where GetParam() = ("readwrite/Bretagne2.jp2", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/18, where GetParam() = ("readwrite/Grey.jp2", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/19, where GetParam() = ("readwrite/Grey.jp2", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/20, where GetParam() = ("readwrite/Grey.jp2", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/21, where GetParam() = ("readwrite/Grey.jp2", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/22, where GetParam() = ("readwrite/Grey.jp2", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/23, where GetParam() = ("readwrite/Grey.jp2", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/24, where GetParam() = ("readwrite/Grey.jp2", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/25, where GetParam() = ("readwrite/Grey.jp2", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/26, where GetParam() = ("readwrite/Grey.jp2", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/27, where GetParam() = ("readwrite/Grey.jp2", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/28, where GetParam() = ("readwrite/Grey.jp2", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/29, where GetParam() = ("readwrite/Grey.jp2", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/30, where GetParam() = ("readwrite/balloon.j2c", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/31, where GetParam() = ("readwrite/balloon.j2c", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/32, where GetParam() = ("readwrite/balloon.j2c", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/33, where GetParam() = ("readwrite/balloon.j2c", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/34, where GetParam() = ("readwrite/balloon.j2c", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/35, where GetParam() = ("readwrite/balloon.j2c", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/36, where GetParam() = ("readwrite/color_palette_alpha.png", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/37, where GetParam() = ("readwrite/color_palette_alpha.png", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/38, where GetParam() = ("readwrite/color_palette_alpha.png", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/39, where GetParam() = ("readwrite/color_palette_alpha.png", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/40, where GetParam() = ("readwrite/color_palette_alpha.png", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/41, where GetParam() = ("readwrite/color_palette_alpha.png", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/42, where GetParam() = ("readwrite/multipage.tif", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/43, where GetParam() = ("readwrite/multipage.tif", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/44, where GetParam() = ("readwrite/multipage.tif", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/45, where GetParam() = ("readwrite/multipage.tif", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/46, where GetParam() = ("readwrite/multipage.tif", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/47, where GetParam() = ("readwrite/multipage.tif", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/48, where GetParam() = ("readwrite/ordinary.bmp", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/49, where GetParam() = ("readwrite/ordinary.bmp", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/50, where GetParam() = ("readwrite/ordinary.bmp", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/51, where GetParam() = ("readwrite/ordinary.bmp", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/52, where GetParam() = ("readwrite/ordinary.bmp", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/53, where GetParam() = ("readwrite/ordinary.bmp", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/54, where GetParam() = ("readwrite/rle8.bmp", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/55, where GetParam() = ("readwrite/rle8.bmp", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/56, where GetParam() = ("readwrite/rle8.bmp", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/57, where GetParam() = ("readwrite/rle8.bmp", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/58, where GetParam() = ("readwrite/rle8.bmp", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/59, where GetParam() = ("readwrite/rle8.bmp", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/60, where GetParam() = ("readwrite/test_1_c1.jpg", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/61, where GetParam() = ("readwrite/test_1_c1.jpg", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/62, where GetParam() = ("readwrite/test_1_c1.jpg", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/63, where GetParam() = ("readwrite/test_1_c1.jpg", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/64, where GetParam() = ("readwrite/test_1_c1.jpg", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/65, where GetParam() = ("readwrite/test_1_c1.jpg", 4)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/66, where GetParam() = ("readwrite/rle.hdr", -1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/67, where GetParam() = ("readwrite/rle.hdr", 0)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/68, where GetParam() = ("readwrite/rle.hdr", 1)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/69, where GetParam() = ("readwrite/rle.hdr", 256)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/70, where GetParam() = ("readwrite/rle.hdr", 2)</code> | PASS |
| <code>All/Imgcodecs_FileMode.regression/71, where GetParam() = ("readwrite/rle.hdr", 4)</code> | PASS |
| <code>GDAL/Imgcodecs_FileMode.regression/0, where GetParam() = ("readwrite/color_palette_alpha.png", 8)</code> | PASS |
| <code>GDAL/Imgcodecs_FileMode.regression/1, where GetParam() = ("readwrite/multipage.tif", 8)</code> | PASS |
| <code>GDAL/Imgcodecs_FileMode.regression/2, where GetParam() = ("readwrite/ordinary.bmp", 8)</code> | PASS |
| <code>GDAL/Imgcodecs_FileMode.regression/3, where GetParam() = ("readwrite/test_1_c1.jpg", 8)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/0, where GetParam() = (".png", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/1, where GetParam() = (".png", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/2, where GetParam() = (".png", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/3, where GetParam() = (".png", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/4, where GetParam() = (".png", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/5, where GetParam() = (".tiff", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/6, where GetParam() = (".tiff", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/7, where GetParam() = (".tiff", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/8, where GetParam() = (".tiff", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/9, where GetParam() = (".tiff", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/10, where GetParam() = (".jpg", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/11, where GetParam() = (".jpg", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/12, where GetParam() = (".jpg", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/13, where GetParam() = (".jpg", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/14, where GetParam() = (".jpg", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/15, where GetParam() = (".bmp", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/16, where GetParam() = (".bmp", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/17, where GetParam() = (".bmp", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/18, where GetParam() = (".bmp", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/19, where GetParam() = (".bmp", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/20, where GetParam() = (".pam", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/21, where GetParam() = (".pam", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/22, where GetParam() = (".pam", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/23, where GetParam() = (".pam", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/24, where GetParam() = (".pam", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/25, where GetParam() = (".ppm", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/26, where GetParam() = (".ppm", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/27, where GetParam() = (".ppm", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/28, where GetParam() = (".ppm", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/29, where GetParam() = (".ppm", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/30, where GetParam() = (".pgm", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/31, where GetParam() = (".pgm", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/32, where GetParam() = (".pgm", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/33, where GetParam() = (".pgm", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/34, where GetParam() = (".pgm", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/35, where GetParam() = (".pbm", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/36, where GetParam() = (".pbm", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/37, where GetParam() = (".pbm", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/38, where GetParam() = (".pbm", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/39, where GetParam() = (".pbm", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/40, where GetParam() = (".pnm", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/41, where GetParam() = (".pnm", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/42, where GetParam() = (".pnm", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/43, where GetParam() = (".pnm", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/44, where GetParam() = (".pnm", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/45, where GetParam() = (".pfm", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/46, where GetParam() = (".pfm", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/47, where GetParam() = (".pfm", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/48, where GetParam() = (".pfm", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/49, where GetParam() = (".pfm", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/50, where GetParam() = (".gif", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/51, where GetParam() = (".gif", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/52, where GetParam() = (".gif", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/53, where GetParam() = (".gif", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/54, where GetParam() = (".gif", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/55, where GetParam() = (".webp", 640x480)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/56, where GetParam() = (".webp", 1280x960)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/57, where GetParam() = (".webp", 1920x1440)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/58, where GetParam() = (".webp", 2560x1920)</code> | PASS |
| <code>All/Imgcodecs_ExtSize.write_imageseq/59, where GetParam() = (".webp", 3200x2400)</code> | PASS |
| <code>All/Imgcodecs_pbm.write_read/0, where GetParam() = false</code> | PASS |
| <code>All/Imgcodecs_pbm.write_read/1, where GetParam() = true</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/0, where GetParam() = ".png"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/1, where GetParam() = ".tiff"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/2, where GetParam() = ".jpg"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/3, where GetParam() = ".bmp"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/4, where GetParam() = ".pam"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/5, where GetParam() = ".ppm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/6, where GetParam() = ".pgm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/7, where GetParam() = ".pbm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/8, where GetParam() = ".pnm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/9, where GetParam() = ".pfm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/10, where GetParam() = ".gif"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.encode_regression27557/11, where GetParam() = ".webp"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/0, where GetParam() = ".png"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/1, where GetParam() = ".tiff"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/2, where GetParam() = ".jpg"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/3, where GetParam() = ".bmp"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/4, where GetParam() = ".pam"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/5, where GetParam() = ".ppm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/6, where GetParam() = ".pgm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/7, where GetParam() = ".pbm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/8, where GetParam() = ".pnm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/9, where GetParam() = ".pfm"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/10, where GetParam() = ".gif"</code> | PASS |
| <code>All/Imgcodecs_invalid_key.write_regression27557/11, where GetParam() = ".webp"</code> | PASS |
| <code>All/Imgcodecs_bmp_compress.rgba32bpp/0, where GetParam() = IMWRITE_BMP_COMPRESSION_RGB</code> | PASS |
| <code>All/Imgcodecs_bmp_compress.rgba32bpp/1, where GetParam() = IMWRITE_BMP_COMPRESSION_BITFIELDS</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/0, where GetParam() = "basi3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/1, where GetParam() = "basi3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/2, where GetParam() = "basi3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/3, where GetParam() = "basn3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/4, where GetParam() = "basn3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/5, where GetParam() = "basn3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/6, where GetParam() = "ccwn3p08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/7, where GetParam() = "cdfn2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/8, where GetParam() = "cdhn2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/9, where GetParam() = "cdsn2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/10, where GetParam() = "cdun2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/11, where GetParam() = "ch1n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/12, where GetParam() = "cs3n3p08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/13, where GetParam() = "cs5n2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/14, where GetParam() = "cs5n3p08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/15, where GetParam() = "cs8n2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/16, where GetParam() = "cs8n3p08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/17, where GetParam() = "exif2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/18, where GetParam() = "g03n2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/19, where GetParam() = "g03n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/20, where GetParam() = "g04n2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/21, where GetParam() = "g04n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/22, where GetParam() = "g05n2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/23, where GetParam() = "g05n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/24, where GetParam() = "g07n2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/25, where GetParam() = "g07n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/26, where GetParam() = "g10n2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/27, where GetParam() = "g10n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/0, where GetParam() = ("gif_bgra1", 53287)</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/1, where GetParam() = ("gif_bgra2", 52651)</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/2, where GetParam() = ("gif_bgra3", 54809)</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/3, where GetParam() = ("gif_bgra4", 57562)</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/4, where GetParam() = ("gif_bgra5", 56733)</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/5, where GetParam() = ("gif_bgra6", 52110)</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/0, where GetParam() = "g25n2c08"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/1, where GetParam() = "g25n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/2, where GetParam() = "s01i3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/3, where GetParam() = "s01n3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/4, where GetParam() = "s02i3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/5, where GetParam() = "s02n3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/6, where GetParam() = "s03i3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/7, where GetParam() = "s03n3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/8, where GetParam() = "s04i3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/9, where GetParam() = "s04n3p01"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/10, where GetParam() = "s05i3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/11, where GetParam() = "s05n3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/12, where GetParam() = "s06i3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/13, where GetParam() = "s06n3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/14, where GetParam() = "s07i3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/15, where GetParam() = "s07n3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/16, where GetParam() = "s08i3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/17, where GetParam() = "s08n3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/18, where GetParam() = "s09i3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/19, where GetParam() = "s09n3p02"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/20, where GetParam() = "s32i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/21, where GetParam() = "s32n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/22, where GetParam() = "s33i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/23, where GetParam() = "s33n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/24, where GetParam() = "s34i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/25, where GetParam() = "s34n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/26, where GetParam() = "s35i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/27, where GetParam() = "s35n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/28, where GetParam() = "s36i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/29, where GetParam() = "s36n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/30, where GetParam() = "s37i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/31, where GetParam() = "s37n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/32, where GetParam() = "s38i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/33, where GetParam() = "s38n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/34, where GetParam() = "s39i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/35, where GetParam() = "s39n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/36, where GetParam() = "s40i3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/37, where GetParam() = "s40n3p04"</code> | PASS |
| <code>Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/38, where GetParam() = "tp0n3p08"</code> | PASS |
| <code>Imgcodecs_Gif_loop_count.imwriteanimation/0, where GetParam() = -1</code> | PASS |
| <code>Imgcodecs_Gif_loop_count.imwriteanimation/1, where GetParam() = 0</code> | PASS |
| <code>Imgcodecs_Gif_loop_count.imwriteanimation/2, where GetParam() = 1</code> | PASS |
| <code>Imgcodecs_Gif_loop_count.imwriteanimation/3, where GetParam() = 2</code> | PASS |
| <code>Imgcodecs_Gif_loop_count.imwriteanimation/4, where GetParam() = 65534</code> | PASS |
| <code>Imgcodecs_Gif_loop_count.imwriteanimation/5, where GetParam() = 65535</code> | PASS |
| <code>Imgcodecs_Gif_loop_count.imwriteanimation/6, where GetParam() = 65536</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/0, where GetParam() = -1</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/1, where GetParam() = 0</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/2, where GetParam() = 1</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/3, where GetParam() = 9</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/4, where GetParam() = 10</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/5, where GetParam() = 50</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/6, where GetParam() = 100</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/7, where GetParam() = 1000</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/8, where GetParam() = 655340</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/9, where GetParam() = 655350</code> | PASS |
| <code>Imgcodecs_Gif_duration.imwriteanimation/10, where GetParam() = 655360</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/0, where GetParam() = "readwrite/testExifOrientation_1.jpg"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/1, where GetParam() = "readwrite/testExifOrientation_2.jpg"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/2, where GetParam() = "readwrite/testExifOrientation_3.jpg"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/3, where GetParam() = "readwrite/testExifOrientation_4.jpg"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/4, where GetParam() = "readwrite/testExifOrientation_5.jpg"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/5, where GetParam() = "readwrite/testExifOrientation_6.jpg"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/6, where GetParam() = "readwrite/testExifOrientation_7.jpg"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/7, where GetParam() = "readwrite/testExifOrientation_8.jpg"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/8, where GetParam() = "readwrite/testExifOrientation_1.png"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/9, where GetParam() = "readwrite/testExifOrientation_2.png"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/10, where GetParam() = "readwrite/testExifOrientation_3.png"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/11, where GetParam() = "readwrite/testExifOrientation_4.png"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/12, where GetParam() = "readwrite/testExifOrientation_5.png"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/13, where GetParam() = "readwrite/testExifOrientation_6.png"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/14, where GetParam() = "readwrite/testExifOrientation_7.png"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/15, where GetParam() = "readwrite/testExifOrientation_8.png"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/16, where GetParam() = "readwrite/testExifOrientation_1.webp"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/17, where GetParam() = "readwrite/testExifOrientation_2.webp"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/18, where GetParam() = "readwrite/testExifOrientation_3.webp"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/19, where GetParam() = "readwrite/testExifOrientation_4.webp"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/20, where GetParam() = "readwrite/testExifOrientation_5.webp"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/21, where GetParam() = "readwrite/testExifOrientation_6.webp"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/22, where GetParam() = "readwrite/testExifOrientation_7.webp"</code> | PASS |
| <code>Imgcodecs/Exif.exif_orientation/23, where GetParam() = "readwrite/testExifOrientation_8.webp"</code> | PASS |
| <code>Imgcodecs/ReadExif_Sanity.Check/0, where GetParam() = ("readwrite/testExifOrientation_3.jpg", 916, "Photoshop", 120, 3597, 940)</code> | PASS |
| <code>Imgcodecs/ReadExif_Sanity.Check/1, where GetParam() = ("readwrite/testExifOrientation_5.png", 112, "ExifTool", 102, 505, 0)</code> | PASS |
| <code>Imgcodecs_ImageCollection.animations/0, where GetParam() = ".gif"</code> | PASS |
| <code>Imgcodecs_ImageCollection.animations/1, where GetParam() = ".png"</code> | PASS |
| <code>Imgcodecs_ImageCollection.animations/2, where GetParam() = ".tiff"</code> | PASS |
| <code>Imgcodecs_ImageCollection.animations/3, where GetParam() = ".webp"</code> | PASS |
