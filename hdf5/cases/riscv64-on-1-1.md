# h5_api_test · 1–950

[Back to the test item](../riscv64-commands-and-output.md#on-1)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/bin/h5_api_test
```

898 passed, 52 skipped.

| Case | Result |
|---|---|
| <code>Testing H5Fcreate</code> | PASS |
| <code>Testing H5Fcreate with invalid file name</code> | PASS |
| <code>Testing H5Fcreate with invalid flags</code> | PASS |
| <code>Testing H5Fcreate with invalid FCPL</code> | PASS |
| <code>Testing H5Fcreate with H5F_ACC_EXCL/H5F_ACC_TRUNC flag</code> | PASS |
| <code>Testing H5Fopen in read-only mode</code> | PASS |
| <code>Testing H5Fopen in read-write mode</code> | PASS |
| <code>Testing H5Fopen with invalid file name</code> | PASS |
| <code>Testing H5Fopen with invalid flags</code> | PASS |
| <code>Testing for invalid opening of a non-existent file</code> | PASS |
| <code>Testing overlapping file opens</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing invalid creation of group in read-only file</code> | PASS |
| <code>Testing invalid creation of dataset in read-only file</code> | PASS |
| <code>Testing invalid creation of attribute in read-only file</code> | PASS |
| <code>Testing invalid creation of committed datatype in read-only file</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing re-open of a file with H5Freopen</code> | PASS |
| <code>Testing H5Fclose with an invalid ID</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing file flushing at local scope</code> | PASS |
| <code>Testing file flushing at global scope</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Fis_accessible on existing file</code> | PASS |
| <code>Testing H5Fis_accessible on non-existing file</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Fget_create_plist</code> | PASS |
| <code>Testing H5Fget_access_plist</code> | PASS |
| <code>Testing H5Fget_create_plist after re-opening file</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Fget_intent on newly-created file</code> | PASS |
| <code>Testing H5Fget_intent for file opened read-only</code> | PASS |
| <code>Testing H5Fget_intent for file opened read-write</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Fget_obj_count for files</code> | PASS |
| <code>Testing H5Fget_obj_count for groups in single file</code> | PASS |
| <code>Testing H5Fget_obj_count for groups</code> | PASS |
| <code>Testing H5Fget_obj_count for datatypes</code> | PASS |
| <code>Testing H5Fget_obj_count for attributes</code> | PASS |
| <code>Testing H5Fget_obj_count for datasets</code> | PASS |
| <code>Testing H5Fget_obj_count for all object types in single file</code> | PASS |
| <code>Testing H5Fget_obj_count for all object types</code> | PASS |
| <code>Testing H5Fget_obj_ids for a singular group</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing file mounting/unmounting</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Fget_name using file ID</code> | PASS |
| <code>Testing H5Fget_name using non-root group ID</code> | PASS |
| <code>Testing H5Fget_name using dataset ID</code> | PASS |
| <code>Testing H5Fget_name using attribute ID</code> | PASS |
| <code>Testing H5Fget_name using committed datatype ID</code> | PASS |
| <code>Testing invalid H5Fget_name using dataspace ID</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing creation of group under the root group</code> | PASS |
| <code>Testing creation of group under existing group using a relative path</code> | PASS |
| <code>Testing H5Gcreate many groups</code> | PASS |
| <code>Testing H5Gcreate groups of great depths</code> | PASS |
| <code>Testing H5Gcreate group with intermediate group creation</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Gcreate with an invalid loc_id</code> | PASS |
| <code>Testing H5Gcreate with an invalid group name</code> | PASS |
| <code>Testing H5Gcreate with an invalid LCPL</code> | PASS |
| <code>Testing H5Gcreate with an invalid GCPL</code> | PASS |
| <code>Testing H5Gcreate with an invalid GAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing creation of anonymous group</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Gcreate_anon with an invalid loc_id</code> | PASS |
| <code>Testing H5Gcreate_anon with an invalid GCPL</code> | PASS |
| <code>Testing H5Gcreate_anon with an invalid GAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing for invalid opening of a nonexistent group</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Gopen with an invalid loc_id</code> | PASS |
| <code>Testing H5Gopen with an invalid group name</code> | PASS |
| <code>Testing H5Gopen with an invalid GAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Gclose with an invalid group ID</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Gget_create_plist</code> | PASS |
| <code>Testing H5Gget_create_plist after re-opening a group</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing retrieval of group info with H5Gget_info</code> | PASS |
| <code>Testing retrieval of group info with H5Gget_info_by_name</code> | PASS |
| <code>Testing H5Gget_info_by_idx by creation order in increasing order</code> | PASS |
| <code>Testing H5Gget_info_by_idx by creation order in decreasing order</code> | PASS |
| <code>Testing H5Gget_info_by_idx by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Gget_info_by_idx by alphabetical order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Gget_info with an invalid loc_id</code> | PASS |
| <code>Testing H5Gget_info with an invalid group info pointer</code> | PASS |
| <code>Testing H5Gget_info_by_name with an invalid loc_id</code> | PASS |
| <code>Testing H5Gget_info_by_name with an invalid group name</code> | PASS |
| <code>Testing H5Gget_info_by_name with an invalid group info pointer</code> | PASS |
| <code>Testing H5Gget_info_by_name with an invalid LAPL</code> | PASS |
| <code>Testing H5Gget_info_by_idx with an invalid loc_id</code> | PASS |
| <code>Testing H5Gget_info_by_idx with an invalid group name</code> | PASS |
| <code>Testing H5Gget_info_by_idx with an invalid index type</code> | PASS |
| <code>Testing H5Gget_info_by_idx with an invalid iteration order</code> | PASS |
| <code>Testing H5Gget_info_by_idx with an invalid group info pointer</code> | PASS |
| <code>Testing H5Gget_info_by_idx with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Gflush</code> | PASS |
| <code>Testing H5Gflush with invalid parameters</code> | PASS |
| <code>Testing H5Grefresh</code> | PASS |
| <code>Testing H5Grefresh with invalid parameters</code> | PASS |
| <code>Testing dataset creation under root group</code> | PASS |
| <code>Testing dataset creation under an existing group</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dcreate with an invalid loc_id</code> | PASS |
| <code>Testing H5Dcreate with an invalid dataset name</code> | PASS |
| <code>Testing H5Dcreate with an invalid datatype</code> | PASS |
| <code>Testing H5Dcreate with an invalid dataspace</code> | PASS |
| <code>Testing H5Dcreate with an invalid LCPL</code> | PASS |
| <code>Testing H5Dcreate with an invalid DCPL</code> | PASS |
| <code>Testing H5Dcreate with an invalid DAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing anonymous dataset creation</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dcreate_anon with an invalid loc_id</code> | PASS |
| <code>Testing H5Dcreate_anon with an invalid dataset datatype</code> | PASS |
| <code>Testing H5Dcreate_anon with an invalid dataset dataspace</code> | PASS |
| <code>Testing H5Dcreate_anon with an invalid DCPL</code> | PASS |
| <code>Testing H5Dcreate_anon with an invalid DAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing dataset creation with a NULL dataspace</code> | PASS |
| <code>Testing dataset creation with a SCALAR dataspace</code> | PASS |
| <code>Testing creation of 0-sized dataset</code> | PASS |
| <code>Testing dataset creation with random dimension sizes</code> | PASS |
| <code>Testing dataset creation with predefined datatypes</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing creation of fixed-size string dataset</code> | PASS |
| <code>Testing creation of variable-length string dataset</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing dataset creation with compound datatypes</code> | PASS |
| <code>Testing dataset creation with enum types</code> | PASS |
| <code>Testing dataset creation with array types</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing dataset storage space allocation time property</code> | PASS |
| <code>Testing attribute creation order property for DCPL</code> | PASS |
| <code>Testing attribute phase change property for DCPL</code> | PASS |
| <code>Testing dataset fill time property</code> | PASS |
| <code>Testing fill values</code> | PASS |
| <code>Testing dataset filters</code> | PASS |
| <code>Testing user-defined dataset filters</code> | PASS |
| <code>Testing dataset storage layouts</code> | PASS |
| <code>Testing object time tracking property for DCPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing creating many datasets</code> | PASS |
| <code>Testing H5Dopen</code> | SKIP |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dopen with an invalid loc_id</code> | PASS |
| <code>Testing H5Dopen with an invalid dataset name</code> | PASS |
| <code>Testing H5Dopen with an invalid DAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Dclose with an invalid dataset ID</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dget_type</code> | PASS |
| <code>Testing H5Dget_space</code> | PASS |
| <code>Testing H5Dget_type after re-opening a dataset</code> | PASS |
| <code>Testing H5Dget_space after re-opening a dataset</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dget_type with an invalid dset_id</code> | PASS |
| <code>Testing H5Dget_space with an invalid dset_id</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Dget_space_status</code> | SKIP |
| <code>Testing H5Dget_space_status with invalid parameters</code> | SKIP |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dget_create_plist</code> | PASS |
| <code>Testing H5Dget_access_plist</code> | PASS |
| <code>Testing H5Dget_create_plist after re-opening a dataset</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Dget_storage_size</code> | SKIP |
| <code>Testing H5Dget_storage_size with invalid parameters</code> | SKIP |
| <code>Testing H5Dget_chunk_storage_size</code> | SKIP |
| <code>Testing H5Dget_chunk_storage_size with invalid parameters</code> | SKIP |
| <code>Testing H5Dget_offset</code> | SKIP |
| <code>Testing H5Dget_offset with invalid parameters</code> | SKIP |
| <code>Testing small read from dataset with H5S_ALL</code> | PASS |
| <code>Testing small read from dataset with a hyperslab selection</code> | PASS |
| <code>Testing small read from dataset with a point selection</code> | PASS |
| <code>Testing small multi read from datasets with H5S_ALL</code> | PASS |
| <code>Testing small multi read from datasets with a hyperslab selection</code> | PASS |
| <code>Testing small multi read from datasets with point selections</code> | PASS |
| <code>Testing point selection I/O with all selection in memory and points in file</code> | PASS |
| <code>Testing point selection I/O with points in memory and file (same shape)</code> | PASS |
| <code>Testing point selection I/O with points in memory and file (different shape)</code> | PASS |
| <code>Testing point selection I/O with hyperslab in memory and points in file</code> | PASS |
| <code>Testing point selection I/O with points in memory and hyperslab in file</code> | PASS |
| <code>Testing point selection I/O with all selection in memory and points in file with chunking</code> | PASS |
| <code>Testing point selection I/O with points in memory and file (same shape) with chunking</code> | PASS |
| <code>Testing point selection I/O with points in memory and file (different shape) with chunking</code> | PASS |
| <code>Testing point selection I/O with hyperslab in memory and points in file with chunking</code> | PASS |
| <code>Testing point selection I/O with points in memory and hyperslab in file with chunking</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dread with an invalid dataset ID</code> | PASS |
| <code>Testing H5Dread with an invalid memory datatype</code> | PASS |
| <code>Testing H5Dread with an invalid memory dataspace</code> | PASS |
| <code>Testing H5Dread with an invalid file dataspace</code> | PASS |
| <code>Testing H5Dread with an invalid DXPL</code> | PASS |
| <code>Testing H5Dread with an invalid data buffer</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing ASCII character set</code> | PASS |
| <code>Testing UTF-8 character set</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing small write to dataset with H5S_ALL</code> | PASS |
| <code>Testing small write to dataset with a hyperslab selection</code> | PASS |
| <code>Testing small write to dataset with a point selection</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dwrite using H5S_ALL then H5Dread</code> | PASS |
| <code>Testing H5Dwrite using hyperslab selection then H5Dread</code> | PASS |
| <code>Testing H5Dwrite using point selection then H5Dread</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing small multi write to datasets with H5S_ALL</code> | PASS |
| <code>Testing small multi write to datasets with hyperslab selections</code> | PASS |
| <code>Testing small multi write to datasets with point selections</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dwrite_multi using H5S_ALL then H5Dread_multi</code> | PASS |
| <code>Testing H5Dwrite_multi using hyperslab selection then H5Dread_multi</code> | PASS |
| <code>Testing H5Dwrite_multi using point selection then H5Dread_multi</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dwrite with an invalid dataset ID</code> | PASS |
| <code>Testing H5Dwrite with an invalid memory datatype</code> | PASS |
| <code>Testing H5Dwrite with an invalid memory dataspace</code> | PASS |
| <code>Testing H5Dwrite with an invalid file dataspace</code> | PASS |
| <code>Testing H5Dwrite with an invalid DXPL</code> | PASS |
| <code>Testing H5Dwrite with an invalid data buffer</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dwrite then H5Dread with H5S_ALL selection</code> | PASS |
| <code>Testing H5Dwrite using hyperslab selection then H5Dread</code> | PASS |
| <code>Testing H5Dwrite using point selection then H5Dread</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing write then read int from real dataset with H5S_ALL selection</code> | PASS |
| <code>Testing write then read int from real dataset with hyperslab selection</code> | PASS |
| <code>Testing write then read int from real dataset with point selection</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dwrite then H5Dread with all compound members</code> | PASS |
| <code>Testing H5Dread with compound member a</code> | PASS |
| <code>Testing H5Dwrite with compound member b then H5Dread with all compound members</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing write and read entire dataspace with integer sequence</code> | PASS |
| <code>Testing write and read entire dataspace with float sequence</code> | PASS |
| <code>Testing write and read entire dataspace with string sequence</code> | PASS |
| <code>Testing write with point selection</code> | PASS |
| <code>Testing write with hyperslab selection</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Dset_extent on chunked dataset with unlimited dimensions</code> | PASS |
| <code>Testing H5Dset_extent on chunked dataset with fixed dimensions</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dset_extent for data expansion</code> | PASS |
| <code>Testing H5Dset_extent for data shrinking</code> | PASS |
| <code>Testing H5Dset_extent for data back to the original size</code> | PASS |
| <code>Testing H5Dset_extent for data shrink to zero size</code> | PASS |
| <code>Testing H5Dset_extent for data expansion back to the original again</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Dset_extent on double dataset handles</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Dset_extent with an invalid dataset layout (compact)</code> | PASS |
| <code>Testing H5Dset_extent with an invalid dataset layout (contiguous)</code> | PASS |
| <code>Testing H5Dset_extent with an invalid dataset ID</code> | PASS |
| <code>Testing H5Dset_extent with NULL dimension pointer</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Dflush</code> | SKIP |
| <code>Testing H5Dflush with invalid parameters</code> | SKIP |
| <code>Testing H5Drefresh</code> | SKIP |
| <code>Testing H5Drefresh with invalid parameters</code> | SKIP |
| <code>Testing creation of dataset with single chunk</code> | PASS |
| <code>Testing write to dataset with single chunk</code> | PASS |
| <code>Testing creation of dataset with multiple chunks</code> | PASS |
| <code>Testing write to dataset with multiple chunks using same shaped dataspaces</code> | PASS |
| <code>Testing write to dataset with multiple chunks using differently shaped dataspaces</code> | PASS |
| <code>Testing several overwrites to dataset with multiple chunks using same shaped dataspaces</code> | PASS |
| <code>Testing several overwrites to dataset with multiple chunks using differently shaped dataspaces</code> | PASS |
| <code>Testing reading a partial chunk using H5S_ALL for file dataspace</code> | PASS |
| <code>Testing reading a partial chunk using a hyperslab selection in file dataspace</code> | PASS |
| <code>Testing reading a partial chunk using a point selection in file dataspace</code> | SKIP |
| <code>Testing H5Dvlen_get_buf_size</code> | PASS |
| <code>Testing creation of a committed datatype</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Tcommit2 with an invalid loc_id</code> | PASS |
| <code>Testing H5Tcommit2 with an invalid datatype name</code> | PASS |
| <code>Testing H5Tcommit2 with an invalid datatype ID</code> | PASS |
| <code>Testing H5Tcommit2 with an invalid LCPL</code> | PASS |
| <code>Testing H5Tcommit2 with an invalid TCPL</code> | PASS |
| <code>Testing H5Tcommit2 with an invalid TAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing creation of anonymous committed datatype</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Tcommit_anon with an invalid loc_id</code> | PASS |
| <code>Testing H5Tcommit_anon with an invalid datatype ID</code> | PASS |
| <code>Testing H5Tcommit_anon with an invalid TCPL</code> | PASS |
| <code>Testing H5Tcommit_anon with an invalid TAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing inability to re-commit a committed datatype</code> | PASS |
| <code>Testing H5Topen2</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Topen2 with an invalid location ID</code> | PASS |
| <code>Testing H5Topen2 with an invalid datatype name</code> | PASS |
| <code>Testing H5Topen2 with an invalid TAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing re-open of compound datatype</code> | PASS |
| <code>Testing re-open of enum datatype</code> | PASS |
| <code>Testing reopen of a variable-length datatype</code> | PASS |
| <code>Testing reopen of an opaque datatype</code> | PASS |
| <code>Testing reopen of an array datatype</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Tclose with an invalid committed datatype ID</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Tget_create_plist</code> | PASS |
| <code>Testing H5Tget_create_plist after re-opening committed datatype</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing dataset creation with a committed datatype</code> | PASS |
| <code>Testing attribute creation with a committed datatype</code> | PASS |
| <code>Testing committed datatype deletion</code> | PASS |
| <code>Testing resurrecting datatype after deletion</code> | PASS |
| <code>Testing H5Tflush</code> | SKIP |
| <code>Testing H5Tflush with invalid parameters</code> | SKIP |
| <code>Testing H5Trefresh</code> | SKIP |
| <code>Testing H5Trefresh with invalid parameters</code> | SKIP |
| <code>Testing inability to modify a committed datatype</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Acreate on the root group</code> | PASS |
| <code>Testing H5Acreate_by_name on the root group</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Acreate on a dataset</code> | PASS |
| <code>Testing H5Acreate_by_name on a dataset</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Acreate on a committed datatype</code> | PASS |
| <code>Testing H5Acreate_by_name on a committed datatype</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing attribute creation with a NULL dataspace</code> | PASS |
| <code>Testing attribute creation with a SCALAR dataspace</code> | PASS |
| <code>Testing attribute creation with a space in attribute's name</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Acreate with invalid loc_id</code> | PASS |
| <code>Testing H5Acreate with invalid attribute name</code> | PASS |
| <code>Testing H5Acreate with an invalid datatype</code> | PASS |
| <code>Testing H5Acreate with an invalid dataspace</code> | PASS |
| <code>Testing H5Acreate with an invalid ACPL</code> | PASS |
| <code>Testing H5Acreate with an invalid AAPL</code> | PASS |
| <code>Testing H5Acreate_by_name with an invalid loc_id</code> | PASS |
| <code>Testing H5Acreate_by_name with invalid object name</code> | PASS |
| <code>Testing H5Acreate_by_name with invalid attribute name</code> | PASS |
| <code>Testing H5Acreate_by_name with invalid datatype</code> | PASS |
| <code>Testing H5Acreate_by_name with invalid dataspace</code> | PASS |
| <code>Testing H5Acreate_by_name with invalid ACPL</code> | PASS |
| <code>Testing H5Acreate_by_name with invalid AAPL</code> | PASS |
| <code>Testing H5Acreate_by_name with invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aopen</code> | PASS |
| <code>Testing H5Aopen_by_name</code> | PASS |
| <code>Testing H5Aopen_by_idx by creation order in increasing order</code> | PASS |
| <code>Testing H5Aopen_by_idx by creation order in decreasing order</code> | PASS |
| <code>Testing H5Aopen_by_idx by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Aopen_by_idx by alphabetical order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aopen with an invalid loc_id</code> | PASS |
| <code>Testing H5Aopen with an invalid attribute name</code> | PASS |
| <code>Testing H5Aopen with an invalid AAPL</code> | PASS |
| <code>Testing H5Aopen_by_name with an invalid loc_id</code> | PASS |
| <code>Testing H5Aopen_by_name with an invalid object name</code> | PASS |
| <code>Testing H5Aopen_by_name with an invalid attribute name</code> | PASS |
| <code>Testing H5Aopen_by_name with an invalid AAPL</code> | PASS |
| <code>Testing H5Aopen_by_name with an invalid LAPL</code> | PASS |
| <code>Testing H5Aopen_by_idx with an invalid loc_id</code> | PASS |
| <code>Testing H5Aopen_by_idx with an invalid object name</code> | PASS |
| <code>Testing H5Aopen_by_idx with an invalid index type</code> | PASS |
| <code>Testing H5Aopen_by_idx with an invalid iteration order</code> | PASS |
| <code>Testing H5Aopen_by_idx with an invalid AAPL</code> | PASS |
| <code>Testing H5Aopen_by_idx with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Awrite</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Awrite with an invalid attr_id</code> | PASS |
| <code>Testing H5Awrite with an invalid datatype</code> | PASS |
| <code>Testing H5Awrite with an invalid data buffer</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Aread</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aread with an invalid attr_id</code> | PASS |
| <code>Testing H5Aread with an invalid datatype</code> | PASS |
| <code>Testing H5Aread with an invalid read buffer</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing reading an empty attribute</code> | PASS |
| <code>Testing H5Aclose with an invalid attribute ID</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aget_type</code> | PASS |
| <code>Testing H5Aget_space</code> | PASS |
| <code>Testing H5Aget_type after re-opening an attribute</code> | PASS |
| <code>Testing H5Aget_space after re-opening an attribute</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aget_type with an invalid attr_id</code> | PASS |
| <code>Testing H5Aget_space with an invalid attr_id</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aget_create_plist</code> | PASS |
| <code>Testing H5Aget_create_plist after re-opening an attribute</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aget_name</code> | PASS |
| <code>Testing H5Aget_name_by_idx by creation order in increasing order</code> | PASS |
| <code>Testing H5Aget_name_by_idx by creation order in decreasing order</code> | PASS |
| <code>Testing H5Aget_name_by_idx by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Aget_name_by_idx by alphabetical order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aget_name with an invalid attr_id</code> | PASS |
| <code>Testing H5Aget_name with an invalid name buffer</code> | PASS |
| <code>Testing H5Aget_name_by_idx with an invalid loc_id</code> | PASS |
| <code>Testing H5Aget_name_by_idx with an invalid object name</code> | PASS |
| <code>Testing H5Aget_name_by_idx with an invalid index type</code> | PASS |
| <code>Testing H5Aget_name_by_idx with an invalid iteration order</code> | PASS |
| <code>Testing H5Aget_name_by_idx with an invalid name buffer</code> | PASS |
| <code>Testing H5Aget_name_by_idx with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Aget_storage_size</code> | SKIP |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aget_info</code> | PASS |
| <code>Testing H5Aget_info_by_name</code> | PASS |
| <code>Testing H5Aget_info_by_idx by creation order in increasing order</code> | PASS |
| <code>Testing H5Aget_info_by_idx by creation order in decreasing order</code> | PASS |
| <code>Testing H5Aget_info_by_idx by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Aget_info_by_idx by alphabetical order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aget_info with an invalid attr_id</code> | PASS |
| <code>Testing H5Aget_info with an invalid attribute info pointer</code> | PASS |
| <code>Testing H5Aget_info_by_name with an invalid loc_id</code> | PASS |
| <code>Testing H5Aget_info_by_name with an invalid object name</code> | PASS |
| <code>Testing H5Aget_info_by_name with an invalid attribute name</code> | PASS |
| <code>Testing H5Aget_info_by_name with an invalid attribute info pointer</code> | PASS |
| <code>Testing H5Aget_info_by_name with an invalid LAPL</code> | PASS |
| <code>Testing H5Aget_info_by_idx with an invalid loc_id</code> | PASS |
| <code>Testing H5Aget_info_by_idx with an invalid object name</code> | PASS |
| <code>Testing H5Aget_info_by_idx with an invalid index type</code> | PASS |
| <code>Testing H5Aget_info_by_idx with an invalid iteration order</code> | PASS |
| <code>Testing H5Aget_info_by_idx with an invalid attribute info pointer</code> | PASS |
| <code>Testing H5Aget_info_by_idx with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Arename</code> | PASS |
| <code>Testing H5Arename_by_name</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Arename with an invalid loc_id</code> | PASS |
| <code>Testing H5Arename with an invalid old attribute name</code> | PASS |
| <code>Testing H5Arename with an invalid new attribute name</code> | PASS |
| <code>Testing H5Arename_by_name with an invalid loc_id</code> | PASS |
| <code>Testing H5Arename_by_name with an invalid object name</code> | PASS |
| <code>Testing H5Arename_by_name with an invalid old attribute name</code> | PASS |
| <code>Testing H5Arename_by_name with an invalid new attribute name</code> | PASS |
| <code>Testing H5Arename_by_name with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aiterate by attribute name in increasing order</code> | PASS |
| <code>Testing H5Aiterate by attribute name in decreasing order</code> | PASS |
| <code>Testing H5Aiterate by creation order in increasing order</code> | PASS |
| <code>Testing H5Aiterate by creation order in decreasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by attribute name in increasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by attribute name in decreasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by creation order in increasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aiterate by attribute name in increasing order</code> | PASS |
| <code>Testing H5Aiterate by attribute name in decreasing order</code> | PASS |
| <code>Testing H5Aiterate by creation order in increasing order</code> | PASS |
| <code>Testing H5Aiterate by creation order in decreasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by attribute name in increasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by attribute name in decreasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by creation order in increasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aiterate by attribute name in increasing order</code> | PASS |
| <code>Testing H5Aiterate by attribute name in decreasing order</code> | PASS |
| <code>Testing H5Aiterate by creation order in increasing order</code> | PASS |
| <code>Testing H5Aiterate by creation order in decreasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by attribute name in increasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by attribute name in decreasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by creation order in increasing order</code> | PASS |
| <code>Testing H5Aiterate_by_name by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing attribute iteration index saving capability</code> | SKIP |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aiterate with an invalid loc_id</code> | PASS |
| <code>Testing H5Aiterate with an invalid index type</code> | PASS |
| <code>Testing H5Aiterate with an invalid index ordering</code> | PASS |
| <code>Testing H5Aiterate_by_name with an invalid loc_id</code> | PASS |
| <code>Testing H5Aiterate_by_name with an invalid object name</code> | PASS |
| <code>Testing H5Aiterate_by_name with an invalid index type</code> | PASS |
| <code>Testing H5Aiterate_by_name with an invalid index ordering</code> | PASS |
| <code>Testing H5Aiterate_by_name with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aiterate (native order)</code> | PASS |
| <code>Testing H5Aiterate (increasing order)</code> | PASS |
| <code>Testing H5Aiterate (decreasing order)</code> | PASS |
| <code>Testing H5Aiterate_by_name (native order)</code> | PASS |
| <code>Testing H5Aiterate_by_name (increasing order)</code> | PASS |
| <code>Testing H5Aiterate_by_name (decreasing order)</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Awrite then H5Aread with all compound members</code> | PASS |
| <code>Testing H5Aread with compound member a</code> | PASS |
| <code>Testing H5Awrite with compound member b then H5Aread with all compound members</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing ASCII character set</code> | PASS |
| <code>Testing UTF-8 character set</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Adelete</code> | PASS |
| <code>Testing H5Adelete_by_name</code> | PASS |
| <code>Testing H5Adelete_by_idx by creation order in increasing order</code> | PASS |
| <code>Testing H5Adelete_by_idx by creation order in decreasing order</code> | PASS |
| <code>Testing H5Adelete_by_idx by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Adelete_by_idx by alphabetical order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Adelete with an invalid loc_id</code> | PASS |
| <code>Testing H5Adelete with an invalid attribute name</code> | PASS |
| <code>Testing H5Adelete_by_name with an invalid loc_id</code> | PASS |
| <code>Testing H5Adelete_by_name with an invalid object name</code> | PASS |
| <code>Testing H5Adelete_by_name with an invalid attribute name</code> | PASS |
| <code>Testing H5Adelete_by_name with an invalid LAPL</code> | PASS |
| <code>Testing H5Adelete_by_idx with an invalid loc_id</code> | PASS |
| <code>Testing H5Adelete_by_idx with an invalid object name</code> | PASS |
| <code>Testing H5Adelete_by_idx with an invalid index type</code> | PASS |
| <code>Testing H5Adelete_by_idx with an invalid index ordering</code> | PASS |
| <code>Testing H5Adelete_by_idx with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aexists</code> | PASS |
| <code>Testing H5Aexists_by_name</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Aexists with an invalid loc_id</code> | PASS |
| <code>Testing H5Aexists with invalid attribute name</code> | PASS |
| <code>Testing H5Aexists_by_name with an invalid loc_id</code> | PASS |
| <code>Testing H5Aexists_by_name with invalid object name</code> | PASS |
| <code>Testing H5Aexists_by_name with invalid attribute name</code> | PASS |
| <code>Testing H5Aexists_by_name with an invalid link access property list</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing duplicated IDs for an attribute</code> | PASS |
| <code>Testing creating many attributes</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Oget_info</code> | PASS |
| <code>Testing H5Oget_info_by_name</code> | PASS |
| <code>Testing H5Oget_info_by_idx</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing shared datatype for attributes</code> | PASS |
| <code>Testing hard link creation</code> | PASS |
| <code>Testing hard link creation with a long name</code> | PASS |
| <code>Testing hard link creation of many links</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing usage of H5L_SAME_LOC for first parameter of H5Lcreate_hard</code> | PASS |
| <code>Testing usage of H5L_SAME_LOC for third parameter of H5Lcreate_hard</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lcreate_hard with an invalid cur_loc_id</code> | PASS |
| <code>Testing H5Lcreate_hard with an invalid cur_name</code> | PASS |
| <code>Testing H5Lcreate_hard with an invalid new_loc_id</code> | PASS |
| <code>Testing H5Lcreate_hard with an invalid new_name</code> | PASS |
| <code>Testing H5Lcreate_hard with an invalid LCPL</code> | PASS |
| <code>Testing H5Lcreate_hard with an invalid LAPL</code> | PASS |
| <code>Testing H5Lcreate_hard with the invalid same location</code> | PASS |
| <code>Testing H5Lcreate_hard across files</code> | PASS |
| <code>Testing invalid link existence after previous invalid H5Lcreate_hard calls</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing soft link creation to existing object by relative path</code> | PASS |
| <code>Testing soft link creation to existing object by absolute path</code> | PASS |
| <code>Testing dangling soft link creation to object by relative path</code> | PASS |
| <code>Testing dangling soft link creation to object by absolute path</code> | PASS |
| <code>Testing soft link creation with a long name</code> | PASS |
| <code>Testing soft link creation of many links</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lcreate_soft with an invalid link target</code> | PASS |
| <code>Testing H5Lcreate_soft with an invalid link_loc_id</code> | PASS |
| <code>Testing H5Lcreate_soft with an invalid link name</code> | PASS |
| <code>Testing H5Lcreate_soft with an invalid LCPL</code> | PASS |
| <code>Testing H5Lcreate_soft with an invalid LAPL</code> | PASS |
| <code>Testing invalid link existence after previous invalid H5Lcreate_soft calls</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing external link creation to existing object</code> | PASS |
| <code>Testing dangling external link creation</code> | PASS |
| <code>Testing Create the first external file to be pointed to</code> | PASS |
| <code>Testing Create the second external file to be pointed to</code> | PASS |
| <code>Testing Create the third external file to be pointed to</code> | PASS |
| <code>Testing Open the file and create the final external link</code> | PASS |
| <code>Testing Check the group being created through the external link</code> | PASS |
| <code>Testing Create the first external file</code> | PASS |
| <code>Testing Create the second external file</code> | PASS |
| <code>Testing Open the first file to verify the object being pointed to</code> | PASS |
| <code>Testing Open the first file to verify the object being created</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lcreate_external with an invalid file name</code> | PASS |
| <code>Testing H5Lcreate_external with an invalid external object name</code> | PASS |
| <code>Testing H5Lcreate_external with an invalid link_loc_id</code> | PASS |
| <code>Testing H5Lcreate_external with an invalid link name</code> | PASS |
| <code>Testing H5Lcreate_external with an invalid LCPL</code> | PASS |
| <code>Testing H5Lcreate_external with an invalid LAPL</code> | PASS |
| <code>Testing invalid link existence after previous invalid H5Lcreate_external calls</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing user-defined link creation</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lcreate_ud with an invalid link location ID</code> | PASS |
| <code>Testing H5Lcreate_ud with an invalid link name</code> | PASS |
| <code>Testing H5Lcreate_ud with an invalid link type</code> | PASS |
| <code>Testing H5Lcreate_ud with an invalid udata pointer</code> | PASS |
| <code>Testing H5Lcreate_ud with an invalid LCPL</code> | PASS |
| <code>Testing H5Lcreate_ud with an invalid LAPL</code> | PASS |
| <code>Testing invalid link existence after previous invalid H5Lcreate_ud calls</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Ldelete on hard link</code> | PASS |
| <code>Testing H5Ldelete on nested hard link</code> | PASS |
| <code>Testing H5Ldelete on soft link</code> | PASS |
| <code>Testing H5Ldelete on external link</code> | PASS |
| <code>Testing H5Ldelete on user-defined link</code> | SKIP |
| <code>Testing H5Ldelete_by_idx on hard link by creation order in increasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on hard link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on hard link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on hard link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on soft link by creation order in increasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on soft link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on soft link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on soft link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on external link by creation order in increasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on external link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on external link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on external link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Ldelete_by_idx on user-defined link by creation order in increasing order</code> | SKIP |
| <code>Testing H5Ldelete_by_idx on user-defined link by creation order in decreasing order</code> | SKIP |
| <code>Testing H5Ldelete_by_idx on user-defined link by alphabetical order in increasing order</code> | SKIP |
| <code>Testing H5Ldelete_by_idx on user-defined link by alphabetical order in decreasing order</code> | SKIP |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Ldelete from least-recently created link to most-recently created link</code> | PASS |
| <code>Testing H5Ldelete from most-recently created link to least-recently created link</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Ldelete with an invalid location ID</code> | PASS |
| <code>Testing H5Ldelete with an invalid link name</code> | PASS |
| <code>Testing H5Ldelete with an invalid LAPL</code> | PASS |
| <code>Testing H5Ldelete_by_idx with an invalid location ID</code> | PASS |
| <code>Testing H5Ldelete_by_idx with an invalid group name</code> | PASS |
| <code>Testing H5Ldelete_by_idx with an invalid index type</code> | PASS |
| <code>Testing H5Ldelete_by_idx with an invalid iteration ordering</code> | PASS |
| <code>Testing H5Ldelete_by_idx with an invalid LAPL</code> | PASS |
| <code>Testing valid link existence after previous invalid H5Ldelete(_by_idx) calls</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lcopy on hard link (copied link's properties not checked)</code> | PASS |
| <code>Testing H5Lcopy on hard link (copied link's properties checked)</code> | PASS |
| <code>Testing H5Lcopy on hard link using H5L_SAME_LOC</code> | PASS |
| <code>Testing H5Lcopy on soft link (copied link's properties not checked)</code> | PASS |
| <code>Testing H5Lcopy on soft link (copied link's properties checked)</code> | PASS |
| <code>Testing H5Lcopy on soft link using H5L_SAME_LOC</code> | PASS |
| <code>Testing H5Lcopy on external link (copied link's properties not checked)</code> | PASS |
| <code>Testing H5Lcopy on external link (copied link's properties checked)</code> | PASS |
| <code>Testing H5Lcopy on external link using H5L_SAME_LOC</code> | PASS |
| <code>Testing H5Lcopy on user-defined link (copied link's properties not checked)</code> | SKIP |
| <code>Testing H5Lcopy on user-defined link (copied link's properties checked)</code> | SKIP |
| <code>Testing H5Lcopy on user-defined link using H5L_SAME_LOC</code> | SKIP |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Lcopy adjusting creation order values for copied links</code> | SKIP |
| <code>Testing link copying across files</code> | SKIP |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lcopy with an invalid source location ID</code> | PASS |
| <code>Testing H5Lcopy with an invalid source name</code> | PASS |
| <code>Testing H5Lcopy with an invalid destination location ID</code> | PASS |
| <code>Testing H5Lcopy with an invalid destination name</code> | PASS |
| <code>Testing H5Lcopy with an invalid LCPL</code> | PASS |
| <code>Testing H5Lcopy with an invalid LAPL</code> | PASS |
| <code>Testing H5Lcopy with an invalid same location</code> | PASS |
| <code>Testing H5Lcopy invalid across files</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lmove on hard link (moved link's properties not checked)</code> | PASS |
| <code>Testing H5Lmove on hard link (moved link's properties checked)</code> | PASS |
| <code>Testing H5Lmove on hard link using H5L_SAME_LOC</code> | PASS |
| <code>Testing H5Lmove to rename hard link without moving it</code> | PASS |
| <code>Testing H5Lmove on soft link (moved link's properties not checked)</code> | PASS |
| <code>Testing H5Lmove on soft link (moved link's properties checked)</code> | PASS |
| <code>Testing H5Lmove on soft link using H5L_SAME_LOC</code> | PASS |
| <code>Testing H5Lmove to rename soft link without moving it</code> | PASS |
| <code>Testing H5Lmove on external link (moved link's properties not checked)</code> | PASS |
| <code>Testing H5Lmove on external link (moved link's properties checked)</code> | PASS |
| <code>Testing H5Lmove on external link using H5L_SAME_LOC</code> | PASS |
| <code>Testing H5Lmove to rename external link without moving it</code> | PASS |
| <code>Testing H5Lmove on user-defined link (moved link's properties not checked)</code> | SKIP |
| <code>Testing H5Lmove on user-defined link (moved link's properties checked)</code> | SKIP |
| <code>Testing H5Lmove on user-defined link using H5L_SAME_LOC</code> | SKIP |
| <code>Testing H5Lmove to rename user-defined link without moving it</code> | SKIP |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing H5Lmove adjusting creation order values for moved links</code> | PASS |
| <code>Testing link moving across files</code> | SKIP |
| <code>Testing H5Lmove of all links out of group resets group's maximum link creation order value</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lmove with an invalid source location ID</code> | PASS |
| <code>Testing H5Lmove with an invalid source name</code> | PASS |
| <code>Testing H5Lmove with an invalid destination location ID</code> | PASS |
| <code>Testing H5Lmove with an invalid destination name</code> | PASS |
| <code>Testing H5Lmove with an invalid LCPL</code> | PASS |
| <code>Testing H5Lmove with an invalid LAPL</code> | PASS |
| <code>Testing valid link existence in original group after previous invalid H5Lmove calls</code> | PASS |
| <code>Testing H5Lmove with an invalid same location</code> | PASS |
| <code>Testing H5Lmove into another file</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lget_val on soft link</code> | PASS |
| <code>Testing H5Lget_val on external link</code> | PASS |
| <code>Testing H5Lget_val on user-defined link</code> | SKIP |
| <code>Testing H5Lget_val_by_idx on soft link by creation order in increasing order</code> | PASS |
| <code>Testing H5Lget_val_by_idx on soft link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lget_val_by_idx on soft link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Lget_val_by_idx on soft link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Lget_val_by_idx on external link by creation order in increasing order</code> | PASS |
| <code>Testing H5Lget_val_by_idx on external link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lget_val_by_idx on external link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Lget_val_by_idx on external link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Lget_val_by_idx on user-defined link by creation order in increasing order</code> | SKIP |
| <code>Testing H5Lget_val_by_idx on user-defined link by creation order in decreasing order</code> | SKIP |
| <code>Testing H5Lget_val_by_idx on user-defined link by alphabetical order in increasing order</code> | SKIP |
| <code>Testing H5Lget_val_by_idx on user-defined link by alphabetical order in decreasing order</code> | SKIP |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lget_val with an invalid location ID</code> | PASS |
| <code>Testing H5Lget_val with an invalid link name</code> | PASS |
| <code>Testing H5Lget_val with an invalid LAPL</code> | PASS |
| <code>Testing H5Lget_val_by_idx with an invalid location ID</code> | PASS |
| <code>Testing H5Lget_val_by_idx with an invalid group name</code> | PASS |
| <code>Testing H5Lget_val_by_idx with an invalid index type</code> | PASS |
| <code>Testing H5Lget_val_by_idx with an invalid iteration ordering</code> | PASS |
| <code>Testing H5Lget_val_by_idx with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lget_info2 on hard link</code> | PASS |
| <code>Testing H5Lget_info2 on soft link</code> | PASS |
| <code>Testing H5Lget_info2 on external link</code> | PASS |
| <code>Testing H5Lget_info2 on user-defined link</code> | SKIP |
| <code>Testing H5Lget_info_by_idx2 on hard link by creation order in increasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on hard link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on hard link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on hard link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on soft link by creation order in increasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on soft link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on soft link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on soft link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on external link by creation order in increasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on external link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on external link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on external link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 on user-defined link by creation order in increasing order</code> | SKIP |
| <code>Testing H5Lget_info_by_idx2 on user-defined link by creation order in decreasing order</code> | SKIP |
| <code>Testing H5Lget_info_by_idx2 on user-defined link by alphabetical order in increasing order</code> | SKIP |
| <code>Testing H5Lget_info_by_idx2 on user-defined link by alphabetical order in decreasing order</code> | SKIP |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lget_info2 with an invalid location ID</code> | PASS |
| <code>Testing H5Lget_info2 with an invalid link name</code> | PASS |
| <code>Testing H5Lget_info2 with an invalid LAPL</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 with an invalid location ID</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 with an invalid group name</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 with an invalid index type</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 with an invalid iteration ordering</code> | PASS |
| <code>Testing H5Lget_info_by_idx2 with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lget_name_by_idx on hard link by creation order in increasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on hard link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on hard link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on hard link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on soft link by creation order in increasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on soft link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on soft link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on soft link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on external link by creation order in increasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on external link by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on external link by alphabetical order in increasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on external link by alphabetical order in decreasing order</code> | PASS |
| <code>Testing H5Lget_name_by_idx on user-defined link by creation order in increasing order</code> | SKIP |
| <code>Testing H5Lget_name_by_idx on user-defined link by creation order in decreasing order</code> | SKIP |
| <code>Testing H5Lget_name_by_idx on user-defined link by alphabetical order in increasing order</code> | SKIP |
| <code>Testing H5Lget_name_by_idx on user-defined link by alphabetical order in decreasing order</code> | SKIP |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lget_name_by_idx with an invalid location ID</code> | PASS |
| <code>Testing H5Lget_name_by_idx with an invalid group name</code> | PASS |
| <code>Testing H5Lget_name_by_idx with an invalid index type</code> | PASS |
| <code>Testing H5Lget_name_by_idx with an invalid iteration ordering</code> | PASS |
| <code>Testing H5Lget_name_by_idx with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Literate2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Literate2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Literate2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing link iteration (only user-defined links)</code> | SKIP |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Literate2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Literate2 index-saving capabilities in increasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Literate2 with an invalid group ID</code> | PASS |
| <code>Testing H5Literate2 with an invalid index type</code> | PASS |
| <code>Testing H5Literate2 with an invalid iteration ordering</code> | PASS |
| <code>Testing H5Literate_by_name2 with an invalid location ID</code> | PASS |
| <code>Testing H5Literate_by_name2 with an invalid group name</code> | PASS |
| <code>Testing H5Literate_by_name2 with an invalid index type</code> | PASS |
| <code>Testing H5Literate_by_name2 with an invalid iteration ordering</code> | PASS |
| <code>Testing H5Literate_by_name2 with an invalid LAPL</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Literate2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Literate_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lvisit2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lvisit2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lvisit2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing link visiting without cycles (only user-defined links)</code> | SKIP |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lvisit2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lvisit2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lvisit2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lvisit2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by creation order in decreasing order</code> | PASS |
| <code>Testing test cleanup</code> | PASS |
| <code>Testing link visiting with cycles (only user-defined links)</code> | SKIP |
| <code>Testing test setup</code> | PASS |
| <code>Testing H5Lvisit2 by link name in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by link name in decreasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in increasing order</code> | PASS |
| <code>Testing H5Lvisit2 by creation order in decreasing order</code> | PASS |
| <code>Testing H5Lvisit_by_name2 by link name in increasing order</code> | PASS |
