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

<a id="on-8"></a>

## 8. opencv_test_imgcodecs · 790 cases · 775 passed, 15 failed

Image encoding and decoding.

```sh
/usr/bin/opencv_test_imgcodecs
```

<details>
<summary>Command output · exit 1</summary>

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
[==========] Running 790 tests from 51 test cases.
[----------] Global test environment set-up.
[----------] 10 tests from Imgcodecs_WebP
[ RUN      ] Imgcodecs_WebP.encode_decode_lossless_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossless_webp (478 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_lossy_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossy_webp (1317 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_with_alpha_webp
[       OK ] Imgcodecs_WebP.encode_decode_with_alpha_webp (447 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE
[       OK ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE (1 ms)
[ RUN      ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp
[       OK ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp (123 ms)
[ RUN      ] Imgcodecs_WebP.imwriteanimation_rgba
[       OK ] Imgcodecs_WebP.imwriteanimation_rgba (22 ms)
[ RUN      ] Imgcodecs_WebP.imwriteanimation_rgb
[       OK ] Imgcodecs_WebP.imwriteanimation_rgb (9 ms)
[ RUN      ] Imgcodecs_WebP.imwritemulti_rgba
[       OK ] Imgcodecs_WebP.imwritemulti_rgba (17 ms)
[ RUN      ] Imgcodecs_WebP.imwritemulti_rgb
[       OK ] Imgcodecs_WebP.imwritemulti_rgb (8 ms)
[ RUN      ] Imgcodecs_WebP.imencode_rgba
[       OK ] Imgcodecs_WebP.imencode_rgba (5 ms)
[----------] 10 tests from Imgcodecs_WebP (2427 ms total)

[----------] 26 tests from Imgcodecs_Tiff
[ RUN      ] Imgcodecs_Tiff.decode_tile16384x16384
[       OK ] Imgcodecs_Tiff.decode_tile16384x16384 (3947 ms)
[ RUN      ] Imgcodecs_Tiff.write_read_16bit_big_little_endian
[ERROR:0@6.387] global grfmt_tiff.cpp:117 TIFF_Error TIFFAdvanceDirectory: Error fetching directory link
[ERROR:0@6.387] global grfmt_tiff.cpp:117 TIFF_Error TIFFAdvanceDirectory: Error fetching directory link
[       OK ] Imgcodecs_Tiff.write_read_16bit_big_little_endian (2 ms)
[ RUN      ] Imgcodecs_Tiff.decode_tile_remainder
[       OK ] Imgcodecs_Tiff.decode_tile_remainder (2 ms)
[ RUN      ] Imgcodecs_Tiff.decode_10_12_14
[       OK ] Imgcodecs_Tiff.decode_10_12_14 (2 ms)
[ RUN      ] Imgcodecs_Tiff.decode_infinite_rowsperstrip
[       OK ] Imgcodecs_Tiff.decode_infinite_rowsperstrip (1 ms)
[ RUN      ] Imgcodecs_Tiff.readWrite_unsigned
[       OK ] Imgcodecs_Tiff.readWrite_unsigned (1 ms)
[ RUN      ] Imgcodecs_Tiff.regression_29615_16UC4
[ WARN:0@6.394] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] Imgcodecs_Tiff.regression_29615_16UC4 (0 ms)
[ RUN      ] Imgcodecs_Tiff.readWrite_32FC1
[       OK ] Imgcodecs_Tiff.readWrite_32FC1 (1 ms)
[ RUN      ] Imgcodecs_Tiff.readWrite_64FC1
[       OK ] Imgcodecs_Tiff.readWrite_64FC1 (1 ms)
[ RUN      ] Imgcodecs_Tiff.readWrite_32FC3_SGILOG
[       OK ] Imgcodecs_Tiff.readWrite_32FC3_SGILOG (2 ms)
[ RUN      ] Imgcodecs_Tiff.readWrite_32FC3_RAW
[       OK ] Imgcodecs_Tiff.readWrite_32FC3_RAW (1 ms)
[ RUN      ] Imgcodecs_Tiff.read_palette_color_image
[       OK ] Imgcodecs_Tiff.read_palette_color_image (0 ms)
[ RUN      ] Imgcodecs_Tiff.read_palette_color_image_rgb_and_bgr
[       OK ] Imgcodecs_Tiff.read_palette_color_image_rgb_and_bgr (1 ms)
[ RUN      ] Imgcodecs_Tiff.read_16bit_rgb_and_bgr
[       OK ] Imgcodecs_Tiff.read_16bit_rgb_and_bgr (0 ms)
[ RUN      ] Imgcodecs_Tiff.read_4_bit_palette_color_image
[       OK ] Imgcodecs_Tiff.read_4_bit_palette_color_image (0 ms)
[ RUN      ] Imgcodecs_Tiff.readWrite_predictor
[ WARN:0@6.402] global grfmt_tiff.cpp:123 TIFF_Warning TIFFWriteDirectorySec: Creating TIFF with legacy Deflate codec identifier, COMPRESSION_ADOBE_DEFLATE is more widely supported
[       OK ] Imgcodecs_Tiff.readWrite_predictor (3 ms)
[ RUN      ] Imgcodecs_Tiff.imdecode_no_exception_temporary_file_removed
[       OK ] Imgcodecs_Tiff.imdecode_no_exception_temporary_file_removed (34 ms)
[ RUN      ] Imgcodecs_Tiff.decode_black_and_write_image_pr12989_grayscale
[       OK ] Imgcodecs_Tiff.decode_black_and_write_image_pr12989_grayscale (1 ms)
[ RUN      ] Imgcodecs_Tiff.decode_black_and_write_image_pr12989_default
[       OK ] Imgcodecs_Tiff.decode_black_and_write_image_pr12989_default (0 ms)
[ RUN      ] Imgcodecs_Tiff.decode_black_and_write_image_pr17275_grayscale
[       OK ] Imgcodecs_Tiff.decode_black_and_write_image_pr17275_grayscale (0 ms)
[ RUN      ] Imgcodecs_Tiff.decode_black_and_write_image_pr17275_default
[       OK ] Imgcodecs_Tiff.decode_black_and_write_image_pr17275_default (0 ms)
[ RUN      ] Imgcodecs_Tiff.count_multipage
[       OK ] Imgcodecs_Tiff.count_multipage (1 ms)
[ RUN      ] Imgcodecs_Tiff.read_multipage_indexed
[       OK ] Imgcodecs_Tiff.read_multipage_indexed (517 ms)
[ RUN      ] Imgcodecs_Tiff.read_bigtiff_images
[       OK ] Imgcodecs_Tiff.read_bigtiff_images (2 ms)
[ RUN      ] Imgcodecs_Tiff.read_junk
[ERROR:0@6.957] global grfmt_tiff.cpp:117 TIFF_Error Failed to allocate memory for to read TIFF directory (0 elements of 12 bytes each)
[ERROR:0@6.957] global grfmt_tiff.cpp:117 TIFF_Error TIFFReadDirectory: Failed to read directory at offset 8
[       OK ] Imgcodecs_Tiff.read_junk (0 ms)
[ RUN      ] Imgcodecs_Tiff.support_webp
[ WARN:0@6.961] global grfmt_tiff.cpp:1383 writeLibTiff The value(50001) for IMWRITE_TIFF_COMPRESSION is not available, It is fallbacked to IMWRITE_TIFF_COMPRESSION_LZW
TIFF-None: 922478 bytes
TIFF-LZW:  19370 bytes
TIFF-WebP: 19370 bytes
[     SKIP ] TIFF-WebP appears to be unsupported (compressed size is identical to LZW).
[       OK ] Imgcodecs_Tiff.support_webp (17 ms)
[----------] 26 tests from Imgcodecs_Tiff (4536 ms total)

[----------] 1 test from Imgcodecs_Tiff_Modes
[ RUN      ] Imgcodecs_Tiff_Modes.write_multipage
[       OK ] Imgcodecs_Tiff_Modes.write_multipage (59 ms)
[----------] 1 test from Imgcodecs_Tiff_Modes (59 ms total)

[----------] 6 tests from Imgcodecs_SunRaster
[ RUN      ] Imgcodecs_SunRaster.invalid_maptype_returns_empty_29150
[       OK ] Imgcodecs_SunRaster.invalid_maptype_returns_empty_29150 (0 ms)
[ RUN      ] Imgcodecs_SunRaster.invalid_rastype_returns_empty
[       OK ] Imgcodecs_SunRaster.invalid_rastype_returns_empty (0 ms)
[ RUN      ] Imgcodecs_SunRaster.maptype_2_returns_empty
[       OK ] Imgcodecs_SunRaster.maptype_2_returns_empty (0 ms)
[ RUN      ] Imgcodecs_SunRaster.maptype_max_returns_empty
[       OK ] Imgcodecs_SunRaster.maptype_max_returns_empty (0 ms)
[ RUN      ] Imgcodecs_SunRaster.truncated_header_returns_empty
[       OK ] Imgcodecs_SunRaster.truncated_header_returns_empty (1 ms)
[ RUN      ] Imgcodecs_SunRaster.valid_8bpp_grayscale_decodes
[       OK ] Imgcodecs_SunRaster.valid_8bpp_grayscale_decodes (0 ms)
[----------] 6 tests from Imgcodecs_SunRaster (1 ms total)

[----------] 9 tests from Imgcodecs_Image
[ RUN      ] Imgcodecs_Image.read_write_bmp
[       OK ] Imgcodecs_Image.read_write_bmp (224 ms)
[ RUN      ] Imgcodecs_Image.regression_9376
[       OK ] Imgcodecs_Image.regression_9376 (0 ms)
[ RUN      ] Imgcodecs_Image.imread_overload
[       OK ] Imgcodecs_Image.imread_overload (2 ms)
[ RUN      ] Imgcodecs_Image.write_umat
[       OK ] Imgcodecs_Image.write_umat (4 ms)
[ RUN      ] Imgcodecs_Image.multipage_collection_size
[       OK ] Imgcodecs_Image.multipage_collection_size (0 ms)
[ RUN      ] Imgcodecs_Image.multipage_collection_read_pages_iterator
[       OK ] Imgcodecs_Image.multipage_collection_read_pages_iterator (160 ms)
[ RUN      ] Imgcodecs_Image.multipage_collection_two_iterator
[       OK ] Imgcodecs_Image.multipage_collection_two_iterator (171 ms)
[ RUN      ] Imgcodecs_Image.multipage_collection_operator_plusplus
[       OK ] Imgcodecs_Image.multipage_collection_operator_plusplus (44 ms)
[ RUN      ] Imgcodecs_Image.multipage_collection_backward_decoding
[       OK ] Imgcodecs_Image.multipage_collection_backward_decoding (194 ms)
[----------] 9 tests from Imgcodecs_Image (799 ms total)

[----------] 2 tests from ImgCodecs
[ RUN      ] ImgCodecs.multipage_collection_decoding_range_based_for_loop_test
[       OK ] ImgCodecs.multipage_collection_decoding_range_based_for_loop_test (214 ms)
[ RUN      ] ImgCodecs.multipage_collection_two_iterator_operatorpp
[       OK ] ImgCodecs.multipage_collection_two_iterator_operatorpp (232 ms)
[----------] 2 tests from ImgCodecs (446 ms total)

[----------] 7 tests from Imgcodecs
[ RUN      ] Imgcodecs.imencodemulti_regression_26207
[       OK ] Imgcodecs.imencodemulti_regression_26207 (1 ms)
[ RUN      ] Imgcodecs.imencode_regression_26207_extra
[ WARN:0@8.281] global loadsave.cpp:1674 imencodeWithMetadata Unsupported depth image for selected encoder is fallbacked to CV_8U.
[       OK ] Imgcodecs.imencode_regression_26207_extra (1 ms)
[ RUN      ] Imgcodecs.imwrite_regression_26207_extra
[ WARN:0@8.281] global loadsave.cpp:1108 imwrite_ Unsupported depth image for selected encoder is fallbacked to CV_8U.
[       OK ] Imgcodecs.imwrite_regression_26207_extra (0 ms)
[ RUN      ] Imgcodecs.decode_over2GB
[     SKIP ] Test with tag 'mem_6gb' is skipped ('mem_6gb' is in skip list)
[       OK ] Imgcodecs.decode_over2GB (0 ms)
[ RUN      ] Imgcodecs.non_regular_file
[       OK ] Imgcodecs.non_regular_file (0 ms)
[ RUN      ] Imgcodecs.write_parameter_type
[       OK ] Imgcodecs.write_parameter_type (18 ms)
[ RUN      ] Imgcodecs.imdecode_user_buffer
[       OK ] Imgcodecs.imdecode_user_buffer (0 ms)
[----------] 7 tests from Imgcodecs (20 ms total)

[----------] 2 tests from Imgcodecs_Params
[ RUN      ] Imgcodecs_Params.imwrite_regression_22752
[       OK ] Imgcodecs_Params.imwrite_regression_22752 (0 ms)
[ RUN      ] Imgcodecs_Params.imencode_regression_22752
[       OK ] Imgcodecs_Params.imencode_regression_22752 (0 ms)
[----------] 2 tests from Imgcodecs_Params (0 ms total)

[----------] 10 tests from Imgcodecs_Png
[ RUN      ] Imgcodecs_Png.write_big
[       OK ] Imgcodecs_Png.write_big (4154 ms)
[ RUN      ] Imgcodecs_Png.encode
[       OK ] Imgcodecs_Png.encode (15 ms)
[ RUN      ] Imgcodecs_Png.regression_ImreadVSCvtColor
[       OK ] Imgcodecs_Png.regression_ImreadVSCvtColor (18 ms)
[ RUN      ] Imgcodecs_Png.read_color_palette_with_alpha
[       OK ] Imgcodecs_Png.read_color_palette_with_alpha (0 ms)
[ RUN      ] Imgcodecs_Png.decode_regression27295
[ERROR:0@12.488] global grfmt_png.cpp:296 readHeader IHDR chunk shall be first. This data may be broken or malformed.
[ERROR:0@12.488] global grfmt_png.cpp:291 readHeader CgBI chunk (Apple private) found as the first chunk. IHDR is expected.
[       OK ] Imgcodecs_Png.decode_regression27295 (1 ms)
[ RUN      ] Imgcodecs_Png.decode_regression27744
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng warning: IDAT: IDAT: ADLER32 checksum mismatch
libpng error: bad adaptive filter value
[       OK ] Imgcodecs_Png.decode_regression27744 (6 ms)
[ RUN      ] Imgcodecs_Png.Read_Write_With_Exif
[       OK ] Imgcodecs_Png.Read_Write_With_Exif (6 ms)
[ RUN      ] Imgcodecs_Png.Read_Write_With_Exif_Xmp_Iccp_cICP
[       OK ] Imgcodecs_Png.Read_Write_With_Exif_Xmp_Iccp_cICP (6 ms)
[ RUN      ] Imgcodecs_Png.Read_Exif_From_Text
[       OK ] Imgcodecs_Png.Read_Exif_From_Text (2 ms)
[ RUN      ] Imgcodecs_Png.Read_Exif_From_Text_oversized_length_rejected
[ WARN:0@12.508] global exif.cpp:191 processRawProfile Malformed raw profile, declared length 999999999 is out of range (profile size 25)
[       OK ] Imgcodecs_Png.Read_Exif_From_Text_oversized_length_rejected (0 ms)
[----------] 10 tests from Imgcodecs_Png (4208 ms total)

[----------] 8 tests from Imgcodecs_Jpeg
[ RUN      ] Imgcodecs_Jpeg.encode_empty
[       OK ] Imgcodecs_Jpeg.encode_empty (0 ms)
[ RUN      ] Imgcodecs_Jpeg.encode_decode_progressive_jpeg
[       OK ] Imgcodecs_Jpeg.encode_decode_progressive_jpeg (46 ms)
[ RUN      ] Imgcodecs_Jpeg.encode_decode_optimize_jpeg
[       OK ] Imgcodecs_Jpeg.encode_decode_optimize_jpeg (30 ms)
[ RUN      ] Imgcodecs_Jpeg.encode_decode_rst_jpeg
[       OK ] Imgcodecs_Jpeg.encode_decode_rst_jpeg (27 ms)
[ RUN      ] Imgcodecs_Jpeg.encode_subsamplingfactor_default
[       OK ] Imgcodecs_Jpeg.encode_subsamplingfactor_default (0 ms)
[ RUN      ] Imgcodecs_Jpeg.encode_subsamplingfactor_usersetting_valid
[       OK ] Imgcodecs_Jpeg.encode_subsamplingfactor_usersetting_valid (1 ms)
[ RUN      ] Imgcodecs_Jpeg.encode_subsamplingfactor_usersetting_invalid
[ WARN:0@12.611] global grfmt_jpeg.cpp:809 write The value(1118482) for IMWRITE_JPEG_SAMPLING_FACTOR must be one of ImwriteJPEGSamplingFactorParams. It is fallbacked to IMWRITE_JPEG_SAMPLING_FACTOR_420.
[ WARN:0@12.611] global grfmt_jpeg.cpp:809 write The value(0) for IMWRITE_JPEG_SAMPLING_FACTOR must be one of ImwriteJPEGSamplingFactorParams. It is fallbacked to IMWRITE_JPEG_SAMPLING_FACTOR_420.
[ WARN:0@12.611] global grfmt_jpeg.cpp:809 write The value(4369) for IMWRITE_JPEG_SAMPLING_FACTOR must be one of ImwriteJPEGSamplingFactorParams. It is fallbacked to IMWRITE_JPEG_SAMPLING_FACTOR_420.
[ WARN:0@12.612] global grfmt_jpeg.cpp:809 write The value(16716049) for IMWRITE_JPEG_SAMPLING_FACTOR must be one of ImwriteJPEGSamplingFactorParams. It is fallbacked to IMWRITE_JPEG_SAMPLING_FACTOR_420.
[ WARN:0@12.612] global grfmt_jpeg.cpp:809 write The value(1315089) for IMWRITE_JPEG_SAMPLING_FACTOR must be one of ImwriteJPEGSamplingFactorParams. It is fallbacked to IMWRITE_JPEG_SAMPLING_FACTOR_420.
[ WARN:0@12.612] global grfmt_jpeg.cpp:809 write The value(2363665) for IMWRITE_JPEG_SAMPLING_FACTOR must be one of ImwriteJPEGSamplingFactorParams. It is fallbacked to IMWRITE_JPEG_SAMPLING_FACTOR_420.
[ WARN:0@12.612] global grfmt_jpeg.cpp:809 write The value(4329745) for IMWRITE_JPEG_SAMPLING_FACTOR must be one of ImwriteJPEGSamplingFactorParams. It is fallbacked to IMWRITE_JPEG_SAMPLING_FACTOR_420.
[ WARN:0@12.612] global grfmt_jpeg.cpp:809 write The value(4460817) for IMWRITE_JPEG_SAMPLING_FACTOR must be one of ImwriteJPEGSamplingFactorParams. It is fallbacked to IMWRITE_JPEG_SAMPLING_FACTOR_420.
[       OK ] Imgcodecs_Jpeg.encode_subsamplingfactor_usersetting_invalid (0 ms)
[ RUN      ] Imgcodecs_Jpeg.Read_Write_With_Exif
[       OK ] Imgcodecs_Jpeg.Read_Write_With_Exif (49 ms)
[----------] 8 tests from Imgcodecs_Jpeg (153 ms total)

[----------] 5 tests from Imgcodecs_Bmp
[ RUN      ] Imgcodecs_Bmp.read_rle8
[       OK ] Imgcodecs_Bmp.read_rle8 (3 ms)
[ RUN      ] Imgcodecs_Bmp.read_32bit_rgb
[       OK ] Imgcodecs_Bmp.read_32bit_rgb (0 ms)
[ RUN      ] Imgcodecs_Bmp.rgba_bit_mask
[       OK ] Imgcodecs_Bmp.rgba_bit_mask (0 ms)
[ RUN      ] Imgcodecs_Bmp.read_32bit_xrgb
[       OK ] Imgcodecs_Bmp.read_32bit_xrgb (0 ms)
[ RUN      ] Imgcodecs_Bmp.rgba_scale
[       OK ] Imgcodecs_Bmp.rgba_scale (0 ms)
[----------] 5 tests from Imgcodecs_Bmp (3 ms total)

[----------] 2 tests from Imgcodecs_Hdr
[ RUN      ] Imgcodecs_Hdr.regression
[       OK ] Imgcodecs_Hdr.regression (164 ms)
[ RUN      ] Imgcodecs_Hdr.regression_imencode
[       OK ] Imgcodecs_Hdr.regression_imencode (139 ms)
[----------] 2 tests from Imgcodecs_Hdr (303 ms total)

[----------] 2 tests from Imgcodecs_Pam
[ RUN      ] Imgcodecs_Pam.read_write
[       OK ] Imgcodecs_Pam.read_write (10 ms)
[ RUN      ] Imgcodecs_Pam.decode_graya_as_gray
[       OK ] Imgcodecs_Pam.decode_graya_as_gray (0 ms)
[----------] 2 tests from Imgcodecs_Pam (10 ms total)

[----------] 1 test from Imgcodecs_Pfm
[ RUN      ] Imgcodecs_Pfm.read_write
[       OK ] Imgcodecs_Pfm.read_write (38 ms)
[----------] 1 test from Imgcodecs_Pfm (38 ms total)

[----------] 10 tests from Imgcodecs_Gif
[ RUN      ] Imgcodecs_Gif.read_gif_multi
[       OK ] Imgcodecs_Gif.read_gif_multi (5 ms)
[ RUN      ] Imgcodecs_Gif.read_gif_big
[       OK ] Imgcodecs_Gif.read_gif_big (66 ms)
[ RUN      ] Imgcodecs_Gif.read_gif_multi_bgra
[       OK ] Imgcodecs_Gif.read_gif_multi_bgra (11 ms)
[ RUN      ] Imgcodecs_Gif.read_gif_special
[       OK ] Imgcodecs_Gif.read_gif_special (1 ms)
[ RUN      ] Imgcodecs_Gif.write_gif_flags
[       OK ] Imgcodecs_Gif.write_gif_flags (145 ms)
[ RUN      ] Imgcodecs_Gif.write_gif_big
[       OK ] Imgcodecs_Gif.write_gif_big (285 ms)
[ RUN      ] Imgcodecs_Gif.write_gif_multi
[       OK ] Imgcodecs_Gif.write_gif_multi (26 ms)
[ RUN      ] Imgcodecs_Gif.encode_IMREAD_GRAYSCALE
[       OK ] Imgcodecs_Gif.encode_IMREAD_GRAYSCALE (9 ms)
[ RUN      ] Imgcodecs_Gif.decode_disposal_method
[       OK ] Imgcodecs_Gif.decode_disposal_method (0 ms)
[ RUN      ] Imgcodecs_Gif.imwriteanimation_rgba
[       OK ] Imgcodecs_Gif.imwriteanimation_rgba (12 ms)
[----------] 10 tests from Imgcodecs_Gif (560 ms total)

[----------] 17 tests from Imgcodecs_EXR
[ RUN      ] Imgcodecs_EXR.readWrite_32FC1
[       OK ] Imgcodecs_EXR.readWrite_32FC1 (1 ms)
[ RUN      ] Imgcodecs_EXR.readWrite_32FC3
[       OK ] Imgcodecs_EXR.readWrite_32FC3 (1 ms)
[ RUN      ] Imgcodecs_EXR.readWrite_32FC7
[ERROR:0@13.578] global loadsave.cpp:621 imread_ imread_('/tmp/opencv-fixtures/opencv-extra/testdata/highgui/readwrite/test32FC7.exr'): can't read data: OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/src/grfmt_exr.cpp:236: error: (-2:Unspecified error) in function 'virtual bool cv::ExrDecoder::readData(cv::Mat&)'
> OpenCV EXR decoder needs more number of channels for multispectral images. Use cv::IMREAD_UNCHANGED mode for imread. (expected: 'img.channels() == CV_MAT_CN(type())'), where
>     'img.channels()' is 1
> must be equal to
>     'CV_MAT_CN(type())' is 7

[ERROR:0@13.578] global loadsave.cpp:621 imread_ imread_('/tmp/opencv-fixtures/opencv-extra/testdata/highgui/readwrite/test32FC7.exr'): can't read data: OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/src/grfmt_exr.cpp:236: error: (-2:Unspecified error) in function 'virtual bool cv::ExrDecoder::readData(cv::Mat&)'
> OpenCV EXR decoder needs more number of channels for multispectral images. Use cv::IMREAD_UNCHANGED mode for imread. (expected: 'img.channels() == CV_MAT_CN(type())'), where
>     'img.channels()' is 3
> must be equal to
>     'CV_MAT_CN(type())' is 7

[       OK ] Imgcodecs_EXR.readWrite_32FC7 (1 ms)
[ RUN      ] Imgcodecs_EXR.readWrite_32FC1_half
[       OK ] Imgcodecs_EXR.readWrite_32FC1_half (1 ms)
[ RUN      ] Imgcodecs_EXR.readWrite_32FC3_half
[       OK ] Imgcodecs_EXR.readWrite_32FC3_half (1 ms)
[ RUN      ] Imgcodecs_EXR.readWrite_32FC1_PIZ
[       OK ] Imgcodecs_EXR.readWrite_32FC1_PIZ (3 ms)
[ RUN      ] Imgcodecs_EXR.read_YA_ignore_alpha
[       OK ] Imgcodecs_EXR.read_YA_ignore_alpha (11 ms)
[ RUN      ] Imgcodecs_EXR.read_YA_unchanged
[       OK ] Imgcodecs_EXR.read_YA_unchanged (11 ms)
[ RUN      ] Imgcodecs_EXR.read_YC_changeDepth
[       OK ] Imgcodecs_EXR.read_YC_changeDepth (31 ms)
[ RUN      ] Imgcodecs_EXR.readwrite_YCA_ignore_alpha
[       OK ] Imgcodecs_EXR.readwrite_YCA_ignore_alpha (69 ms)
[ RUN      ] Imgcodecs_EXR.read_YC_unchanged
[       OK ] Imgcodecs_EXR.read_YC_unchanged (13 ms)
[ RUN      ] Imgcodecs_EXR.readwrite_YCA_unchanged
[       OK ] Imgcodecs_EXR.readwrite_YCA_unchanged (81 ms)
[ RUN      ] Imgcodecs_EXR.readwrite_RGBA_togreyscale
[       OK ] Imgcodecs_EXR.readwrite_RGBA_togreyscale (2 ms)
[ RUN      ] Imgcodecs_EXR.read_RGBA_ignore_alpha
[       OK ] Imgcodecs_EXR.read_RGBA_ignore_alpha (0 ms)
[ RUN      ] Imgcodecs_EXR.read_RGBA_unchanged
[       OK ] Imgcodecs_EXR.read_RGBA_unchanged (1 ms)
[ RUN      ] Imgcodecs_EXR.imencode_regression_26207_extra
[       OK ] Imgcodecs_EXR.imencode_regression_26207_extra (0 ms)
[ RUN      ] Imgcodecs_EXR.imwrite_regression_26207_extra
[       OK ] Imgcodecs_EXR.imwrite_regression_26207_extra (1 ms)
[----------] 17 tests from Imgcodecs_EXR (228 ms total)

[----------] 1 test from Imgcodecs_Bool
[ RUN      ] Imgcodecs_Bool.imwrite_true_maps_to_255
[       OK ] Imgcodecs_Bool.imwrite_true_maps_to_255 (0 ms)
[----------] 1 test from Imgcodecs_Bool (0 ms total)

[----------] 2 tests from Imgcodecs_BMP
[ RUN      ] Imgcodecs_BMP.encode_decode_over1GB_regression27789
[       OK ] Imgcodecs_BMP.encode_decode_over1GB_regression27789 (3099 ms)
[ RUN      ] Imgcodecs_BMP.write_read_over1GB_regression27789
[     SKIP ] Test with tag 'verylong' is skipped ('verylong' is in skip list)
[       OK ] Imgcodecs_BMP.write_read_over1GB_regression27789 (0 ms)
[----------] 2 tests from Imgcodecs_BMP (3100 ms total)

[----------] 14 tests from Imgcodecs_APNG
[ RUN      ] Imgcodecs_APNG.imwriteanimation_rgba
[       OK ] Imgcodecs_APNG.imwriteanimation_rgba (39 ms)
[ RUN      ] Imgcodecs_APNG.imwriteanimation_rgba16u
[       OK ] Imgcodecs_APNG.imwriteanimation_rgba16u (20 ms)
[ RUN      ] Imgcodecs_APNG.imwriteanimation_rgb
[       OK ] Imgcodecs_APNG.imwriteanimation_rgb (7 ms)
[ RUN      ] Imgcodecs_APNG.imwriteanimation_gray
[       OK ] Imgcodecs_APNG.imwriteanimation_gray (5 ms)
[ RUN      ] Imgcodecs_APNG.imwritemulti_rgba
[       OK ] Imgcodecs_APNG.imwritemulti_rgba (10 ms)
[ RUN      ] Imgcodecs_APNG.imwritemulti_rgb
[       OK ] Imgcodecs_APNG.imwritemulti_rgb (7 ms)
[ RUN      ] Imgcodecs_APNG.imwritemulti_gray
[       OK ] Imgcodecs_APNG.imwritemulti_gray (6 ms)
[ RUN      ] Imgcodecs_APNG.imwriteanimation_bgcolor
[       OK ] Imgcodecs_APNG.imwriteanimation_bgcolor (5 ms)
[ RUN      ] Imgcodecs_APNG.imencode_rgba
[       OK ] Imgcodecs_APNG.imencode_rgba (2 ms)
[ RUN      ] Imgcodecs_APNG.imdecode_animation
[       OK ] Imgcodecs_APNG.imdecode_animation (1 ms)
[ RUN      ] Imgcodecs_APNG.imencode_animation
[       OK ] Imgcodecs_APNG.imencode_animation (0 ms)
[ RUN      ] Imgcodecs_APNG.animation_has_hidden_frame
[       OK ] Imgcodecs_APNG.animation_has_hidden_frame (9 ms)
[ RUN      ] Imgcodecs_APNG.animation_imread_preview
[       OK ] Imgcodecs_APNG.animation_imread_preview (1 ms)
[ RUN      ] Imgcodecs_APNG.imread_animation_16u
[       OK ] Imgcodecs_APNG.imread_animation_16u (1 ms)
[----------] 14 tests from Imgcodecs_APNG (113 ms total)

[----------] 12 tests from Imgcodecs/Imgcodecs_WebP_Mode_Priority
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_qomit_LOSSLESS, where GetParam() = (-1, -1, 1)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_qomit_LOSSLESS (1 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_q80_LOSSY, where GetParam() = (-1, 80, 0)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_q80_LOSSY (6 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_q101_LOSSLESS, where GetParam() = (-1, 101, 1)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_q101_LOSSLESS (0 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_qomit_LOSSLESS, where GetParam() = (0, -1, 1)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_qomit_LOSSLESS (1 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_q80_LOSSY, where GetParam() = (0, 80, 0)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_q80_LOSSY (5 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_q101_LOSSLESS, where GetParam() = (0, 101, 1)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_q101_LOSSLESS (1 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_qomit_LOSSLESS, where GetParam() = (1, -1, 1)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_qomit_LOSSLESS (0 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_q80_LOSSLESS, where GetParam() = (1, 80, 1)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_q80_LOSSLESS (1 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_q101_LOSSLESS, where GetParam() = (1, 101, 1)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_q101_LOSSLESS (0 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_qomit_EXACT, where GetParam() = (2, -1, 2)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_qomit_EXACT (1 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_q80_EXACT, where GetParam() = (2, 80, 2)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_q80_EXACT (0 ms)
[ RUN      ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_q101_EXACT, where GetParam() = (2, 101, 2)
[       OK ] Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_q101_EXACT (1 ms)
[----------] 12 tests from Imgcodecs/Imgcodecs_WebP_Mode_Priority (17 ms total)

[----------] 2 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge.regression/0, where GetParam() = (1073479680, 8UC1, IMREAD_COLOR)
[     SKIP ] Test with tag 'mem_6gb' is skipped ('mem_6gb' is in skip list)
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge.regression/0 (0 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge.regression/1, where GetParam() = (2147483648, 16UC4, IMREAD_COLOR)
[     SKIP ] Test with tag 'mem_6gb' is skipped ('mem_6gb' is in skip list)
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge.regression/1 (0 ms)
[----------] 2 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge (0 ms total)

[----------] 30 tests from AllTypes/Imgcodecs_Tiff_Types
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/0, where GetParam() = (8UC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/0 (1 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/1, where GetParam() = (8UC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/1 (3 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/2, where GetParam() = (8UC4, true)
[ WARN:0@17.038] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.039] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/2 (3 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/3, where GetParam() = (8SC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/3 (1 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/4, where GetParam() = (8SC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/4 (4 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/5, where GetParam() = (8SC4, true)
[ WARN:0@17.046] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.047] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/5 (3 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/6, where GetParam() = (16UC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/6 (1 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/7, where GetParam() = (16UC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/7 (2 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/8, where GetParam() = (16UC4, true)
[ WARN:0@17.054] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.055] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/8 (4 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/9, where GetParam() = (16SC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/9 (1 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/10, where GetParam() = (16SC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/10 (4 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/11, where GetParam() = (16SC4, true)
[ WARN:0@17.062] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.064] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/11 (4 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/12, where GetParam() = (32UC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/12 (1 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/13, where GetParam() = (32UC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/13 (5 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/14, where GetParam() = (32UC4, true)
[ WARN:0@17.073] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.075] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/14 (6 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/15, where GetParam() = (32SC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/15 (1 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/16, where GetParam() = (32SC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/16 (5 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/17, where GetParam() = (32SC4, true)
[ WARN:0@17.085] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.087] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/17 (5 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/18, where GetParam() = (64UC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/18 (3 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/19, where GetParam() = (64UC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/19 (6 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/20, where GetParam() = (64UC4, true)
[ WARN:0@17.101] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.104] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/20 (9 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/21, where GetParam() = (64SC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/21 (2 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/22, where GetParam() = (64SC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/22 (6 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/23, where GetParam() = (64SC4, true)
[ WARN:0@17.118] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.121] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/23 (9 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/24, where GetParam() = (32FC1, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/24 (2 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/25, where GetParam() = (32FC3, true)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/25 (6 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/26, where GetParam() = (32FC4, true)
[ WARN:0@17.135] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.138] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/26 (8 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/27, where GetParam() = (64FC1, false)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/27 (0 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/28, where GetParam() = (64FC3, false)
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/28 (4 ms)
[ RUN      ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/29, where GetParam() = (64FC4, false)
[ WARN:0@17.144] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[ WARN:0@17.146] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/29 (4 ms)
[----------] 30 tests from AllTypes/Imgcodecs_Tiff_Types (114 ms total)

[----------] 18 tests from AllModes/Imgcodecs_Tiff_Modes
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/0, where GetParam() = -1
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/0 (163 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/1, where GetParam() = 0
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/1 (153 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/2, where GetParam() = 1
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/2 (164 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/3, where GetParam() = 256
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/3 (162 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/4, where GetParam() = 2
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/4 (153 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/5, where GetParam() = 4
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage/5 (162 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/0, where GetParam() = -1
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/0 (163 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/1, where GetParam() = 0
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/1 (153 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/2, where GetParam() = 1
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/2 (164 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/3, where GetParam() = 256
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/3 (162 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/4, where GetParam() = 2
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/4 (154 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/5, where GetParam() = 4
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/5 (162 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/0, where GetParam() = -1
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/0 (99 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/1, where GetParam() = 0
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/1 (92 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/2, where GetParam() = 1
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/2 (99 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/3, where GetParam() = 256
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/3 (98 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/4, where GetParam() = 2
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/4 (93 ms)
[ RUN      ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/5, where GetParam() = 4
[       OK ] AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/5 (99 ms)
[----------] 18 tests from AllModes/Imgcodecs_Tiff_Modes (2497 ms total)

[----------] 4 tests from compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F
[ RUN      ] compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/0, where GetParam() = -1
[       OK ] compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/0 (0 ms)
[ RUN      ] compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/1, where GetParam() = 1
[       OK ] compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/1 (0 ms)
[ RUN      ] compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/2, where GetParam() = 5
[       OK ] compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/2 (1 ms)
[ RUN      ] compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/3, where GetParam() = 8
[       OK ] compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/3 (1 ms)
[----------] 4 tests from compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F (2 ms total)

[----------] 10 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/UNKNOWN_0, where GetParam() = UNKNOWN_0
[ WARN:0@19.646] global grfmt_tiff.cpp:1372 writeLibTiff The value(0) for IMWRITE_TIFF_COMPRESSION must be one of ImwriteTiffCompressionFlags. It is fallbacked to IMWRITE_TIFF_COMPRESSION_LZW
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/UNKNOWN_0 (3 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/NONE, where GetParam() = NONE
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/NONE (0 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/LZW, where GetParam() = LZW
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/LZW (2 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/DEFLATE, where GetParam() = DEFLATE
[ WARN:0@19.653] global grfmt_tiff.cpp:123 TIFF_Warning TIFFWriteDirectorySec: Creating TIFF with legacy Deflate codec identifier, COMPRESSION_ADOBE_DEFLATE is more widely supported
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/DEFLATE (2 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/ADOBE_DEFLATE, where GetParam() = ADOBE_DEFLATE
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/ADOBE_DEFLATE (2 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/LZMA, where GetParam() = LZMA
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/LZMA (42 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/ZSTD, where GetParam() = ZSTD
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/ZSTD (4 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/WEBP, where GetParam() = WEBP
[ WARN:0@19.701] global grfmt_tiff.cpp:1383 writeLibTiff The value(50001) for IMWRITE_TIFF_COMPRESSION is not available, It is fallbacked to IMWRITE_TIFF_COMPRESSION_LZW
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/WEBP (2 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/JXL, where GetParam() = JXL
[ WARN:0@19.703] global grfmt_tiff.cpp:1383 writeLibTiff The value(50002) for IMWRITE_TIFF_COMPRESSION is not available, It is fallbacked to IMWRITE_TIFF_COMPRESSION_LZW
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/JXL (2 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/PIXARFILM, where GetParam() = PIXARFILM
[ WARN:0@19.705] global grfmt_tiff.cpp:1383 writeLibTiff The value(32908) for IMWRITE_TIFF_COMPRESSION is not available, It is fallbacked to IMWRITE_TIFF_COMPRESSION_LZW
[       OK ] Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/PIXARFILM (2 ms)
[----------] 10 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema (61 ms total)

[----------] 2 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9)
[ WARN:0@19.716] global grfmt_tiff.cpp:123 TIFF_Warning TIFFWriteDirectorySec: Creating TIFF with legacy Deflate codec identifier, COMPRESSION_ADOBE_DEFLATE is more widely supported
[ WARN:0@19.720] global grfmt_tiff.cpp:123 TIFF_Warning TIFFWriteDirectorySec: Creating TIFF with legacy Deflate codec identifier, COMPRESSION_ADOBE_DEFLATE is more widely supported
[ WARN:0@19.741] global grfmt_tiff.cpp:123 TIFF_Warning TIFFWriteDirectorySec: Creating TIFF with legacy Deflate codec identifier, COMPRESSION_ADOBE_DEFLATE is more widely supported
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_tiff.cpp:1502: Failure
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9) (34 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_tiff.cpp:1502: Failure
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9) (34 ms)
[----------] 2 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level (68 ms total)

[----------] 42 tests from Imgcodecs_Resize
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/0, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_UNCHANGED, 1))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/0 (3 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/1, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/1 (2 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/2, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/2 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/3, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/3 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/4, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/4 (2 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/5, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/5 (2 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/6, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/6 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/7, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_UNCHANGED, 1))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/7 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/8, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/8 (2 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/9, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/9 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/10, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/10 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/11, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/11 (2 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/12, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/12 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/13, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/13 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/14, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_UNCHANGED, 1))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/14 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/15, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/15 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/16, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/16 (0 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/17, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/17 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/18, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/18 (0 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/19, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/19 (1 ms)
[ RUN      ] Imgcodecs_Resize.imread_reduce_flags/20, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imread_reduce_flags/20 (0 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/0, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_UNCHANGED, 1))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/0 (3 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/1, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/1 (2 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/2, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/2 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/3, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/3 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/4, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/4 (2 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/5, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/5 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/6, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/6 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/7, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_UNCHANGED, 1))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/7 (2 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/8, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/8 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/9, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/9 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/10, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/10 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/11, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/11 (2 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/12, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/12 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/13, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/13 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/14, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_UNCHANGED, 1))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/14 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/15, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/15 (0 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/16, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/16 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/17, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/17 (0 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/18, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR | REDUCED_2, 2))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/18 (1 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/19, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR | REDUCED_4, 4))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/19 (0 ms)
[ RUN      ] Imgcodecs_Resize.imdecode_reduce_flags/20, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR | REDUCED_8, 8))
[       OK ] Imgcodecs_Resize.imdecode_reduce_flags/20 (0 ms)
[----------] 42 tests from Imgcodecs_Resize (48 ms total)

[----------] 14 tests from imgcodecs/Imgcodecs_Image
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_BGR/0, where GetParam() = "png"
File size: 601470 bytes
File size: 601470 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_BGR/0 (101 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_BGR/1, where GetParam() = "tiff"
File size: 762014 bytes
File size: 762014 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_BGR/1 (127 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_BGR/2, where GetParam() = "jpg"
File size: 180453 bytes
File size: 180453 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_BGR/2 (47 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_BGR/3, where GetParam() = "jp2"
File size: 230288 bytes
File size: 230288 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_BGR/3 (985 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_BGR/4, where GetParam() = "bmp"
File size: 921654 bytes
File size: 921654 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_BGR/4 (12 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_BGR/5, where GetParam() = "ppm"
File size: 921615 bytes
File size: 921615 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_BGR/5 (15 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_BGR/6, where GetParam() = "ras"
File size: 921632 bytes
File size: 921632 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_BGR/6 (14 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/0, where GetParam() = "png"
File size: 201110 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/0 (18 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/1, where GetParam() = "tiff"
File size: 272320 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/1 (21 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/2, where GetParam() = "jpg"
File size: 150148 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/2 (15 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/3, where GetParam() = "jp2"
File size: 76696 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/3 (164 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/4, where GetParam() = "bmp"
File size: 308278 bytes
[       OK ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/4 (3 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/5, where GetParam() = "ppm"
[     SKIP ] GRAYSCALE mode is not supported
[       OK ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/5 (0 ms)
[ RUN      ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/6, where GetParam() = "ras"
[     SKIP ] GRAYSCALE mode is not supported
[       OK ] imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/6 (0 ms)
[----------] 14 tests from imgcodecs/Imgcodecs_Image (1523 ms total)

[----------] 18 tests from Imgcodecs_Png_ReadIDAT
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/0, where GetParam() = (0, 0)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/0 (3 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/1, where GetParam() = (0, 1)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/1 (3 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/2, where GetParam() = (0, 2)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/2 (3 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/3, where GetParam() = (64, 0)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/3 (8 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/4, where GetParam() = (64, 1)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/4 (9 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/5, where GetParam() = (64, 2)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/5 (9 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/6, where GetParam() = (2, 0)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/6 (5 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/7, where GetParam() = (2, 1)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/7 (5 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.decode/8, where GetParam() = (2, 2)
[       OK ] Imgcodecs_Png_ReadIDAT.decode/8 (6 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/0, where GetParam() = (0, 0)
[ WARN:0@21.400] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.400] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/0 (4 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/1, where GetParam() = (0, 1)
[ WARN:0@21.404] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.404] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/1 (4 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/2, where GetParam() = (0, 2)
[ WARN:0@21.408] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.408] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/2 (4 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/3, where GetParam() = (64, 0)
[ WARN:0@21.412] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.412] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/3 (5 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/4, where GetParam() = (64, 1)
[ WARN:0@21.417] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.417] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/4 (4 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/5, where GetParam() = (64, 2)
[ WARN:0@21.421] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.421] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/5 (4 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/6, where GetParam() = (2, 0)
[ WARN:0@21.425] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.425] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/6 (4 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/7, where GetParam() = (2, 1)
[ WARN:0@21.429] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.429] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/7 (4 ms)
[ RUN      ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/8, where GetParam() = (2, 2)
[ WARN:0@21.434] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
[ WARN:0@21.434] global grfmt_png.cpp:792 readFromStreamOrBuffer PNG input buffer is incomplete
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/8 (5 ms)
[----------] 18 tests from Imgcodecs_Png_ReadIDAT (89 ms total)

[----------] 151 tests from Imgcodecs_Png_PngSuite
[ RUN      ] Imgcodecs_Png_PngSuite.decode/0, where GetParam() = "basi0g01"
[       OK ] Imgcodecs_Png_PngSuite.decode/0 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/1, where GetParam() = "basi0g02"
[       OK ] Imgcodecs_Png_PngSuite.decode/1 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/2, where GetParam() = "basi0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/2 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/3, where GetParam() = "basi0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/3 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/4, where GetParam() = "basi0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/4 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/5, where GetParam() = "basi2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/5 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/6, where GetParam() = "basi2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/6 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/7, where GetParam() = "basi3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/7 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/8, where GetParam() = "basi3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/8 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/9, where GetParam() = "basi3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/9 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/10, where GetParam() = "basi3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/10 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/11, where GetParam() = "basi4a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/11 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/12, where GetParam() = "basi4a16"
[       OK ] Imgcodecs_Png_PngSuite.decode/12 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/13, where GetParam() = "basi6a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/13 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/14, where GetParam() = "basi6a16"
[       OK ] Imgcodecs_Png_PngSuite.decode/14 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/15, where GetParam() = "basn0g01"
[       OK ] Imgcodecs_Png_PngSuite.decode/15 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/16, where GetParam() = "basn0g02"
[       OK ] Imgcodecs_Png_PngSuite.decode/16 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/17, where GetParam() = "basn0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/17 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/18, where GetParam() = "basn0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/18 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/19, where GetParam() = "basn0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/19 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/20, where GetParam() = "basn2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/20 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/21, where GetParam() = "basn2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/21 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/22, where GetParam() = "basn3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/22 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/23, where GetParam() = "basn3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/23 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/24, where GetParam() = "basn3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/24 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/25, where GetParam() = "basn3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/25 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/26, where GetParam() = "basn4a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/26 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/27, where GetParam() = "basn4a16"
[       OK ] Imgcodecs_Png_PngSuite.decode/27 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/28, where GetParam() = "basn6a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/28 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/29, where GetParam() = "basn6a16"
[       OK ] Imgcodecs_Png_PngSuite.decode/29 (6 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/30, where GetParam() = "bgai4a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/30 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/31, where GetParam() = "bgai4a16"
[       OK ] Imgcodecs_Png_PngSuite.decode/31 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/32, where GetParam() = "bgan6a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/32 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/33, where GetParam() = "bgan6a16"
[       OK ] Imgcodecs_Png_PngSuite.decode/33 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/34, where GetParam() = "bgbn4a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/34 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/35, where GetParam() = "bggn4a16"
[       OK ] Imgcodecs_Png_PngSuite.decode/35 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/36, where GetParam() = "bgwn6a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/36 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/37, where GetParam() = "bgyn6a16"
[       OK ] Imgcodecs_Png_PngSuite.decode/37 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/38, where GetParam() = "ccwn2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/38 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/39, where GetParam() = "ccwn3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/39 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/40, where GetParam() = "cdfn2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/40 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/41, where GetParam() = "cdhn2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/41 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/42, where GetParam() = "cdsn2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/42 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/43, where GetParam() = "cdun2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/43 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/44, where GetParam() = "ch1n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/44 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/45, where GetParam() = "ch2n3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/45 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/46, where GetParam() = "cm0n0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/46 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/47, where GetParam() = "cm7n0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/47 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/48, where GetParam() = "cm9n0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/48 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/49, where GetParam() = "cs3n2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/49 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/50, where GetParam() = "cs3n3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/50 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/51, where GetParam() = "cs5n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/51 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/52, where GetParam() = "cs5n3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/52 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/53, where GetParam() = "cs8n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/53 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/54, where GetParam() = "cs8n3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/54 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/55, where GetParam() = "ct0n0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/55 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/56, where GetParam() = "ct1n0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/56 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/57, where GetParam() = "cten0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/57 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/58, where GetParam() = "ctfn0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/58 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/59, where GetParam() = "ctgn0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/59 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/60, where GetParam() = "cthn0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/60 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/61, where GetParam() = "ctjn0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/61 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/62, where GetParam() = "ctzn0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/62 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/63, where GetParam() = "exif2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/63 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/64, where GetParam() = "f00n0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/64 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/65, where GetParam() = "f00n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/65 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/66, where GetParam() = "f01n0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/66 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/67, where GetParam() = "f01n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/67 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/68, where GetParam() = "f02n0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/68 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/69, where GetParam() = "f02n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/69 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/70, where GetParam() = "f03n0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/70 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/71, where GetParam() = "f03n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/71 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/72, where GetParam() = "f04n0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/72 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/73, where GetParam() = "f04n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/73 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/74, where GetParam() = "f99n0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/74 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/75, where GetParam() = "g03n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/75 (18 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/76, where GetParam() = "g04n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/76 (19 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/77, where GetParam() = "g05n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/77 (18 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/78, where GetParam() = "g07n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/78 (18 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/79, where GetParam() = "g10n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/79 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/80, where GetParam() = "g10n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/80 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/81, where GetParam() = "g10n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/81 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/82, where GetParam() = "g25n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/82 (18 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/83, where GetParam() = "oi1n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/83 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/84, where GetParam() = "oi1n2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/84 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/85, where GetParam() = "oi2n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/85 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/86, where GetParam() = "oi2n2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/86 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/87, where GetParam() = "oi4n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/87 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/88, where GetParam() = "oi4n2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/88 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/89, where GetParam() = "oi9n0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/89 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/90, where GetParam() = "oi9n2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/90 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/91, where GetParam() = "pp0n2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/91 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/92, where GetParam() = "pp0n6a08"
[       OK ] Imgcodecs_Png_PngSuite.decode/92 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/93, where GetParam() = "ps1n0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/93 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/94, where GetParam() = "ps1n2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/94 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/95, where GetParam() = "ps2n0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/95 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/96, where GetParam() = "ps2n2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/96 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/97, where GetParam() = "s01i3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/97 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/98, where GetParam() = "s01n3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/98 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/99, where GetParam() = "s02i3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/99 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/100, where GetParam() = "s02n3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/100 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/101, where GetParam() = "s03i3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/101 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/102, where GetParam() = "s03n3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/102 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/103, where GetParam() = "s04i3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/103 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/104, where GetParam() = "s04n3p01"
[       OK ] Imgcodecs_Png_PngSuite.decode/104 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/105, where GetParam() = "s05i3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/105 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/106, where GetParam() = "s05n3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/106 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/107, where GetParam() = "s06i3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/107 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/108, where GetParam() = "s06n3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/108 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/109, where GetParam() = "s07i3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/109 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/110, where GetParam() = "s07n3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/110 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/111, where GetParam() = "s08i3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/111 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/112, where GetParam() = "s08n3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/112 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/113, where GetParam() = "s09i3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/113 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/114, where GetParam() = "s09n3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/114 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/115, where GetParam() = "s32i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/115 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/116, where GetParam() = "s32n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/116 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/117, where GetParam() = "s33i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/117 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/118, where GetParam() = "s33n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/118 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/119, where GetParam() = "s34i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/119 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/120, where GetParam() = "s34n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/120 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/121, where GetParam() = "s35i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/121 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/122, where GetParam() = "s35n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/122 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/123, where GetParam() = "s36i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/123 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/124, where GetParam() = "s36n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/124 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/125, where GetParam() = "s37i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/125 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/126, where GetParam() = "s37n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/126 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/127, where GetParam() = "s38i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/127 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/128, where GetParam() = "s38n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/128 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/129, where GetParam() = "s39i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/129 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/130, where GetParam() = "s39n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/130 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/131, where GetParam() = "s40i3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/131 (6 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/132, where GetParam() = "s40n3p04"
[       OK ] Imgcodecs_Png_PngSuite.decode/132 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/133, where GetParam() = "tbbn0g04"
[       OK ] Imgcodecs_Png_PngSuite.decode/133 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/134, where GetParam() = "tbbn2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/134 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/135, where GetParam() = "tbbn3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/135 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/136, where GetParam() = "tbgn2c16"
[       OK ] Imgcodecs_Png_PngSuite.decode/136 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/137, where GetParam() = "tbgn3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/137 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/138, where GetParam() = "tbrn2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/138 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/139, where GetParam() = "tbwn0g16"
[       OK ] Imgcodecs_Png_PngSuite.decode/139 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/140, where GetParam() = "tbwn3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/140 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/141, where GetParam() = "tbyn3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/141 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/142, where GetParam() = "tm3n3p02"
[       OK ] Imgcodecs_Png_PngSuite.decode/142 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/143, where GetParam() = "tp0n0g08"
[       OK ] Imgcodecs_Png_PngSuite.decode/143 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/144, where GetParam() = "tp0n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/144 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/145, where GetParam() = "tp0n3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/145 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/146, where GetParam() = "tp1n3p08"
[       OK ] Imgcodecs_Png_PngSuite.decode/146 (5 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/147, where GetParam() = "z00n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/147 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/148, where GetParam() = "z03n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/148 (4 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/149, where GetParam() = "z06n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/149 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite.decode/150, where GetParam() = "z09n2c08"
[       OK ] Imgcodecs_Png_PngSuite.decode/150 (4 ms)
[----------] 151 tests from Imgcodecs_Png_PngSuite (532 ms total)

[----------] 10 tests from Imgcodecs_Png_PngSuite_Gamma
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/0, where GetParam() = "g03n2c08"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/0 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/1, where GetParam() = "g03n3p04"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/1 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/2, where GetParam() = "g04n2c08"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/2 (2 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/3, where GetParam() = "g04n3p04"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/3 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/4, where GetParam() = "g05n2c08"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/4 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/5, where GetParam() = "g05n3p04"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/5 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/6, where GetParam() = "g07n2c08"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/6 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/7, where GetParam() = "g07n3p04"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/7 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/8, where GetParam() = "g25n2c08"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/8 (3 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Gamma.decode/9, where GetParam() = "g25n3p04"
[       OK ] Imgcodecs_Png_PngSuite_Gamma.decode/9 (2 ms)
[----------] 10 tests from Imgcodecs_Png_PngSuite_Gamma (28 ms total)

[----------] 14 tests from Imgcodecs_Png_PngSuite_Corrupted
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/0, where GetParam() = "xc1n0g08"
libpng warning: Invalid color type in IHDR
libpng error: Invalid IHDR data
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/0 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/1, where GetParam() = "xc9n2c08"
libpng warning: Invalid color type in IHDR
libpng error: Invalid IHDR data
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/1 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/2, where GetParam() = "xcrn0g04"
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/2 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/3, where GetParam() = "xcsn0g01"
libpng error: IDAT: CRC error
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/3 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/4, where GetParam() = "xd0n2c08"
libpng warning: Invalid bit depth in IHDR
libpng warning: Invalid color type/bit depth combination in IHDR
libpng error: Invalid IHDR data
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/4 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/5, where GetParam() = "xd3n2c08"
libpng warning: Invalid bit depth in IHDR
libpng warning: Invalid color type/bit depth combination in IHDR
libpng error: Invalid IHDR data
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/5 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/6, where GetParam() = "xd9n2c08"
libpng warning: Invalid bit depth in IHDR
libpng error: Invalid IHDR data
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/6 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/7, where GetParam() = "xdtn0g01"
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/7 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/8, where GetParam() = "xhdn0g08"
libpng error: IHDR: CRC error
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/8 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/9, where GetParam() = "xlfn0g04"
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/9 (1 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/10, where GetParam() = "xs1n0g01"
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/10 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/11, where GetParam() = "xs2n0g01"
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/11 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/12, where GetParam() = "xs4n0g01"
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/12 (0 ms)
[ RUN      ] Imgcodecs_Png_PngSuite_Corrupted.decode/13, where GetParam() = "xs7n0g01"
[       OK ] Imgcodecs_Png_PngSuite_Corrupted.decode/13 (0 ms)
[----------] 14 tests from Imgcodecs_Png_PngSuite_Corrupted (2 ms total)

[----------] 13 tests from Imgcodecs_Png_Encode
[ RUN      ] Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:671: Failure
Expected equality of these values:
  buf.size()
    Which is: 310
  file_buf.size()
    Which is: 319
[  FAILED  ] Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:671: Failure
Expected equality of these values:
  buf.size()
    Which is: 2459
  file_buf.size()
    Which is: 2475
[  FAILED  ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6) (1 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/2, where GetParam() = ("f01n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_SUB, 6)
[       OK ] Imgcodecs_Png_Encode.params/2 (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/3, where GetParam() = ("f01n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_SUB, 6)
[       OK ] Imgcodecs_Png_Encode.params/3 (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/4, where GetParam() = ("f02n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_UP, 6)
[       OK ] Imgcodecs_Png_Encode.params/4 (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/5, where GetParam() = ("f02n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_UP, 6)
[       OK ] Imgcodecs_Png_Encode.params/5 (1 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:671: Failure
Expected equality of these values:
  buf.size()
    Which is: 388
  file_buf.size()
    Which is: 389
[  FAILED  ] Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/7, where GetParam() = ("f03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)
[       OK ] Imgcodecs_Png_Encode.params/7 (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/8, where GetParam() = ("f04n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_PAETH, 6)
[       OK ] Imgcodecs_Png_Encode.params/8 (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/9, where GetParam() = ("f04n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_PAETH, 6)
[       OK ] Imgcodecs_Png_Encode.params/9 (1 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:671: Failure
Expected equality of these values:
  buf.size()
    Which is: 231
  file_buf.size()
    Which is: 232
[  FAILED  ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/11, where GetParam() = ("z06n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 6)
[       OK ] Imgcodecs_Png_Encode.params/11 (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/12, where GetParam() = ("z09n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 9)
[       OK ] Imgcodecs_Png_Encode.params/12 (1 ms)
[----------] 13 tests from Imgcodecs_Png_Encode (4 ms total)

[----------] 10 tests from Imgcodecs_Png_ImwriteFlags
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/0, where GetParam() = ("../perf/512x512.png", 0, 788279)
[       OK ] Imgcodecs_Png_ImwriteFlags.compression_level/0 (20 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 166032
  compression_level_output_size
    Which is: 179503
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503) (27 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 163466
  compression_level_output_size
    Which is: 176007
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007) (29 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 160342
  compression_level_output_size
    Which is: 170497
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497) (30 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 158953
  compression_level_output_size
    Which is: 163357
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357) (32 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 154806
  compression_level_output_size
    Which is: 159190
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190) (36 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 152973
  compression_level_output_size
    Which is: 156621
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621) (41 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 152325
  compression_level_output_size
    Which is: 155696
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696) (47 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 151094
  compression_level_output_size
    Which is: 153708
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708) (75 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)
/home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/test/test_png.cpp:706: Failure
Expected equality of these values:
  buf.size()
    Which is: 152874
  compression_level_output_size
    Which is: 152181
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181) (103 ms)
[----------] 10 tests from Imgcodecs_Png_ImwriteFlags (440 ms total)

[----------] 7 tests from Imgcodecs_Png_ZLIBBUFFER_SIZE
[ RUN      ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/0, where GetParam() = 5
[ WARN:0@22.441] global grfmt_png.cpp:1098 write The value(5) for IMWRITE_PNG_ZLIBBUFFER_SIZE must be between 6 to 1024*1024. It is fallbacked to 6
[       OK ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/0 (1 ms)
[ RUN      ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/1, where GetParam() = 6
[       OK ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/1 (1 ms)
[ RUN      ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/2, where GetParam() = 8192
[       OK ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/2 (1 ms)
[ RUN      ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/3, where GetParam() = 131072
[       OK ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/3 (1 ms)
[ RUN      ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/4, where GetParam() = 262144
[       OK ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/4 (1 ms)
[ RUN      ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/5, where GetParam() = 1048576
[       OK ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/5 (0 ms)
[ RUN      ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/6, where GetParam() = 1048577
[ WARN:0@22.446] global grfmt_png.cpp:1098 write The value(1048577) for IMWRITE_PNG_ZLIBBUFFER_SIZE must be between 6 to 1024*1024. It is fallbacked to 1048576
[       OK ] Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/6 (1 ms)
[----------] 7 tests from Imgcodecs_Png_ZLIBBUFFER_SIZE (6 ms total)

[----------] 4 tests from Imgcodecs_Jpeg_decode_cmyk
[ RUN      ] Imgcodecs_Jpeg_decode_cmyk.regression25274/0, where GetParam() = 1
[       OK ] Imgcodecs_Jpeg_decode_cmyk.regression25274/0 (13 ms)
[ RUN      ] Imgcodecs_Jpeg_decode_cmyk.regression25274/1, where GetParam() = 256
[       OK ] Imgcodecs_Jpeg_decode_cmyk.regression25274/1 (13 ms)
[ RUN      ] Imgcodecs_Jpeg_decode_cmyk.regression25274/2, where GetParam() = 0
[       OK ] Imgcodecs_Jpeg_decode_cmyk.regression25274/2 (10 ms)
[ RUN      ] Imgcodecs_Jpeg_decode_cmyk.regression25274/3, where GetParam() = 4
[       OK ] Imgcodecs_Jpeg_decode_cmyk.regression25274/3 (12 ms)
[----------] 4 tests from Imgcodecs_Jpeg_decode_cmyk (49 ms total)

[----------] 9 tests from Imgcodecs_Jpeg_encode_withLumaChromaQuality
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/0, where GetParam() = (70, 70)
[ WARN:0@22.516] global grfmt_jpeg.cpp:854 write IMWRITE_JPEG_LUMA/CHROMA_QUALITY are not supported bacause JPEG_LIB_VERSION < 70.
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/0 (24 ms)
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/1, where GetParam() = (70, 95)
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/1 (24 ms)
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/2, where GetParam() = (70, 100)
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/2 (24 ms)
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/3, where GetParam() = (95, 70)
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/3 (25 ms)
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/4, where GetParam() = (95, 95)
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/4 (25 ms)
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/5, where GetParam() = (95, 100)
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/5 (25 ms)
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/6, where GetParam() = (100, 70)
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/6 (26 ms)
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/7, where GetParam() = (100, 95)
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/7 (26 ms)
[ RUN      ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/8, where GetParam() = (100, 100)
[       OK ] Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/8 (26 ms)
[----------] 9 tests from Imgcodecs_Jpeg_encode_withLumaChromaQuality (225 ms total)

[----------] 72 tests from All/Imgcodecs_FileMode
[ RUN      ] All/Imgcodecs_FileMode.regression/0, where GetParam() = ("readwrite/Rome.jp2", -1)
[       OK ] All/Imgcodecs_FileMode.regression/0 (205 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/1, where GetParam() = ("readwrite/Rome.jp2", 0)
[       OK ] All/Imgcodecs_FileMode.regression/1 (205 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/2, where GetParam() = ("readwrite/Rome.jp2", 1)
[       OK ] All/Imgcodecs_FileMode.regression/2 (206 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/3, where GetParam() = ("readwrite/Rome.jp2", 256)
[       OK ] All/Imgcodecs_FileMode.regression/3 (207 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/4, where GetParam() = ("readwrite/Rome.jp2", 2)
[       OK ] All/Imgcodecs_FileMode.regression/4 (205 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/5, where GetParam() = ("readwrite/Rome.jp2", 4)
[       OK ] All/Imgcodecs_FileMode.regression/5 (206 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/6, where GetParam() = ("readwrite/Bretagne2.jp2", -1)
[       OK ] All/Imgcodecs_FileMode.regression/6 (1514 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/7, where GetParam() = ("readwrite/Bretagne2.jp2", 0)
[       OK ] All/Imgcodecs_FileMode.regression/7 (1501 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/8, where GetParam() = ("readwrite/Bretagne2.jp2", 1)
[       OK ] All/Imgcodecs_FileMode.regression/8 (1518 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/9, where GetParam() = ("readwrite/Bretagne2.jp2", 256)
[       OK ] All/Imgcodecs_FileMode.regression/9 (1513 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/10, where GetParam() = ("readwrite/Bretagne2.jp2", 2)
[       OK ] All/Imgcodecs_FileMode.regression/10 (1507 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/11, where GetParam() = ("readwrite/Bretagne2.jp2", 4)
[       OK ] All/Imgcodecs_FileMode.regression/11 (1525 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/12, where GetParam() = ("readwrite/Bretagne2.jp2", -1)
[       OK ] All/Imgcodecs_FileMode.regression/12 (1515 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/13, where GetParam() = ("readwrite/Bretagne2.jp2", 0)
[       OK ] All/Imgcodecs_FileMode.regression/13 (1499 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/14, where GetParam() = ("readwrite/Bretagne2.jp2", 1)
[       OK ] All/Imgcodecs_FileMode.regression/14 (1541 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/15, where GetParam() = ("readwrite/Bretagne2.jp2", 256)
[       OK ] All/Imgcodecs_FileMode.regression/15 (1547 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/16, where GetParam() = ("readwrite/Bretagne2.jp2", 2)
[       OK ] All/Imgcodecs_FileMode.regression/16 (1533 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/17, where GetParam() = ("readwrite/Bretagne2.jp2", 4)
[       OK ] All/Imgcodecs_FileMode.regression/17 (1554 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/18, where GetParam() = ("readwrite/Grey.jp2", -1)
[       OK ] All/Imgcodecs_FileMode.regression/18 (1453 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/19, where GetParam() = ("readwrite/Grey.jp2", 0)
[       OK ] All/Imgcodecs_FileMode.regression/19 (1439 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/20, where GetParam() = ("readwrite/Grey.jp2", 1)
[       OK ] All/Imgcodecs_FileMode.regression/20 (1470 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/21, where GetParam() = ("readwrite/Grey.jp2", 256)
[       OK ] All/Imgcodecs_FileMode.regression/21 (1441 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/22, where GetParam() = ("readwrite/Grey.jp2", 2)
[       OK ] All/Imgcodecs_FileMode.regression/22 (1450 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/23, where GetParam() = ("readwrite/Grey.jp2", 4)
[       OK ] All/Imgcodecs_FileMode.regression/23 (1456 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/24, where GetParam() = ("readwrite/Grey.jp2", -1)
[       OK ] All/Imgcodecs_FileMode.regression/24 (1440 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/25, where GetParam() = ("readwrite/Grey.jp2", 0)
[       OK ] All/Imgcodecs_FileMode.regression/25 (1435 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/26, where GetParam() = ("readwrite/Grey.jp2", 1)
[       OK ] All/Imgcodecs_FileMode.regression/26 (1469 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/27, where GetParam() = ("readwrite/Grey.jp2", 256)
[       OK ] All/Imgcodecs_FileMode.regression/27 (1451 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/28, where GetParam() = ("readwrite/Grey.jp2", 2)
[       OK ] All/Imgcodecs_FileMode.regression/28 (1437 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/29, where GetParam() = ("readwrite/Grey.jp2", 4)
[       OK ] All/Imgcodecs_FileMode.regression/29 (1461 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/30, where GetParam() = ("readwrite/balloon.j2c", -1)
[ WARN:0@60.854] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[ WARN:0@62.166] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[       OK ] All/Imgcodecs_FileMode.regression/30 (2680 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/31, where GetParam() = ("readwrite/balloon.j2c", 0)
[ WARN:0@63.535] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[ WARN:0@64.850] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[       OK ] All/Imgcodecs_FileMode.regression/31 (2645 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/32, where GetParam() = ("readwrite/balloon.j2c", 1)
[ WARN:0@66.186] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[ WARN:0@67.491] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[       OK ] All/Imgcodecs_FileMode.regression/32 (2683 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/33, where GetParam() = ("readwrite/balloon.j2c", 256)
[ WARN:0@68.873] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[ WARN:0@70.202] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[       OK ] All/Imgcodecs_FileMode.regression/33 (2713 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/34, where GetParam() = ("readwrite/balloon.j2c", 2)
[ WARN:0@71.593] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[ WARN:0@72.929] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[       OK ] All/Imgcodecs_FileMode.regression/34 (2680 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/35, where GetParam() = ("readwrite/balloon.j2c", 4)
[ WARN:0@74.268] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[ WARN:0@75.573] global grfmt_jpeg2000_openjpeg.cpp:620 readData OpenJPEG2000: Image has unknown or unspecified color space, SRGB is assumed
[       OK ] All/Imgcodecs_FileMode.regression/35 (2692 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/36, where GetParam() = ("readwrite/color_palette_alpha.png", -1)
[       OK ] All/Imgcodecs_FileMode.regression/36 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/37, where GetParam() = ("readwrite/color_palette_alpha.png", 0)
[       OK ] All/Imgcodecs_FileMode.regression/37 (0 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/38, where GetParam() = ("readwrite/color_palette_alpha.png", 1)
[       OK ] All/Imgcodecs_FileMode.regression/38 (0 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/39, where GetParam() = ("readwrite/color_palette_alpha.png", 256)
[       OK ] All/Imgcodecs_FileMode.regression/39 (0 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/40, where GetParam() = ("readwrite/color_palette_alpha.png", 2)
[       OK ] All/Imgcodecs_FileMode.regression/40 (0 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/41, where GetParam() = ("readwrite/color_palette_alpha.png", 4)
[       OK ] All/Imgcodecs_FileMode.regression/41 (0 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/42, where GetParam() = ("readwrite/multipage.tif", -1)
[       OK ] All/Imgcodecs_FileMode.regression/42 (131 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/43, where GetParam() = ("readwrite/multipage.tif", 0)
[       OK ] All/Imgcodecs_FileMode.regression/43 (124 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/44, where GetParam() = ("readwrite/multipage.tif", 1)
[       OK ] All/Imgcodecs_FileMode.regression/44 (124 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/45, where GetParam() = ("readwrite/multipage.tif", 256)
[       OK ] All/Imgcodecs_FileMode.regression/45 (125 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/46, where GetParam() = ("readwrite/multipage.tif", 2)
[       OK ] All/Imgcodecs_FileMode.regression/46 (123 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/47, where GetParam() = ("readwrite/multipage.tif", 4)
[       OK ] All/Imgcodecs_FileMode.regression/47 (124 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/48, where GetParam() = ("readwrite/ordinary.bmp", -1)
[       OK ] All/Imgcodecs_FileMode.regression/48 (2 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/49, where GetParam() = ("readwrite/ordinary.bmp", 0)
[       OK ] All/Imgcodecs_FileMode.regression/49 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/50, where GetParam() = ("readwrite/ordinary.bmp", 1)
[       OK ] All/Imgcodecs_FileMode.regression/50 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/51, where GetParam() = ("readwrite/ordinary.bmp", 256)
[       OK ] All/Imgcodecs_FileMode.regression/51 (2 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/52, where GetParam() = ("readwrite/ordinary.bmp", 2)
[       OK ] All/Imgcodecs_FileMode.regression/52 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/53, where GetParam() = ("readwrite/ordinary.bmp", 4)
[       OK ] All/Imgcodecs_FileMode.regression/53 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/54, where GetParam() = ("readwrite/rle8.bmp", -1)
[       OK ] All/Imgcodecs_FileMode.regression/54 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/55, where GetParam() = ("readwrite/rle8.bmp", 0)
[       OK ] All/Imgcodecs_FileMode.regression/55 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/56, where GetParam() = ("readwrite/rle8.bmp", 1)
[       OK ] All/Imgcodecs_FileMode.regression/56 (2 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/57, where GetParam() = ("readwrite/rle8.bmp", 256)
[       OK ] All/Imgcodecs_FileMode.regression/57 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/58, where GetParam() = ("readwrite/rle8.bmp", 2)
[       OK ] All/Imgcodecs_FileMode.regression/58 (1 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/59, where GetParam() = ("readwrite/rle8.bmp", 4)
[       OK ] All/Imgcodecs_FileMode.regression/59 (2 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/60, where GetParam() = ("readwrite/test_1_c1.jpg", -1)
[       OK ] All/Imgcodecs_FileMode.regression/60 (3 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/61, where GetParam() = ("readwrite/test_1_c1.jpg", 0)
[       OK ] All/Imgcodecs_FileMode.regression/61 (3 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/62, where GetParam() = ("readwrite/test_1_c1.jpg", 1)
[       OK ] All/Imgcodecs_FileMode.regression/62 (5 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/63, where GetParam() = ("readwrite/test_1_c1.jpg", 256)
[       OK ] All/Imgcodecs_FileMode.regression/63 (4 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/64, where GetParam() = ("readwrite/test_1_c1.jpg", 2)
[       OK ] All/Imgcodecs_FileMode.regression/64 (4 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/65, where GetParam() = ("readwrite/test_1_c1.jpg", 4)
[       OK ] All/Imgcodecs_FileMode.regression/65 (3 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/66, where GetParam() = ("readwrite/rle.hdr", -1)
[       OK ] All/Imgcodecs_FileMode.regression/66 (31 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/67, where GetParam() = ("readwrite/rle.hdr", 0)
[       OK ] All/Imgcodecs_FileMode.regression/67 (30 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/68, where GetParam() = ("readwrite/rle.hdr", 1)
[       OK ] All/Imgcodecs_FileMode.regression/68 (31 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/69, where GetParam() = ("readwrite/rle.hdr", 256)
[       OK ] All/Imgcodecs_FileMode.regression/69 (31 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/70, where GetParam() = ("readwrite/rle.hdr", 2)
[       OK ] All/Imgcodecs_FileMode.regression/70 (30 ms)
[ RUN      ] All/Imgcodecs_FileMode.regression/71, where GetParam() = ("readwrite/rle.hdr", 4)
[       OK ] All/Imgcodecs_FileMode.regression/71 (31 ms)
[----------] 72 tests from All/Imgcodecs_FileMode (53976 ms total)

[----------] 4 tests from GDAL/Imgcodecs_FileMode
[ RUN      ] GDAL/Imgcodecs_FileMode.regression/0, where GetParam() = ("readwrite/color_palette_alpha.png", 8)
[       OK ] GDAL/Imgcodecs_FileMode.regression/0 (0 ms)
[ RUN      ] GDAL/Imgcodecs_FileMode.regression/1, where GetParam() = ("readwrite/multipage.tif", 8)
[       OK ] GDAL/Imgcodecs_FileMode.regression/1 (125 ms)
[ RUN      ] GDAL/Imgcodecs_FileMode.regression/2, where GetParam() = ("readwrite/ordinary.bmp", 8)
[       OK ] GDAL/Imgcodecs_FileMode.regression/2 (1 ms)
[ RUN      ] GDAL/Imgcodecs_FileMode.regression/3, where GetParam() = ("readwrite/test_1_c1.jpg", 8)
[       OK ] GDAL/Imgcodecs_FileMode.regression/3 (4 ms)
[----------] 4 tests from GDAL/Imgcodecs_FileMode (130 ms total)

[----------] 60 tests from All/Imgcodecs_ExtSize
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/0, where GetParam() = (".png", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/0 (13 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/1, where GetParam() = (".png", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/1 (47 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/2, where GetParam() = (".png", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/2 (105 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/3, where GetParam() = (".png", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/3 (196 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/4, where GetParam() = (".png", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/4 (294 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/5, where GetParam() = (".tiff", 640x480)
[ WARN:0@77.514] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/5 (42 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/6, where GetParam() = (".tiff", 1280x960)
[ WARN:0@77.643] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/6 (157 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/7, where GetParam() = (".tiff", 1920x1440)
[ WARN:0@77.940] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/7 (342 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/8, where GetParam() = (".tiff", 2560x1920)
[ WARN:0@78.458] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/8 (580 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/9, where GetParam() = (".tiff", 3200x2400)
[ WARN:0@79.264] global grfmt_tiff.cpp:123 TIFF_Warning TIFFReadDirectory: Sum of Photometric type-related color channels and ExtraSamples doesn't match SamplesPerPixel. Defining non-color channels as ExtraSamples.
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/9 (913 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/10, where GetParam() = (".jpg", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/10 (14 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/11, where GetParam() = (".jpg", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/11 (53 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/12, where GetParam() = (".jpg", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/12 (116 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/13, where GetParam() = (".jpg", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/13 (204 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/14, where GetParam() = (".jpg", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/14 (316 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/15, where GetParam() = (".bmp", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/15 (9 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/16, where GetParam() = (".bmp", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/16 (32 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/17, where GetParam() = (".bmp", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/17 (71 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/18, where GetParam() = (".bmp", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/18 (135 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/19, where GetParam() = (".bmp", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/19 (192 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/20, where GetParam() = (".pam", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/20 (8 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/21, where GetParam() = (".pam", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/21 (30 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/22, where GetParam() = (".pam", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/22 (65 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/23, where GetParam() = (".pam", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/23 (114 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/24, where GetParam() = (".pam", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/24 (178 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/25, where GetParam() = (".ppm", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/25 (187 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/26, where GetParam() = (".ppm", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/26 (747 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/27, where GetParam() = (".ppm", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/27 (1676 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/28, where GetParam() = (".ppm", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/28 (2979 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/29, where GetParam() = (".ppm", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/29 (4649 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/30, where GetParam() = (".pgm", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/30 (59 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/31, where GetParam() = (".pgm", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/31 (234 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/32, where GetParam() = (".pgm", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/32 (526 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/33, where GetParam() = (".pgm", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/33 (933 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/34, where GetParam() = (".pgm", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/34 (1458 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/35, where GetParam() = (".pbm", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/35 (5 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/36, where GetParam() = (".pbm", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/36 (20 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/37, where GetParam() = (".pbm", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/37 (44 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/38, where GetParam() = (".pbm", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/38 (78 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/39, where GetParam() = (".pbm", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/39 (121 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/40, where GetParam() = (".pnm", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/40 (9 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/41, where GetParam() = (".pnm", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/41 (33 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/42, where GetParam() = (".pnm", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/42 (73 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/43, where GetParam() = (".pnm", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/43 (128 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/44, where GetParam() = (".pnm", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/44 (200 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/45, where GetParam() = (".pfm", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/45 (23 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/46, where GetParam() = (".pfm", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/46 (83 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/47, where GetParam() = (".pfm", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/47 (269 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/48, where GetParam() = (".pfm", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/48 (585 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/49, where GetParam() = (".pfm", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/49 (896 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/50, where GetParam() = (".gif", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/50 (32 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/51, where GetParam() = (".gif", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/51 (124 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/52, where GetParam() = (".gif", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/52 (276 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/53, where GetParam() = (".gif", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/53 (562 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/54, where GetParam() = (".gif", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/54 (929 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/55, where GetParam() = (".webp", 640x480)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/55 (14 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/56, where GetParam() = (".webp", 1280x960)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/56 (44 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/57, where GetParam() = (".webp", 1920x1440)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/57 (92 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/58, where GetParam() = (".webp", 2560x1920)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/58 (176 ms)
[ RUN      ] All/Imgcodecs_ExtSize.write_imageseq/59, where GetParam() = (".webp", 3200x2400)
[       OK ] All/Imgcodecs_ExtSize.write_imageseq/59 (281 ms)
[----------] 60 tests from All/Imgcodecs_ExtSize (22776 ms total)

[----------] 2 tests from All/Imgcodecs_pbm
[ RUN      ] All/Imgcodecs_pbm.write_read/0, where GetParam() = false
[       OK ] All/Imgcodecs_pbm.write_read/0 (5 ms)
[ RUN      ] All/Imgcodecs_pbm.write_read/1, where GetParam() = true
[       OK ] All/Imgcodecs_pbm.write_read/1 (3 ms)
[----------] 2 tests from All/Imgcodecs_pbm (8 ms total)

[----------] 24 tests from All/Imgcodecs_invalid_key
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/0, where GetParam() = ".png"
[ WARN:0@99.610] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/0 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/1, where GetParam() = ".tiff"
[ WARN:0@99.611] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/1 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/2, where GetParam() = ".jpg"
[ WARN:0@99.611] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/2 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/3, where GetParam() = ".bmp"
[ WARN:0@99.611] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/3 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/4, where GetParam() = ".pam"
[ WARN:0@99.612] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/4 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/5, where GetParam() = ".ppm"
[ WARN:0@99.612] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/5 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/6, where GetParam() = ".pgm"
[ WARN:0@99.612] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/6 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/7, where GetParam() = ".pbm"
[ WARN:0@99.612] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/7 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/8, where GetParam() = ".pnm"
[ WARN:0@99.612] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/8 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/9, where GetParam() = ".pfm"
[ WARN:0@99.612] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/9 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/10, where GetParam() = ".gif"
[ WARN:0@99.612] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/10 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.encode_regression27557/11, where GetParam() = ".webp"
[ WARN:0@99.613] global loadsave.cpp:1701 imencodeWithMetadata An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.encode_regression27557/11 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/0, where GetParam() = ".png"
[ WARN:0@99.614] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/0 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/1, where GetParam() = ".tiff"
[ WARN:0@99.615] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/1 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/2, where GetParam() = ".jpg"
[ WARN:0@99.615] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/2 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/3, where GetParam() = ".bmp"
[ WARN:0@99.616] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/3 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/4, where GetParam() = ".pam"
[ WARN:0@99.616] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/4 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/5, where GetParam() = ".ppm"
[ WARN:0@99.617] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/5 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/6, where GetParam() = ".pgm"
[ WARN:0@99.617] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/6 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/7, where GetParam() = ".pbm"
[ WARN:0@99.617] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/7 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/8, where GetParam() = ".pnm"
[ WARN:0@99.618] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/8 (0 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/9, where GetParam() = ".pfm"
[ WARN:0@99.618] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/9 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/10, where GetParam() = ".gif"
[ WARN:0@99.619] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/10 (1 ms)
[ RUN      ] All/Imgcodecs_invalid_key.write_regression27557/11, where GetParam() = ".webp"
[ WARN:0@99.620] global loadsave.cpp:1144 imwrite_ An unknown key(-1) was specified and has been ignored.
[       OK ] All/Imgcodecs_invalid_key.write_regression27557/11 (1 ms)
[----------] 24 tests from All/Imgcodecs_invalid_key (10 ms total)

[----------] 2 tests from All/Imgcodecs_bmp_compress
[ RUN      ] All/Imgcodecs_bmp_compress.rgba32bpp/0, where GetParam() = IMWRITE_BMP_COMPRESSION_RGB
[       OK ] All/Imgcodecs_bmp_compress.rgba32bpp/0 (2 ms)
[ RUN      ] All/Imgcodecs_bmp_compress.rgba32bpp/1, where GetParam() = IMWRITE_BMP_COMPRESSION_BITFIELDS
[       OK ] All/Imgcodecs_bmp_compress.rgba32bpp/1 (2 ms)
[----------] 2 tests from All/Imgcodecs_bmp_compress (4 ms total)

[----------] 28 tests from Imgcodecs_Gif_GifSuite_SingleFrame
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/0, where GetParam() = "basi3p01"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/0 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/1, where GetParam() = "basi3p02"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/1 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/2, where GetParam() = "basi3p04"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/2 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/3, where GetParam() = "basn3p01"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/3 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/4, where GetParam() = "basn3p02"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/4 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/5, where GetParam() = "basn3p04"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/5 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/6, where GetParam() = "ccwn3p08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/6 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/7, where GetParam() = "cdfn2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/7 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/8, where GetParam() = "cdhn2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/8 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/9, where GetParam() = "cdsn2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/9 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/10, where GetParam() = "cdun2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/10 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/11, where GetParam() = "ch1n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/11 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/12, where GetParam() = "cs3n3p08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/12 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/13, where GetParam() = "cs5n2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/13 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/14, where GetParam() = "cs5n3p08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/14 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/15, where GetParam() = "cs8n2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/15 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/16, where GetParam() = "cs8n3p08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/16 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/17, where GetParam() = "exif2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/17 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/18, where GetParam() = "g03n2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/18 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/19, where GetParam() = "g03n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/19 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/20, where GetParam() = "g04n2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/20 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/21, where GetParam() = "g04n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/21 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/22, where GetParam() = "g05n2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/22 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/23, where GetParam() = "g05n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/23 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/24, where GetParam() = "g07n2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/24 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/25, where GetParam() = "g07n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/25 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/26, where GetParam() = "g10n2c08"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/26 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/27, where GetParam() = "g10n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/27 (0 ms)
[----------] 28 tests from Imgcodecs_Gif_GifSuite_SingleFrame (12 ms total)

[----------] 6 tests from Imgcodecs_Gif_GifSuite_SingleFrame_BGRA
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/0, where GetParam() = ("gif_bgra1", 53287)
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/0 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/1, where GetParam() = ("gif_bgra2", 52651)
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/1 (3 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/2, where GetParam() = ("gif_bgra3", 54809)
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/2 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/3, where GetParam() = ("gif_bgra4", 57562)
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/3 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/4, where GetParam() = ("gif_bgra5", 56733)
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/4 (3 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/5, where GetParam() = ("gif_bgra6", 52110)
[       OK ] Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/5 (2 ms)
[----------] 6 tests from Imgcodecs_Gif_GifSuite_SingleFrame_BGRA (14 ms total)

[----------] 39 tests from Imgcodecs_Gif_GifSuite_Read_Write_Suite
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/0, where GetParam() = "g25n2c08"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/0 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/1, where GetParam() = "g25n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/1 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/2, where GetParam() = "s01i3p01"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/2 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/3, where GetParam() = "s01n3p01"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/3 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/4, where GetParam() = "s02i3p01"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/4 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/5, where GetParam() = "s02n3p01"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/5 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/6, where GetParam() = "s03i3p01"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/6 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/7, where GetParam() = "s03n3p01"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/7 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/8, where GetParam() = "s04i3p01"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/8 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/9, where GetParam() = "s04n3p01"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/9 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/10, where GetParam() = "s05i3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/10 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/11, where GetParam() = "s05n3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/11 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/12, where GetParam() = "s06i3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/12 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/13, where GetParam() = "s06n3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/13 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/14, where GetParam() = "s07i3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/14 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/15, where GetParam() = "s07n3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/15 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/16, where GetParam() = "s08i3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/16 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/17, where GetParam() = "s08n3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/17 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/18, where GetParam() = "s09i3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/18 (0 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/19, where GetParam() = "s09n3p02"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/19 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/20, where GetParam() = "s32i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/20 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/21, where GetParam() = "s32n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/21 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/22, where GetParam() = "s33i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/22 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/23, where GetParam() = "s33n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/23 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/24, where GetParam() = "s34i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/24 (1 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/25, where GetParam() = "s34n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/25 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/26, where GetParam() = "s35i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/26 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/27, where GetParam() = "s35n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/27 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/28, where GetParam() = "s36i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/28 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/29, where GetParam() = "s36n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/29 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/30, where GetParam() = "s37i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/30 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/31, where GetParam() = "s37n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/31 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/32, where GetParam() = "s38i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/32 (3 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/33, where GetParam() = "s38n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/33 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/34, where GetParam() = "s39i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/34 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/35, where GetParam() = "s39n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/35 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/36, where GetParam() = "s40i3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/36 (2 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/37, where GetParam() = "s40n3p04"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/37 (3 ms)
[ RUN      ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/38, where GetParam() = "tp0n3p08"
[       OK ] Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/38 (2 ms)
[----------] 39 tests from Imgcodecs_Gif_GifSuite_Read_Write_Suite (57 ms total)

[----------] 7 tests from Imgcodecs_Gif_loop_count
[ RUN      ] Imgcodecs_Gif_loop_count.imwriteanimation/0, where GetParam() = -1
[       OK ] Imgcodecs_Gif_loop_count.imwriteanimation/0 (3 ms)
[ RUN      ] Imgcodecs_Gif_loop_count.imwriteanimation/1, where GetParam() = 0
[       OK ] Imgcodecs_Gif_loop_count.imwriteanimation/1 (3 ms)
[ RUN      ] Imgcodecs_Gif_loop_count.imwriteanimation/2, where GetParam() = 1
[       OK ] Imgcodecs_Gif_loop_count.imwriteanimation/2 (3 ms)
[ RUN      ] Imgcodecs_Gif_loop_count.imwriteanimation/3, where GetParam() = 2
[       OK ] Imgcodecs_Gif_loop_count.imwriteanimation/3 (3 ms)
[ RUN      ] Imgcodecs_Gif_loop_count.imwriteanimation/4, where GetParam() = 65534
[       OK ] Imgcodecs_Gif_loop_count.imwriteanimation/4 (2 ms)
[ RUN      ] Imgcodecs_Gif_loop_count.imwriteanimation/5, where GetParam() = 65535
[       OK ] Imgcodecs_Gif_loop_count.imwriteanimation/5 (2 ms)
[ RUN      ] Imgcodecs_Gif_loop_count.imwriteanimation/6, where GetParam() = 65536
[       OK ] Imgcodecs_Gif_loop_count.imwriteanimation/6 (3 ms)
[----------] 7 tests from Imgcodecs_Gif_loop_count (20 ms total)

[----------] 11 tests from Imgcodecs_Gif_duration
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/0, where GetParam() = -1
[ERROR:0@99.730] global loadsave.cpp:1255 imwriteanimation_ imwriteanimation_('/tmp/__opencv_temp.Dv1Fg1.gif'): can't write data: OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/src/grfmt_gif.cpp:681: error: (-2:Unspecified error) in function 'virtual bool cv::GifEncoder::writeanimation(const cv::Animation&, const std::vector<int>&)'
> It must be positive value (expected: 'frameDelay >= 0'), where
>     'frameDelay' is -1
> must be greater than or equal to
>     '0' is 0

[       OK ] Imgcodecs_Gif_duration.imwriteanimation/0 (2 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/1, where GetParam() = 0
[ WARN:0@99.732] global grfmt_gif.cpp:685 writeanimation frameDelay(0) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.732] global grfmt_gif.cpp:685 writeanimation frameDelay(0) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.732] global grfmt_gif.cpp:685 writeanimation frameDelay(0) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.732] global grfmt_gif.cpp:685 writeanimation frameDelay(0) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.733] global grfmt_gif.cpp:685 writeanimation frameDelay(0) is rounded to 0ms, its behaviour is user application depended.
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/1 (3 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/2, where GetParam() = 1
[ WARN:0@99.735] global grfmt_gif.cpp:685 writeanimation frameDelay(1) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.735] global grfmt_gif.cpp:685 writeanimation frameDelay(1) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.735] global grfmt_gif.cpp:685 writeanimation frameDelay(1) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.735] global grfmt_gif.cpp:685 writeanimation frameDelay(1) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.736] global grfmt_gif.cpp:685 writeanimation frameDelay(1) is rounded to 0ms, its behaviour is user application depended.
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/2 (3 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/3, where GetParam() = 9
[ WARN:0@99.738] global grfmt_gif.cpp:685 writeanimation frameDelay(9) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.738] global grfmt_gif.cpp:685 writeanimation frameDelay(9) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.738] global grfmt_gif.cpp:685 writeanimation frameDelay(9) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.738] global grfmt_gif.cpp:685 writeanimation frameDelay(9) is rounded to 0ms, its behaviour is user application depended.
[ WARN:0@99.738] global grfmt_gif.cpp:685 writeanimation frameDelay(9) is rounded to 0ms, its behaviour is user application depended.
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/3 (3 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/4, where GetParam() = 10
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/4 (3 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/5, where GetParam() = 50
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/5 (3 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/6, where GetParam() = 100
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/6 (2 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/7, where GetParam() = 1000
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/7 (3 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/8, where GetParam() = 655340
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/8 (3 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/9, where GetParam() = 655350
[       OK ] Imgcodecs_Gif_duration.imwriteanimation/9 (3 ms)
[ RUN      ] Imgcodecs_Gif_duration.imwriteanimation/10, where GetParam() = 655360
[ERROR:0@99.757] global loadsave.cpp:1255 imwriteanimation_ imwriteanimation_('/tmp/__opencv_temp.4kgXWH.gif'): can't write data: OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgcodecs/src/grfmt_gif.cpp:687: error: (-2:Unspecified error) in function 'virtual bool cv::GifEncoder::writeanimation(const cv::Animation&, const std::vector<int>&)'
> It requires to be stored in WORD (expected: 'frameDelay10ms <= 65535'), where
>     'frameDelay10ms' is 65536
> must be less than or equal to
>     '65535' is 65535

[       OK ] Imgcodecs_Gif_duration.imwriteanimation/10 (2 ms)
[----------] 11 tests from Imgcodecs_Gif_duration (30 ms total)

[----------] 24 tests from Imgcodecs/Exif
[ RUN      ] Imgcodecs/Exif.exif_orientation/0, where GetParam() = "readwrite/testExifOrientation_1.jpg"
[       OK ] Imgcodecs/Exif.exif_orientation/0 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/1, where GetParam() = "readwrite/testExifOrientation_2.jpg"
[       OK ] Imgcodecs/Exif.exif_orientation/1 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/2, where GetParam() = "readwrite/testExifOrientation_3.jpg"
[       OK ] Imgcodecs/Exif.exif_orientation/2 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/3, where GetParam() = "readwrite/testExifOrientation_4.jpg"
[       OK ] Imgcodecs/Exif.exif_orientation/3 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/4, where GetParam() = "readwrite/testExifOrientation_5.jpg"
[       OK ] Imgcodecs/Exif.exif_orientation/4 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/5, where GetParam() = "readwrite/testExifOrientation_6.jpg"
[       OK ] Imgcodecs/Exif.exif_orientation/5 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/6, where GetParam() = "readwrite/testExifOrientation_7.jpg"
[       OK ] Imgcodecs/Exif.exif_orientation/6 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/7, where GetParam() = "readwrite/testExifOrientation_8.jpg"
[       OK ] Imgcodecs/Exif.exif_orientation/7 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/8, where GetParam() = "readwrite/testExifOrientation_1.png"
[       OK ] Imgcodecs/Exif.exif_orientation/8 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/9, where GetParam() = "readwrite/testExifOrientation_2.png"
[       OK ] Imgcodecs/Exif.exif_orientation/9 (1 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/10, where GetParam() = "readwrite/testExifOrientation_3.png"
[       OK ] Imgcodecs/Exif.exif_orientation/10 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/11, where GetParam() = "readwrite/testExifOrientation_4.png"
[       OK ] Imgcodecs/Exif.exif_orientation/11 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/12, where GetParam() = "readwrite/testExifOrientation_5.png"
[       OK ] Imgcodecs/Exif.exif_orientation/12 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/13, where GetParam() = "readwrite/testExifOrientation_6.png"
[       OK ] Imgcodecs/Exif.exif_orientation/13 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/14, where GetParam() = "readwrite/testExifOrientation_7.png"
[       OK ] Imgcodecs/Exif.exif_orientation/14 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/15, where GetParam() = "readwrite/testExifOrientation_8.png"
[       OK ] Imgcodecs/Exif.exif_orientation/15 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/16, where GetParam() = "readwrite/testExifOrientation_1.webp"
[       OK ] Imgcodecs/Exif.exif_orientation/16 (1 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/17, where GetParam() = "readwrite/testExifOrientation_2.webp"
[       OK ] Imgcodecs/Exif.exif_orientation/17 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/18, where GetParam() = "readwrite/testExifOrientation_3.webp"
[       OK ] Imgcodecs/Exif.exif_orientation/18 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/19, where GetParam() = "readwrite/testExifOrientation_4.webp"
[       OK ] Imgcodecs/Exif.exif_orientation/19 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/20, where GetParam() = "readwrite/testExifOrientation_5.webp"
[       OK ] Imgcodecs/Exif.exif_orientation/20 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/21, where GetParam() = "readwrite/testExifOrientation_6.webp"
[       OK ] Imgcodecs/Exif.exif_orientation/21 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/22, where GetParam() = "readwrite/testExifOrientation_7.webp"
[       OK ] Imgcodecs/Exif.exif_orientation/22 (0 ms)
[ RUN      ] Imgcodecs/Exif.exif_orientation/23, where GetParam() = "readwrite/testExifOrientation_8.webp"
[       OK ] Imgcodecs/Exif.exif_orientation/23 (1 ms)
[----------] 24 tests from Imgcodecs/Exif (4 ms total)

[----------] 2 tests from Imgcodecs/ReadExif_Sanity
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/0, where GetParam() = ("readwrite/testExifOrientation_3.jpg", 916, "Photoshop", 120, 3597, 940)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/0 (0 ms)
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/1, where GetParam() = ("readwrite/testExifOrientation_5.png", 112, "ExifTool", 102, 505, 0)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/1 (0 ms)
[----------] 2 tests from Imgcodecs/ReadExif_Sanity (0 ms total)

[----------] 4 tests from Imgcodecs_ImageCollection
[ RUN      ] Imgcodecs_ImageCollection.animations/0, where GetParam() = ".gif"
[       OK ] Imgcodecs_ImageCollection.animations/0 (10 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/1, where GetParam() = ".png"
[       OK ] Imgcodecs_ImageCollection.animations/1 (9 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/2, where GetParam() = ".tiff"
[       OK ] Imgcodecs_ImageCollection.animations/2 (7 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/3, where GetParam() = ".webp"
[       OK ] Imgcodecs_ImageCollection.animations/3 (9 ms)
[----------] 4 tests from Imgcodecs_ImageCollection (35 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 7 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 3 tests
[ SKIPSTAT ] TAG='verylong' skip 1 tests (2 times in extra skip list)
[ SKIPSTAT ] TAG='skip_other' skip 3 tests
[==========] 790 tests from 51 test cases ran. (99785 ms total)
[  PASSED  ] 775 tests.
[  FAILED  ] 15 tests, listed below:
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9)
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)
[  FAILED  ] Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)

15 FAILED TESTS
  YOU HAVE 216 DISABLED TESTS

```

</details>

Two TIFF compression checks and 13 PNG encoding or write-option checks failed. One TIFF buffer was larger with the default compression setting than with the minimum setting.

| Case | Result |
|---|---|
| `Imgcodecs_WebP.encode_decode_lossless_webp` | PASS |
| `Imgcodecs_WebP.encode_decode_lossy_webp` | PASS |
| `Imgcodecs_WebP.encode_decode_with_alpha_webp` | PASS |
| `Imgcodecs_WebP.encode_decode_LOSSLESS_MODE` | PASS |
| `Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp` | PASS |
| `Imgcodecs_WebP.imwriteanimation_rgba` | PASS |
| `Imgcodecs_WebP.imwriteanimation_rgb` | PASS |
| `Imgcodecs_WebP.imwritemulti_rgba` | PASS |
| `Imgcodecs_WebP.imwritemulti_rgb` | PASS |
| `Imgcodecs_WebP.imencode_rgba` | PASS |
| `Imgcodecs_Tiff.decode_tile16384x16384` | PASS |
| `Imgcodecs_Tiff.write_read_16bit_big_little_endian` | PASS |
| `Imgcodecs_Tiff.decode_tile_remainder` | PASS |
| `Imgcodecs_Tiff.decode_10_12_14` | PASS |
| `Imgcodecs_Tiff.decode_infinite_rowsperstrip` | PASS |
| `Imgcodecs_Tiff.readWrite_unsigned` | PASS |
| `Imgcodecs_Tiff.regression_29615_16UC4` | PASS |
| `Imgcodecs_Tiff.readWrite_32FC1` | PASS |
| `Imgcodecs_Tiff.readWrite_64FC1` | PASS |
| `Imgcodecs_Tiff.readWrite_32FC3_SGILOG` | PASS |
| `Imgcodecs_Tiff.readWrite_32FC3_RAW` | PASS |
| `Imgcodecs_Tiff.read_palette_color_image` | PASS |
| `Imgcodecs_Tiff.read_palette_color_image_rgb_and_bgr` | PASS |
| `Imgcodecs_Tiff.read_16bit_rgb_and_bgr` | PASS |
| `Imgcodecs_Tiff.read_4_bit_palette_color_image` | PASS |
| `Imgcodecs_Tiff.readWrite_predictor` | PASS |
| `Imgcodecs_Tiff.imdecode_no_exception_temporary_file_removed` | PASS |
| `Imgcodecs_Tiff.decode_black_and_write_image_pr12989_grayscale` | PASS |
| `Imgcodecs_Tiff.decode_black_and_write_image_pr12989_default` | PASS |
| `Imgcodecs_Tiff.decode_black_and_write_image_pr17275_grayscale` | PASS |
| `Imgcodecs_Tiff.decode_black_and_write_image_pr17275_default` | PASS |
| `Imgcodecs_Tiff.count_multipage` | PASS |
| `Imgcodecs_Tiff.read_multipage_indexed` | PASS |
| `Imgcodecs_Tiff.read_bigtiff_images` | PASS |
| `Imgcodecs_Tiff.read_junk` | PASS |
| `Imgcodecs_Tiff.support_webp` | PASS |
| `Imgcodecs_Tiff_Modes.write_multipage` | PASS |
| `Imgcodecs_SunRaster.invalid_maptype_returns_empty_29150` | PASS |
| `Imgcodecs_SunRaster.invalid_rastype_returns_empty` | PASS |
| `Imgcodecs_SunRaster.maptype_2_returns_empty` | PASS |
| `Imgcodecs_SunRaster.maptype_max_returns_empty` | PASS |
| `Imgcodecs_SunRaster.truncated_header_returns_empty` | PASS |
| `Imgcodecs_SunRaster.valid_8bpp_grayscale_decodes` | PASS |
| `Imgcodecs_Image.read_write_bmp` | PASS |
| `Imgcodecs_Image.regression_9376` | PASS |
| `Imgcodecs_Image.imread_overload` | PASS |
| `Imgcodecs_Image.write_umat` | PASS |
| `Imgcodecs_Image.multipage_collection_size` | PASS |
| `Imgcodecs_Image.multipage_collection_read_pages_iterator` | PASS |
| `Imgcodecs_Image.multipage_collection_two_iterator` | PASS |
| `Imgcodecs_Image.multipage_collection_operator_plusplus` | PASS |
| `Imgcodecs_Image.multipage_collection_backward_decoding` | PASS |
| `ImgCodecs.multipage_collection_decoding_range_based_for_loop_test` | PASS |
| `ImgCodecs.multipage_collection_two_iterator_operatorpp` | PASS |
| `Imgcodecs.imencodemulti_regression_26207` | PASS |
| `Imgcodecs.imencode_regression_26207_extra` | PASS |
| `Imgcodecs.imwrite_regression_26207_extra` | PASS |
| `Imgcodecs.decode_over2GB` | PASS |
| `Imgcodecs.non_regular_file` | PASS |
| `Imgcodecs.write_parameter_type` | PASS |
| `Imgcodecs.imdecode_user_buffer` | PASS |
| `Imgcodecs_Params.imwrite_regression_22752` | PASS |
| `Imgcodecs_Params.imencode_regression_22752` | PASS |
| `Imgcodecs_Png.write_big` | PASS |
| `Imgcodecs_Png.encode` | PASS |
| `Imgcodecs_Png.regression_ImreadVSCvtColor` | PASS |
| `Imgcodecs_Png.read_color_palette_with_alpha` | PASS |
| `Imgcodecs_Png.decode_regression27295` | PASS |
| `Imgcodecs_Png.decode_regression27744` | PASS |
| `Imgcodecs_Png.Read_Write_With_Exif` | PASS |
| `Imgcodecs_Png.Read_Write_With_Exif_Xmp_Iccp_cICP` | PASS |
| `Imgcodecs_Png.Read_Exif_From_Text` | PASS |
| `Imgcodecs_Png.Read_Exif_From_Text_oversized_length_rejected` | PASS |
| `Imgcodecs_Jpeg.encode_empty` | PASS |
| `Imgcodecs_Jpeg.encode_decode_progressive_jpeg` | PASS |
| `Imgcodecs_Jpeg.encode_decode_optimize_jpeg` | PASS |
| `Imgcodecs_Jpeg.encode_decode_rst_jpeg` | PASS |
| `Imgcodecs_Jpeg.encode_subsamplingfactor_default` | PASS |
| `Imgcodecs_Jpeg.encode_subsamplingfactor_usersetting_valid` | PASS |
| `Imgcodecs_Jpeg.encode_subsamplingfactor_usersetting_invalid` | PASS |
| `Imgcodecs_Jpeg.Read_Write_With_Exif` | PASS |
| `Imgcodecs_Bmp.read_rle8` | PASS |
| `Imgcodecs_Bmp.read_32bit_rgb` | PASS |
| `Imgcodecs_Bmp.rgba_bit_mask` | PASS |
| `Imgcodecs_Bmp.read_32bit_xrgb` | PASS |
| `Imgcodecs_Bmp.rgba_scale` | PASS |
| `Imgcodecs_Hdr.regression` | PASS |
| `Imgcodecs_Hdr.regression_imencode` | PASS |
| `Imgcodecs_Pam.read_write` | PASS |
| `Imgcodecs_Pam.decode_graya_as_gray` | PASS |
| `Imgcodecs_Pfm.read_write` | PASS |
| `Imgcodecs_Gif.read_gif_multi` | PASS |
| `Imgcodecs_Gif.read_gif_big` | PASS |
| `Imgcodecs_Gif.read_gif_multi_bgra` | PASS |
| `Imgcodecs_Gif.read_gif_special` | PASS |
| `Imgcodecs_Gif.write_gif_flags` | PASS |
| `Imgcodecs_Gif.write_gif_big` | PASS |
| `Imgcodecs_Gif.write_gif_multi` | PASS |
| `Imgcodecs_Gif.encode_IMREAD_GRAYSCALE` | PASS |
| `Imgcodecs_Gif.decode_disposal_method` | PASS |
| `Imgcodecs_Gif.imwriteanimation_rgba` | PASS |
| `Imgcodecs_EXR.readWrite_32FC1` | PASS |
| `Imgcodecs_EXR.readWrite_32FC3` | PASS |
| `Imgcodecs_EXR.readWrite_32FC7` | PASS |
| `Imgcodecs_EXR.readWrite_32FC1_half` | PASS |
| `Imgcodecs_EXR.readWrite_32FC3_half` | PASS |
| `Imgcodecs_EXR.readWrite_32FC1_PIZ` | PASS |
| `Imgcodecs_EXR.read_YA_ignore_alpha` | PASS |
| `Imgcodecs_EXR.read_YA_unchanged` | PASS |
| `Imgcodecs_EXR.read_YC_changeDepth` | PASS |
| `Imgcodecs_EXR.readwrite_YCA_ignore_alpha` | PASS |
| `Imgcodecs_EXR.read_YC_unchanged` | PASS |
| `Imgcodecs_EXR.readwrite_YCA_unchanged` | PASS |
| `Imgcodecs_EXR.readwrite_RGBA_togreyscale` | PASS |
| `Imgcodecs_EXR.read_RGBA_ignore_alpha` | PASS |
| `Imgcodecs_EXR.read_RGBA_unchanged` | PASS |
| `Imgcodecs_EXR.imencode_regression_26207_extra` | PASS |
| `Imgcodecs_EXR.imwrite_regression_26207_extra` | PASS |
| `Imgcodecs_Bool.imwrite_true_maps_to_255` | PASS |
| `Imgcodecs_BMP.encode_decode_over1GB_regression27789` | PASS |
| `Imgcodecs_BMP.write_read_over1GB_regression27789` | PASS |
| `Imgcodecs_APNG.imwriteanimation_rgba` | PASS |
| `Imgcodecs_APNG.imwriteanimation_rgba16u` | PASS |
| `Imgcodecs_APNG.imwriteanimation_rgb` | PASS |
| `Imgcodecs_APNG.imwriteanimation_gray` | PASS |
| `Imgcodecs_APNG.imwritemulti_rgba` | PASS |
| `Imgcodecs_APNG.imwritemulti_rgb` | PASS |
| `Imgcodecs_APNG.imwritemulti_gray` | PASS |
| `Imgcodecs_APNG.imwriteanimation_bgcolor` | PASS |
| `Imgcodecs_APNG.imencode_rgba` | PASS |
| `Imgcodecs_APNG.imdecode_animation` | PASS |
| `Imgcodecs_APNG.imencode_animation` | PASS |
| `Imgcodecs_APNG.animation_has_hidden_frame` | PASS |
| `Imgcodecs_APNG.animation_imread_preview` | PASS |
| `Imgcodecs_APNG.imread_animation_16u` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_qomit_LOSSLESS, where GetParam() = (-1, -1, 1)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_q80_LOSSY, where GetParam() = (-1, 80, 0)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OMIT_q101_LOSSLESS, where GetParam() = (-1, 101, 1)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_qomit_LOSSLESS, where GetParam() = (0, -1, 1)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_q80_LOSSY, where GetParam() = (0, 80, 0)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/OFF_q101_LOSSLESS, where GetParam() = (0, 101, 1)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_qomit_LOSSLESS, where GetParam() = (1, -1, 1)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_q80_LOSSLESS, where GetParam() = (1, 80, 1)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/ON_q101_LOSSLESS, where GetParam() = (1, 101, 1)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_qomit_EXACT, where GetParam() = (2, -1, 2)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_q80_EXACT, where GetParam() = (2, 80, 2)` | PASS |
| `Imgcodecs/Imgcodecs_WebP_Mode_Priority.encode_webp_mode_priority/PRESERVE_q101_EXACT, where GetParam() = (2, 101, 2)` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge.regression/0, where GetParam() = (1073479680, 8UC1, IMREAD_COLOR)` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_decode_Huge.regression/1, where GetParam() = (2147483648, 16UC4, IMREAD_COLOR)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/0, where GetParam() = (8UC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/1, where GetParam() = (8UC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/2, where GetParam() = (8UC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/3, where GetParam() = (8SC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/4, where GetParam() = (8SC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/5, where GetParam() = (8SC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/6, where GetParam() = (16UC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/7, where GetParam() = (16UC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/8, where GetParam() = (16UC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/9, where GetParam() = (16SC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/10, where GetParam() = (16SC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/11, where GetParam() = (16SC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/12, where GetParam() = (32UC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/13, where GetParam() = (32UC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/14, where GetParam() = (32UC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/15, where GetParam() = (32SC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/16, where GetParam() = (32SC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/17, where GetParam() = (32SC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/18, where GetParam() = (64UC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/19, where GetParam() = (64UC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/20, where GetParam() = (64UC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/21, where GetParam() = (64SC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/22, where GetParam() = (64SC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/23, where GetParam() = (64SC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/24, where GetParam() = (32FC1, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/25, where GetParam() = (32FC3, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/26, where GetParam() = (32FC4, true)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/27, where GetParam() = (64FC1, false)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/28, where GetParam() = (64FC3, false)` | PASS |
| `AllTypes/Imgcodecs_Tiff_Types.readWrite_alltypes/29, where GetParam() = (64FC4, false)` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage/0, where GetParam() = -1` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage/1, where GetParam() = 0` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage/2, where GetParam() = 1` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage/3, where GetParam() = 256` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage/4, where GetParam() = 2` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage/5, where GetParam() = 4` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/0, where GetParam() = -1` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/1, where GetParam() = 0` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/2, where GetParam() = 1` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/3, where GetParam() = 256` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/4, where GetParam() = 2` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_all_pages/5, where GetParam() = 4` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/0, where GetParam() = -1` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/1, where GetParam() = 0` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/2, where GetParam() = 1` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/3, where GetParam() = 256` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/4, where GetParam() = 2` | PASS |
| `AllModes/Imgcodecs_Tiff_Modes.decode_multipage_use_memory_buffer_selected_pages/5, where GetParam() = 4` | PASS |
| `compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/0, where GetParam() = -1` | PASS |
| `compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/1, where GetParam() = 1` | PASS |
| `compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/2, where GetParam() = 5` | PASS |
| `compressions_32F/Imgcodecs_Tiff_32F_Compressions_32F.compressions_32F/3, where GetParam() = 8` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/UNKNOWN_0, where GetParam() = UNKNOWN_0` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/NONE, where GetParam() = NONE` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/LZW, where GetParam() = LZW` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/DEFLATE, where GetParam() = DEFLATE` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/ADOBE_DEFLATE, where GetParam() = ADOBE_DEFLATE` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/LZMA, where GetParam() = LZMA` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/ZSTD, where GetParam() = ZSTD` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/WEBP, where GetParam() = WEBP` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/JXL, where GetParam() = JXL` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compression_schema.normal/PIXARFILM, where GetParam() = PIXARFILM` | PASS |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9)` | FAIL |
| `Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)` | FAIL |
| `Imgcodecs_Resize.imread_reduce_flags/0, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_UNCHANGED, 1))` | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/1, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/2, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/3, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/4, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/5, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/6, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| `Imgcodecs_Resize.imread_reduce_flags/7, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_UNCHANGED, 1))` | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/8, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/9, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/10, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/11, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/12, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/13, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| `Imgcodecs_Resize.imread_reduce_flags/14, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_UNCHANGED, 1))` | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/15, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/16, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/17, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/18, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/19, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imread_reduce_flags/20, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| `Imgcodecs_Resize.imdecode_reduce_flags/0, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_UNCHANGED, 1))` | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/1, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/2, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/3, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/4, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/5, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/6, where GetParam() = (("../cv/imgproc/stuff.jpg", 640x480), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| `Imgcodecs_Resize.imdecode_reduce_flags/7, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_UNCHANGED, 1))` | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/8, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/9, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/10, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/11, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/12, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/13, where GetParam() = (("../cv/shared/pic1.png", 400x300), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| `Imgcodecs_Resize.imdecode_reduce_flags/14, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_UNCHANGED, 1))` | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/15, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/16, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/17, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_GRAYSCALE &#124; REDUCED_8, 8))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/18, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_2, 2))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/19, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_4, 4))</code> | PASS |
| <code>Imgcodecs_Resize.imdecode_reduce_flags/20, where GetParam() = (("../highgui/readwrite/ordinary.bmp", 480x272), (IMREAD_COLOR &#124; REDUCED_8, 8))</code> | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_BGR/0, where GetParam() = "png"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_BGR/1, where GetParam() = "tiff"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_BGR/2, where GetParam() = "jpg"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_BGR/3, where GetParam() = "jp2"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_BGR/4, where GetParam() = "bmp"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_BGR/5, where GetParam() = "ppm"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_BGR/6, where GetParam() = "ras"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/0, where GetParam() = "png"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/1, where GetParam() = "tiff"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/2, where GetParam() = "jpg"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/3, where GetParam() = "jp2"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/4, where GetParam() = "bmp"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/5, where GetParam() = "ppm"` | PASS |
| `imgcodecs/Imgcodecs_Image.read_write_GRAYSCALE/6, where GetParam() = "ras"` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/0, where GetParam() = (0, 0)` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/1, where GetParam() = (0, 1)` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/2, where GetParam() = (0, 2)` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/3, where GetParam() = (64, 0)` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/4, where GetParam() = (64, 1)` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/5, where GetParam() = (64, 2)` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/6, where GetParam() = (2, 0)` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/7, where GetParam() = (2, 1)` | PASS |
| `Imgcodecs_Png_ReadIDAT.decode/8, where GetParam() = (2, 2)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/0, where GetParam() = (0, 0)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/1, where GetParam() = (0, 1)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/2, where GetParam() = (0, 2)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/3, where GetParam() = (64, 0)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/4, where GetParam() = (64, 1)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/5, where GetParam() = (64, 2)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/6, where GetParam() = (2, 0)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/7, where GetParam() = (2, 1)` | PASS |
| `Imgcodecs_Png_ReadIDAT.damaged_first_IDAT/8, where GetParam() = (2, 2)` | PASS |
| `Imgcodecs_Png_PngSuite.decode/0, where GetParam() = "basi0g01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/1, where GetParam() = "basi0g02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/2, where GetParam() = "basi0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/3, where GetParam() = "basi0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/4, where GetParam() = "basi0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/5, where GetParam() = "basi2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/6, where GetParam() = "basi2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/7, where GetParam() = "basi3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/8, where GetParam() = "basi3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/9, where GetParam() = "basi3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/10, where GetParam() = "basi3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/11, where GetParam() = "basi4a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/12, where GetParam() = "basi4a16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/13, where GetParam() = "basi6a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/14, where GetParam() = "basi6a16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/15, where GetParam() = "basn0g01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/16, where GetParam() = "basn0g02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/17, where GetParam() = "basn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/18, where GetParam() = "basn0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/19, where GetParam() = "basn0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/20, where GetParam() = "basn2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/21, where GetParam() = "basn2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/22, where GetParam() = "basn3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/23, where GetParam() = "basn3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/24, where GetParam() = "basn3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/25, where GetParam() = "basn3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/26, where GetParam() = "basn4a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/27, where GetParam() = "basn4a16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/28, where GetParam() = "basn6a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/29, where GetParam() = "basn6a16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/30, where GetParam() = "bgai4a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/31, where GetParam() = "bgai4a16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/32, where GetParam() = "bgan6a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/33, where GetParam() = "bgan6a16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/34, where GetParam() = "bgbn4a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/35, where GetParam() = "bggn4a16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/36, where GetParam() = "bgwn6a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/37, where GetParam() = "bgyn6a16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/38, where GetParam() = "ccwn2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/39, where GetParam() = "ccwn3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/40, where GetParam() = "cdfn2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/41, where GetParam() = "cdhn2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/42, where GetParam() = "cdsn2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/43, where GetParam() = "cdun2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/44, where GetParam() = "ch1n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/45, where GetParam() = "ch2n3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/46, where GetParam() = "cm0n0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/47, where GetParam() = "cm7n0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/48, where GetParam() = "cm9n0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/49, where GetParam() = "cs3n2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/50, where GetParam() = "cs3n3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/51, where GetParam() = "cs5n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/52, where GetParam() = "cs5n3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/53, where GetParam() = "cs8n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/54, where GetParam() = "cs8n3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/55, where GetParam() = "ct0n0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/56, where GetParam() = "ct1n0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/57, where GetParam() = "cten0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/58, where GetParam() = "ctfn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/59, where GetParam() = "ctgn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/60, where GetParam() = "cthn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/61, where GetParam() = "ctjn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/62, where GetParam() = "ctzn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/63, where GetParam() = "exif2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/64, where GetParam() = "f00n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/65, where GetParam() = "f00n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/66, where GetParam() = "f01n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/67, where GetParam() = "f01n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/68, where GetParam() = "f02n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/69, where GetParam() = "f02n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/70, where GetParam() = "f03n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/71, where GetParam() = "f03n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/72, where GetParam() = "f04n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/73, where GetParam() = "f04n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/74, where GetParam() = "f99n0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/75, where GetParam() = "g03n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/76, where GetParam() = "g04n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/77, where GetParam() = "g05n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/78, where GetParam() = "g07n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/79, where GetParam() = "g10n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/80, where GetParam() = "g10n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/81, where GetParam() = "g10n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/82, where GetParam() = "g25n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/83, where GetParam() = "oi1n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/84, where GetParam() = "oi1n2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/85, where GetParam() = "oi2n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/86, where GetParam() = "oi2n2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/87, where GetParam() = "oi4n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/88, where GetParam() = "oi4n2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/89, where GetParam() = "oi9n0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/90, where GetParam() = "oi9n2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/91, where GetParam() = "pp0n2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/92, where GetParam() = "pp0n6a08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/93, where GetParam() = "ps1n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/94, where GetParam() = "ps1n2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/95, where GetParam() = "ps2n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/96, where GetParam() = "ps2n2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/97, where GetParam() = "s01i3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/98, where GetParam() = "s01n3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/99, where GetParam() = "s02i3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/100, where GetParam() = "s02n3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/101, where GetParam() = "s03i3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/102, where GetParam() = "s03n3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/103, where GetParam() = "s04i3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/104, where GetParam() = "s04n3p01"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/105, where GetParam() = "s05i3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/106, where GetParam() = "s05n3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/107, where GetParam() = "s06i3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/108, where GetParam() = "s06n3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/109, where GetParam() = "s07i3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/110, where GetParam() = "s07n3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/111, where GetParam() = "s08i3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/112, where GetParam() = "s08n3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/113, where GetParam() = "s09i3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/114, where GetParam() = "s09n3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/115, where GetParam() = "s32i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/116, where GetParam() = "s32n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/117, where GetParam() = "s33i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/118, where GetParam() = "s33n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/119, where GetParam() = "s34i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/120, where GetParam() = "s34n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/121, where GetParam() = "s35i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/122, where GetParam() = "s35n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/123, where GetParam() = "s36i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/124, where GetParam() = "s36n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/125, where GetParam() = "s37i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/126, where GetParam() = "s37n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/127, where GetParam() = "s38i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/128, where GetParam() = "s38n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/129, where GetParam() = "s39i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/130, where GetParam() = "s39n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/131, where GetParam() = "s40i3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/132, where GetParam() = "s40n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/133, where GetParam() = "tbbn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/134, where GetParam() = "tbbn2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/135, where GetParam() = "tbbn3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/136, where GetParam() = "tbgn2c16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/137, where GetParam() = "tbgn3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/138, where GetParam() = "tbrn2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/139, where GetParam() = "tbwn0g16"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/140, where GetParam() = "tbwn3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/141, where GetParam() = "tbyn3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/142, where GetParam() = "tm3n3p02"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/143, where GetParam() = "tp0n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/144, where GetParam() = "tp0n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/145, where GetParam() = "tp0n3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/146, where GetParam() = "tp1n3p08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/147, where GetParam() = "z00n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/148, where GetParam() = "z03n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/149, where GetParam() = "z06n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite.decode/150, where GetParam() = "z09n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/0, where GetParam() = "g03n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/1, where GetParam() = "g03n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/2, where GetParam() = "g04n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/3, where GetParam() = "g04n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/4, where GetParam() = "g05n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/5, where GetParam() = "g05n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/6, where GetParam() = "g07n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/7, where GetParam() = "g07n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/8, where GetParam() = "g25n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Gamma.decode/9, where GetParam() = "g25n3p04"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/0, where GetParam() = "xc1n0g08"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/1, where GetParam() = "xc9n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/2, where GetParam() = "xcrn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/3, where GetParam() = "xcsn0g01"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/4, where GetParam() = "xd0n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/5, where GetParam() = "xd3n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/6, where GetParam() = "xd9n2c08"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/7, where GetParam() = "xdtn0g01"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/8, where GetParam() = "xhdn0g08"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/9, where GetParam() = "xlfn0g04"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/10, where GetParam() = "xs1n0g01"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/11, where GetParam() = "xs2n0g01"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/12, where GetParam() = "xs4n0g01"` | PASS |
| `Imgcodecs_Png_PngSuite_Corrupted.decode/13, where GetParam() = "xs7n0g01"` | PASS |
| `Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)` | FAIL |
| `Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)` | FAIL |
| `Imgcodecs_Png_Encode.params/2, where GetParam() = ("f01n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_SUB, 6)` | PASS |
| `Imgcodecs_Png_Encode.params/3, where GetParam() = ("f01n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_SUB, 6)` | PASS |
| `Imgcodecs_Png_Encode.params/4, where GetParam() = ("f02n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_UP, 6)` | PASS |
| `Imgcodecs_Png_Encode.params/5, where GetParam() = ("f02n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_UP, 6)` | PASS |
| `Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)` | FAIL |
| `Imgcodecs_Png_Encode.params/7, where GetParam() = ("f03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)` | PASS |
| `Imgcodecs_Png_Encode.params/8, where GetParam() = ("f04n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_PAETH, 6)` | PASS |
| `Imgcodecs_Png_Encode.params/9, where GetParam() = ("f04n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_PAETH, 6)` | PASS |
| `Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3)` | FAIL |
| `Imgcodecs_Png_Encode.params/11, where GetParam() = ("z06n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 6)` | PASS |
| `Imgcodecs_Png_Encode.params/12, where GetParam() = ("z09n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 9)` | PASS |
| `Imgcodecs_Png_ImwriteFlags.compression_level/0, where GetParam() = ("../perf/512x512.png", 0, 788279)` | PASS |
| `Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503)` | FAIL |
| `Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)` | FAIL |
| `Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)` | FAIL |
| `Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)` | FAIL |
| `Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)` | FAIL |
| `Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)` | FAIL |
| `Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)` | FAIL |
| `Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)` | FAIL |
| `Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)` | FAIL |
| `Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/0, where GetParam() = 5` | PASS |
| `Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/1, where GetParam() = 6` | PASS |
| `Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/2, where GetParam() = 8192` | PASS |
| `Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/3, where GetParam() = 131072` | PASS |
| `Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/4, where GetParam() = 262144` | PASS |
| `Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/5, where GetParam() = 1048576` | PASS |
| `Imgcodecs_Png_ZLIBBUFFER_SIZE.encode_regression_27614/6, where GetParam() = 1048577` | PASS |
| `Imgcodecs_Jpeg_decode_cmyk.regression25274/0, where GetParam() = 1` | PASS |
| `Imgcodecs_Jpeg_decode_cmyk.regression25274/1, where GetParam() = 256` | PASS |
| `Imgcodecs_Jpeg_decode_cmyk.regression25274/2, where GetParam() = 0` | PASS |
| `Imgcodecs_Jpeg_decode_cmyk.regression25274/3, where GetParam() = 4` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/0, where GetParam() = (70, 70)` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/1, where GetParam() = (70, 95)` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/2, where GetParam() = (70, 100)` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/3, where GetParam() = (95, 70)` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/4, where GetParam() = (95, 95)` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/5, where GetParam() = (95, 100)` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/6, where GetParam() = (100, 70)` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/7, where GetParam() = (100, 95)` | PASS |
| `Imgcodecs_Jpeg_encode_withLumaChromaQuality.basic/8, where GetParam() = (100, 100)` | PASS |
| `All/Imgcodecs_FileMode.regression/0, where GetParam() = ("readwrite/Rome.jp2", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/1, where GetParam() = ("readwrite/Rome.jp2", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/2, where GetParam() = ("readwrite/Rome.jp2", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/3, where GetParam() = ("readwrite/Rome.jp2", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/4, where GetParam() = ("readwrite/Rome.jp2", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/5, where GetParam() = ("readwrite/Rome.jp2", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/6, where GetParam() = ("readwrite/Bretagne2.jp2", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/7, where GetParam() = ("readwrite/Bretagne2.jp2", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/8, where GetParam() = ("readwrite/Bretagne2.jp2", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/9, where GetParam() = ("readwrite/Bretagne2.jp2", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/10, where GetParam() = ("readwrite/Bretagne2.jp2", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/11, where GetParam() = ("readwrite/Bretagne2.jp2", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/12, where GetParam() = ("readwrite/Bretagne2.jp2", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/13, where GetParam() = ("readwrite/Bretagne2.jp2", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/14, where GetParam() = ("readwrite/Bretagne2.jp2", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/15, where GetParam() = ("readwrite/Bretagne2.jp2", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/16, where GetParam() = ("readwrite/Bretagne2.jp2", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/17, where GetParam() = ("readwrite/Bretagne2.jp2", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/18, where GetParam() = ("readwrite/Grey.jp2", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/19, where GetParam() = ("readwrite/Grey.jp2", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/20, where GetParam() = ("readwrite/Grey.jp2", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/21, where GetParam() = ("readwrite/Grey.jp2", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/22, where GetParam() = ("readwrite/Grey.jp2", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/23, where GetParam() = ("readwrite/Grey.jp2", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/24, where GetParam() = ("readwrite/Grey.jp2", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/25, where GetParam() = ("readwrite/Grey.jp2", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/26, where GetParam() = ("readwrite/Grey.jp2", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/27, where GetParam() = ("readwrite/Grey.jp2", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/28, where GetParam() = ("readwrite/Grey.jp2", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/29, where GetParam() = ("readwrite/Grey.jp2", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/30, where GetParam() = ("readwrite/balloon.j2c", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/31, where GetParam() = ("readwrite/balloon.j2c", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/32, where GetParam() = ("readwrite/balloon.j2c", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/33, where GetParam() = ("readwrite/balloon.j2c", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/34, where GetParam() = ("readwrite/balloon.j2c", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/35, where GetParam() = ("readwrite/balloon.j2c", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/36, where GetParam() = ("readwrite/color_palette_alpha.png", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/37, where GetParam() = ("readwrite/color_palette_alpha.png", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/38, where GetParam() = ("readwrite/color_palette_alpha.png", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/39, where GetParam() = ("readwrite/color_palette_alpha.png", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/40, where GetParam() = ("readwrite/color_palette_alpha.png", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/41, where GetParam() = ("readwrite/color_palette_alpha.png", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/42, where GetParam() = ("readwrite/multipage.tif", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/43, where GetParam() = ("readwrite/multipage.tif", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/44, where GetParam() = ("readwrite/multipage.tif", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/45, where GetParam() = ("readwrite/multipage.tif", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/46, where GetParam() = ("readwrite/multipage.tif", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/47, where GetParam() = ("readwrite/multipage.tif", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/48, where GetParam() = ("readwrite/ordinary.bmp", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/49, where GetParam() = ("readwrite/ordinary.bmp", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/50, where GetParam() = ("readwrite/ordinary.bmp", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/51, where GetParam() = ("readwrite/ordinary.bmp", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/52, where GetParam() = ("readwrite/ordinary.bmp", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/53, where GetParam() = ("readwrite/ordinary.bmp", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/54, where GetParam() = ("readwrite/rle8.bmp", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/55, where GetParam() = ("readwrite/rle8.bmp", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/56, where GetParam() = ("readwrite/rle8.bmp", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/57, where GetParam() = ("readwrite/rle8.bmp", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/58, where GetParam() = ("readwrite/rle8.bmp", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/59, where GetParam() = ("readwrite/rle8.bmp", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/60, where GetParam() = ("readwrite/test_1_c1.jpg", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/61, where GetParam() = ("readwrite/test_1_c1.jpg", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/62, where GetParam() = ("readwrite/test_1_c1.jpg", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/63, where GetParam() = ("readwrite/test_1_c1.jpg", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/64, where GetParam() = ("readwrite/test_1_c1.jpg", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/65, where GetParam() = ("readwrite/test_1_c1.jpg", 4)` | PASS |
| `All/Imgcodecs_FileMode.regression/66, where GetParam() = ("readwrite/rle.hdr", -1)` | PASS |
| `All/Imgcodecs_FileMode.regression/67, where GetParam() = ("readwrite/rle.hdr", 0)` | PASS |
| `All/Imgcodecs_FileMode.regression/68, where GetParam() = ("readwrite/rle.hdr", 1)` | PASS |
| `All/Imgcodecs_FileMode.regression/69, where GetParam() = ("readwrite/rle.hdr", 256)` | PASS |
| `All/Imgcodecs_FileMode.regression/70, where GetParam() = ("readwrite/rle.hdr", 2)` | PASS |
| `All/Imgcodecs_FileMode.regression/71, where GetParam() = ("readwrite/rle.hdr", 4)` | PASS |
| `GDAL/Imgcodecs_FileMode.regression/0, where GetParam() = ("readwrite/color_palette_alpha.png", 8)` | PASS |
| `GDAL/Imgcodecs_FileMode.regression/1, where GetParam() = ("readwrite/multipage.tif", 8)` | PASS |
| `GDAL/Imgcodecs_FileMode.regression/2, where GetParam() = ("readwrite/ordinary.bmp", 8)` | PASS |
| `GDAL/Imgcodecs_FileMode.regression/3, where GetParam() = ("readwrite/test_1_c1.jpg", 8)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/0, where GetParam() = (".png", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/1, where GetParam() = (".png", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/2, where GetParam() = (".png", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/3, where GetParam() = (".png", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/4, where GetParam() = (".png", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/5, where GetParam() = (".tiff", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/6, where GetParam() = (".tiff", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/7, where GetParam() = (".tiff", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/8, where GetParam() = (".tiff", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/9, where GetParam() = (".tiff", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/10, where GetParam() = (".jpg", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/11, where GetParam() = (".jpg", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/12, where GetParam() = (".jpg", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/13, where GetParam() = (".jpg", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/14, where GetParam() = (".jpg", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/15, where GetParam() = (".bmp", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/16, where GetParam() = (".bmp", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/17, where GetParam() = (".bmp", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/18, where GetParam() = (".bmp", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/19, where GetParam() = (".bmp", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/20, where GetParam() = (".pam", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/21, where GetParam() = (".pam", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/22, where GetParam() = (".pam", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/23, where GetParam() = (".pam", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/24, where GetParam() = (".pam", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/25, where GetParam() = (".ppm", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/26, where GetParam() = (".ppm", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/27, where GetParam() = (".ppm", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/28, where GetParam() = (".ppm", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/29, where GetParam() = (".ppm", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/30, where GetParam() = (".pgm", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/31, where GetParam() = (".pgm", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/32, where GetParam() = (".pgm", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/33, where GetParam() = (".pgm", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/34, where GetParam() = (".pgm", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/35, where GetParam() = (".pbm", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/36, where GetParam() = (".pbm", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/37, where GetParam() = (".pbm", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/38, where GetParam() = (".pbm", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/39, where GetParam() = (".pbm", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/40, where GetParam() = (".pnm", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/41, where GetParam() = (".pnm", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/42, where GetParam() = (".pnm", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/43, where GetParam() = (".pnm", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/44, where GetParam() = (".pnm", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/45, where GetParam() = (".pfm", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/46, where GetParam() = (".pfm", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/47, where GetParam() = (".pfm", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/48, where GetParam() = (".pfm", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/49, where GetParam() = (".pfm", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/50, where GetParam() = (".gif", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/51, where GetParam() = (".gif", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/52, where GetParam() = (".gif", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/53, where GetParam() = (".gif", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/54, where GetParam() = (".gif", 3200x2400)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/55, where GetParam() = (".webp", 640x480)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/56, where GetParam() = (".webp", 1280x960)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/57, where GetParam() = (".webp", 1920x1440)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/58, where GetParam() = (".webp", 2560x1920)` | PASS |
| `All/Imgcodecs_ExtSize.write_imageseq/59, where GetParam() = (".webp", 3200x2400)` | PASS |
| `All/Imgcodecs_pbm.write_read/0, where GetParam() = false` | PASS |
| `All/Imgcodecs_pbm.write_read/1, where GetParam() = true` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/0, where GetParam() = ".png"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/1, where GetParam() = ".tiff"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/2, where GetParam() = ".jpg"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/3, where GetParam() = ".bmp"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/4, where GetParam() = ".pam"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/5, where GetParam() = ".ppm"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/6, where GetParam() = ".pgm"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/7, where GetParam() = ".pbm"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/8, where GetParam() = ".pnm"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/9, where GetParam() = ".pfm"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/10, where GetParam() = ".gif"` | PASS |
| `All/Imgcodecs_invalid_key.encode_regression27557/11, where GetParam() = ".webp"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/0, where GetParam() = ".png"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/1, where GetParam() = ".tiff"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/2, where GetParam() = ".jpg"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/3, where GetParam() = ".bmp"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/4, where GetParam() = ".pam"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/5, where GetParam() = ".ppm"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/6, where GetParam() = ".pgm"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/7, where GetParam() = ".pbm"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/8, where GetParam() = ".pnm"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/9, where GetParam() = ".pfm"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/10, where GetParam() = ".gif"` | PASS |
| `All/Imgcodecs_invalid_key.write_regression27557/11, where GetParam() = ".webp"` | PASS |
| `All/Imgcodecs_bmp_compress.rgba32bpp/0, where GetParam() = IMWRITE_BMP_COMPRESSION_RGB` | PASS |
| `All/Imgcodecs_bmp_compress.rgba32bpp/1, where GetParam() = IMWRITE_BMP_COMPRESSION_BITFIELDS` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/0, where GetParam() = "basi3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/1, where GetParam() = "basi3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/2, where GetParam() = "basi3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/3, where GetParam() = "basn3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/4, where GetParam() = "basn3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/5, where GetParam() = "basn3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/6, where GetParam() = "ccwn3p08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/7, where GetParam() = "cdfn2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/8, where GetParam() = "cdhn2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/9, where GetParam() = "cdsn2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/10, where GetParam() = "cdun2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/11, where GetParam() = "ch1n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/12, where GetParam() = "cs3n3p08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/13, where GetParam() = "cs5n2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/14, where GetParam() = "cs5n3p08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/15, where GetParam() = "cs8n2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/16, where GetParam() = "cs8n3p08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/17, where GetParam() = "exif2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/18, where GetParam() = "g03n2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/19, where GetParam() = "g03n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/20, where GetParam() = "g04n2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/21, where GetParam() = "g04n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/22, where GetParam() = "g05n2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/23, where GetParam() = "g05n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/24, where GetParam() = "g07n2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/25, where GetParam() = "g07n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/26, where GetParam() = "g10n2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame.read_gif_single/27, where GetParam() = "g10n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/0, where GetParam() = ("gif_bgra1", 53287)` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/1, where GetParam() = ("gif_bgra2", 52651)` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/2, where GetParam() = ("gif_bgra3", 54809)` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/3, where GetParam() = ("gif_bgra4", 57562)` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/4, where GetParam() = ("gif_bgra5", 56733)` | PASS |
| `Imgcodecs_Gif_GifSuite_SingleFrame_BGRA.read_gif_single_bgra/5, where GetParam() = ("gif_bgra6", 52110)` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/0, where GetParam() = "g25n2c08"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/1, where GetParam() = "g25n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/2, where GetParam() = "s01i3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/3, where GetParam() = "s01n3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/4, where GetParam() = "s02i3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/5, where GetParam() = "s02n3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/6, where GetParam() = "s03i3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/7, where GetParam() = "s03n3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/8, where GetParam() = "s04i3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/9, where GetParam() = "s04n3p01"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/10, where GetParam() = "s05i3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/11, where GetParam() = "s05n3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/12, where GetParam() = "s06i3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/13, where GetParam() = "s06n3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/14, where GetParam() = "s07i3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/15, where GetParam() = "s07n3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/16, where GetParam() = "s08i3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/17, where GetParam() = "s08n3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/18, where GetParam() = "s09i3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/19, where GetParam() = "s09n3p02"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/20, where GetParam() = "s32i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/21, where GetParam() = "s32n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/22, where GetParam() = "s33i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/23, where GetParam() = "s33n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/24, where GetParam() = "s34i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/25, where GetParam() = "s34n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/26, where GetParam() = "s35i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/27, where GetParam() = "s35n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/28, where GetParam() = "s36i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/29, where GetParam() = "s36n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/30, where GetParam() = "s37i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/31, where GetParam() = "s37n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/32, where GetParam() = "s38i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/33, where GetParam() = "s38n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/34, where GetParam() = "s39i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/35, where GetParam() = "s39n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/36, where GetParam() = "s40i3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/37, where GetParam() = "s40n3p04"` | PASS |
| `Imgcodecs_Gif_GifSuite_Read_Write_Suite.read_gif_single/38, where GetParam() = "tp0n3p08"` | PASS |
| `Imgcodecs_Gif_loop_count.imwriteanimation/0, where GetParam() = -1` | PASS |
| `Imgcodecs_Gif_loop_count.imwriteanimation/1, where GetParam() = 0` | PASS |
| `Imgcodecs_Gif_loop_count.imwriteanimation/2, where GetParam() = 1` | PASS |
| `Imgcodecs_Gif_loop_count.imwriteanimation/3, where GetParam() = 2` | PASS |
| `Imgcodecs_Gif_loop_count.imwriteanimation/4, where GetParam() = 65534` | PASS |
| `Imgcodecs_Gif_loop_count.imwriteanimation/5, where GetParam() = 65535` | PASS |
| `Imgcodecs_Gif_loop_count.imwriteanimation/6, where GetParam() = 65536` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/0, where GetParam() = -1` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/1, where GetParam() = 0` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/2, where GetParam() = 1` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/3, where GetParam() = 9` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/4, where GetParam() = 10` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/5, where GetParam() = 50` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/6, where GetParam() = 100` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/7, where GetParam() = 1000` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/8, where GetParam() = 655340` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/9, where GetParam() = 655350` | PASS |
| `Imgcodecs_Gif_duration.imwriteanimation/10, where GetParam() = 655360` | PASS |
| `Imgcodecs/Exif.exif_orientation/0, where GetParam() = "readwrite/testExifOrientation_1.jpg"` | PASS |
| `Imgcodecs/Exif.exif_orientation/1, where GetParam() = "readwrite/testExifOrientation_2.jpg"` | PASS |
| `Imgcodecs/Exif.exif_orientation/2, where GetParam() = "readwrite/testExifOrientation_3.jpg"` | PASS |
| `Imgcodecs/Exif.exif_orientation/3, where GetParam() = "readwrite/testExifOrientation_4.jpg"` | PASS |
| `Imgcodecs/Exif.exif_orientation/4, where GetParam() = "readwrite/testExifOrientation_5.jpg"` | PASS |
| `Imgcodecs/Exif.exif_orientation/5, where GetParam() = "readwrite/testExifOrientation_6.jpg"` | PASS |
| `Imgcodecs/Exif.exif_orientation/6, where GetParam() = "readwrite/testExifOrientation_7.jpg"` | PASS |
| `Imgcodecs/Exif.exif_orientation/7, where GetParam() = "readwrite/testExifOrientation_8.jpg"` | PASS |
| `Imgcodecs/Exif.exif_orientation/8, where GetParam() = "readwrite/testExifOrientation_1.png"` | PASS |
| `Imgcodecs/Exif.exif_orientation/9, where GetParam() = "readwrite/testExifOrientation_2.png"` | PASS |
| `Imgcodecs/Exif.exif_orientation/10, where GetParam() = "readwrite/testExifOrientation_3.png"` | PASS |
| `Imgcodecs/Exif.exif_orientation/11, where GetParam() = "readwrite/testExifOrientation_4.png"` | PASS |
| `Imgcodecs/Exif.exif_orientation/12, where GetParam() = "readwrite/testExifOrientation_5.png"` | PASS |
| `Imgcodecs/Exif.exif_orientation/13, where GetParam() = "readwrite/testExifOrientation_6.png"` | PASS |
| `Imgcodecs/Exif.exif_orientation/14, where GetParam() = "readwrite/testExifOrientation_7.png"` | PASS |
| `Imgcodecs/Exif.exif_orientation/15, where GetParam() = "readwrite/testExifOrientation_8.png"` | PASS |
| `Imgcodecs/Exif.exif_orientation/16, where GetParam() = "readwrite/testExifOrientation_1.webp"` | PASS |
| `Imgcodecs/Exif.exif_orientation/17, where GetParam() = "readwrite/testExifOrientation_2.webp"` | PASS |
| `Imgcodecs/Exif.exif_orientation/18, where GetParam() = "readwrite/testExifOrientation_3.webp"` | PASS |
| `Imgcodecs/Exif.exif_orientation/19, where GetParam() = "readwrite/testExifOrientation_4.webp"` | PASS |
| `Imgcodecs/Exif.exif_orientation/20, where GetParam() = "readwrite/testExifOrientation_5.webp"` | PASS |
| `Imgcodecs/Exif.exif_orientation/21, where GetParam() = "readwrite/testExifOrientation_6.webp"` | PASS |
| `Imgcodecs/Exif.exif_orientation/22, where GetParam() = "readwrite/testExifOrientation_7.webp"` | PASS |
| `Imgcodecs/Exif.exif_orientation/23, where GetParam() = "readwrite/testExifOrientation_8.webp"` | PASS |
| `Imgcodecs/ReadExif_Sanity.Check/0, where GetParam() = ("readwrite/testExifOrientation_3.jpg", 916, "Photoshop", 120, 3597, 940)` | PASS |
| `Imgcodecs/ReadExif_Sanity.Check/1, where GetParam() = ("readwrite/testExifOrientation_5.png", 112, "ExifTool", 102, 505, 0)` | PASS |
| `Imgcodecs_ImageCollection.animations/0, where GetParam() = ".gif"` | PASS |
| `Imgcodecs_ImageCollection.animations/1, where GetParam() = ".png"` | PASS |
| `Imgcodecs_ImageCollection.animations/2, where GetParam() = ".tiff"` | PASS |
| `Imgcodecs_ImageCollection.animations/3, where GetParam() = ".webp"` | PASS |
