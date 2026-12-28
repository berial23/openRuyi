# hdf5 · riscv64 · Record some test commands, actual outputs and results

**Installed tests** · With `-DHDF5_TEST_API_INSTALL=ON`, HDF5 installs `h5_api_test`, `testhdf5` and the test library.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 2 | 1,144 | 1,082 | 62 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 2 | 1,144 | 1,082 | 62 | 0 |

Both programs passed on both architectures. The native VOL API suite accounted for all 62 skips.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "srcdir": "/tmp/hdf5-source-data"
  }
}
```

</details>

<a id="on-1"></a>

## 1. h5_api_test · 1,142 cases · 1,080 passed, 62 skipped

Check public HDF5 APIs through the native VOL connector.

```sh
/usr/bin/h5_api_test
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/riscv64-on-1.log.gz)

```text

For help use: /usr/bin/h5_api_test -help
Linked with hdf5 version 2.3 release 0
No VOL connector selected; using native VOL connector
Running API tests with VOL connector 'native' and info string ''

Test parameters:
  - Test file name: 'H5_api_test.h5'
  - Test seed: 1798270439

Creating container file for tests
    created container file
    created container group for Group tests
    created container group for Attribute tests
    created container group for Dataset tests
    created container group for Datatype tests
    created container group for Link tests
    created container group for Object tests
    created container group for Miscellaneous tests

**********************************************
*                                            *
*               API File Tests               *
*                                            *
**********************************************

Testing H5Fcreate                                                      PASSED
Testing H5Fcreate with invalid parameters                             
  Testing H5Fcreate with invalid file name                             PASSED
  Testing H5Fcreate with invalid flags                                 PASSED
  Testing H5Fcreate with invalid FCPL                                  PASSED
Testing H5Fcreate with H5F_ACC_EXCL/H5F_ACC_TRUNC flag                 PASSED
Testing H5Fopen                                                       
  Testing H5Fopen in read-only mode                                    PASSED
  Testing H5Fopen in read-write mode                                   PASSED
Testing H5Fopen with invalid parameters                               
  Testing H5Fopen with invalid file name                               PASSED
  Testing H5Fopen with invalid flags                                   PASSED
Testing for invalid opening of a non-existent file                     PASSED
Testing overlapping file opens                                         PASSED
Testing file permissions (invalid creation of objects in read-only file)
  Testing test setup                                                   PASSED
  Testing invalid creation of group in read-only file                  PASSED
  Testing invalid creation of dataset in read-only file                PASSED
  Testing invalid creation of attribute in read-only file              PASSED
  Testing invalid creation of committed datatype in read-only file     PASSED
  Testing test cleanup                                                 PASSED
Testing re-open of a file with H5Freopen                               PASSED
Testing H5Fclose with an invalid ID                                    PASSED
Testing H5Fflush                                                      
  Testing test setup                                                   PASSED
  Testing file flushing at local scope                                 PASSED
  Testing file flushing at global scope                                PASSED
  Testing test cleanup                                                 PASSED
Testing H5Fis_accessible                                              
  Testing H5Fis_accessible on existing file                            PASSED
  Testing H5Fis_accessible on non-existing file                        PASSED
Testing file property list operations                                 
  Testing test setup                                                   PASSED
  Testing H5Fget_create_plist                                          PASSED
  Testing H5Fget_access_plist                                          PASSED
  Testing H5Fget_create_plist after re-opening file                    PASSED
  Testing test cleanup                                                 PASSED
Testing retrieval of file intent with H5Fget_intent                   
  Testing test setup                                                   PASSED
  Testing H5Fget_intent on newly-created file                          PASSED
  Testing H5Fget_intent for file opened read-only                      PASSED
  Testing H5Fget_intent for file opened read-write                     PASSED
Testing retrieval of open object number and IDs                       
  Testing test setup                                                   PASSED
  Testing H5Fget_obj_count for files                                   PASSED
  Testing H5Fget_obj_count for groups in single file                   PASSED
  Testing H5Fget_obj_count for groups                                  PASSED
  Testing H5Fget_obj_count for datatypes                               PASSED
  Testing H5Fget_obj_count for attributes                              PASSED
  Testing H5Fget_obj_count for datasets                                PASSED
  Testing H5Fget_obj_count for all object types in single file         PASSED
  Testing H5Fget_obj_count for all object types                        PASSED
  Testing H5Fget_obj_ids for a singular group                          PASSED
  Testing test cleanup                                                 PASSED
Testing file mounting/unmounting                                       PASSED
Testing retrieval of file name                                        
  Testing test setup                                                   PASSED
  Testing H5Fget_name using file ID                                    PASSED
  Testing H5Fget_name using non-root group ID                          PASSED
  Testing H5Fget_name using dataset ID                                 PASSED
  Testing H5Fget_name using attribute ID                               PASSED
  Testing H5Fget_name using committed datatype ID                      PASSED
  Testing invalid H5Fget_name using dataspace ID                       PASSED
  Testing test cleanup                                                 PASSED

**********************************************
*                                            *
*              API Group Tests               *
*                                            *
**********************************************

Testing creation of group under the root group                         PASSED
Testing creation of group under existing group using a relative path   PASSED
Testing H5Gcreate many groups                                         
\r 1/100\r 2/100\r 3/100\r 4/100\r 5/100\r 6/100\r 7/100\r 8/100\r 9/100\r 10/100\r 11/100\r 12/100\r 13/100\r 14/100\r 15/100\r 16/100\r 17/100\r 18/100\r 19/100\r 20/100\r 21/100\r 22/100\r 23/100\r 24/100\r 25/100\r 26/100\r 27/100\r 28/100\r 29/100\r 30/100\r 31/100\r 32/100\r 33/100\r 34/100\r 35/100\r 36/100\r 37/100\r 38/100\r 39/100\r 40/100\r 41/100\r 42/100\r 43/100\r 44/100\r 45/100\r 46/100\r 47/100\r 48/100\r 49/100\r 50/100\r 51/100\r 52/100\r 53/100\r 54/100\r 55/100\r 56/100\r 57/100\r 58/100\r 59/100\r 60/100\r 61/100\r 62/100\r 63/100\r 64/100\r 65/100\r 66/100\r 67/100\r 68/100\r 69/100\r 70/100\r 71/100\r 72/100\r 73/100\r 74/100\r 75/100\r 76/100\r 77/100\r 78/100\r 79/100\r 80/100\r 81/100\r 82/100\r 83/100\r 84/100\r 85/100\r 86/100\r 87/100\r 88/100\r 89/100\r 90/100\r 91/100\r 92/100\r 93/100\r 94/100\r 95/100\r 96/100\r 97/100\r 98/100\r 99/100\r 100/100 PASSED
Testing H5Gcreate groups of great depths                              
\r 1/100\r 2/100\r 3/100\r 4/100\r 5/100\r 6/100\r 7/100\r 8/100\r 9/100\r 10/100\r 11/100\r 12/100\r 13/100\r 14/100\r 15/100\r 16/100\r 17/100\r 18/100\r 19/100\r 20/100\r 21/100\r 22/100\r 23/100\r 24/100\r 25/100\r 26/100\r 27/100\r 28/100\r 29/100\r 30/100\r 31/100\r 32/100\r 33/100\r 34/100\r 35/100\r 36/100\r 37/100\r 38/100\r 39/100\r 40/100\r 41/100\r 42/100\r 43/100\r 44/100\r 45/100\r 46/100\r 47/100\r 48/100\r 49/100\r 50/100\r 51/100\r 52/100\r 53/100\r 54/100\r 55/100\r 56/100\r 57/100\r 58/100\r 59/100\r 60/100\r 61/100\r 62/100\r 63/100\r 64/100\r 65/100\r 66/100\r 67/100\r 68/100\r 69/100\r 70/100\r 71/100\r 72/100\r 73/100\r 74/100\r 75/100\r 76/100\r 77/100\r 78/100\r 79/100\r 80/100\r 81/100\r 82/100\r 83/100\r 84/100\r 85/100\r 86/100\r 87/100\r 88/100\r 89/100\r 90/100\r 91/100\r 92/100\r 93/100\r 94/100\r 95/100\r 96/100\r 97/100\r 98/100\r 99/100\r 100/100 PASSED
Testing H5Gcreate group with intermediate group creation               PASSED
Testing H5Gcreate with invalid parameters                             
  Testing test setup                                                   PASSED
  Testing H5Gcreate with an invalid loc_id                             PASSED
  Testing H5Gcreate with an invalid group name                         PASSED
  Testing H5Gcreate with an invalid LCPL                               PASSED
  Testing H5Gcreate with an invalid GCPL                               PASSED
  Testing H5Gcreate with an invalid GAPL                               PASSED
  Testing test cleanup                                                 PASSED
Testing creation of anonymous group                                    PASSED
Testing H5Gcreate_anon with invalid parameters                        
  Testing test setup                                                   PASSED
  Testing H5Gcreate_anon with an invalid loc_id                        PASSED
  Testing H5Gcreate_anon with an invalid GCPL                          PASSED
  Testing H5Gcreate_anon with an invalid GAPL                          PASSED
  Testing test cleanup                                                 PASSED
Testing for invalid opening of a nonexistent group                     PASSED
Testing H5Gopen with invalid parameters                               
  Testing test setup                                                   PASSED
  Testing H5Gopen with an invalid loc_id                               PASSED
  Testing H5Gopen with an invalid group name                           PASSED
  Testing H5Gopen with an invalid GAPL                                 PASSED
  Testing test cleanup                                                 PASSED
Testing H5Gclose with an invalid group ID                              PASSED
Testing group property list operations                                
  Testing test setup                                                   PASSED
  Testing H5Gget_create_plist                                          PASSED
  Testing H5Gget_create_plist after re-opening a group                 PASSED
  Testing test cleanup                                                 PASSED
Testing retrieval of group info                                       
  Testing test setup                                                   PASSED
  Testing retrieval of group info with H5Gget_info                     PASSED
  Testing retrieval of group info with H5Gget_info_by_name             PASSED
  Testing H5Gget_info_by_idx by creation order in increasing order     PASSED
  Testing H5Gget_info_by_idx by creation order in decreasing order     PASSED
  Testing H5Gget_info_by_idx by alphabetical order in increasing order PASSED
  Testing H5Gget_info_by_idx by alphabetical order in decreasing order PASSED
  Testing test cleanup                                                 PASSED
Testing retrieval of group info with invalid parameters               
  Testing test setup                                                   PASSED
  Testing H5Gget_info with an invalid loc_id                           PASSED
  Testing H5Gget_info with an invalid group info pointer               PASSED
  Testing H5Gget_info_by_name with an invalid loc_id                   PASSED
  Testing H5Gget_info_by_name with an invalid group name               PASSED
  Testing H5Gget_info_by_name with an invalid group info pointer       PASSED
  Testing H5Gget_info_by_name with an invalid LAPL                     PASSED
  Testing H5Gget_info_by_idx with an invalid loc_id                    PASSED
  Testing H5Gget_info_by_idx with an invalid group name                PASSED
  Testing H5Gget_info_by_idx with an invalid index type                PASSED
  Testing H5Gget_info_by_idx with an invalid iteration order           PASSED
  Testing H5Gget_info_by_idx with an invalid group info pointer        PASSED
  Testing H5Gget_info_by_idx with an invalid LAPL                      PASSED
  Testing test cleanup                                                 PASSED
Testing H5Gflush                                                       PASSED
Testing H5Gflush with invalid parameters                               PASSED
Testing H5Grefresh                                                     PASSED
Testing H5Grefresh with invalid parameters                             PASSED

**********************************************
*                                            *
*             API Dataset Tests              *
*                                            *
**********************************************

Testing dataset creation under root group                              PASSED
Testing dataset creation under an existing group                       PASSED
Testing H5Dcreate with invalid parameters                             
  Testing test setup                                                   PASSED
  Testing H5Dcreate with an invalid loc_id                             PASSED
  Testing H5Dcreate with an invalid dataset name                       PASSED
  Testing H5Dcreate with an invalid datatype                           PASSED
  Testing H5Dcreate with an invalid dataspace                          PASSED
  Testing H5Dcreate with an invalid LCPL                               PASSED
  Testing H5Dcreate with an invalid DCPL                               PASSED
  Testing H5Dcreate with an invalid DAPL                               PASSED
  Testing test cleanup                                                 PASSED
Testing anonymous dataset creation                                     PASSED
Testing anonymous dataset creation with invalid parameters            
  Testing test setup                                                   PASSED
  Testing H5Dcreate_anon with an invalid loc_id                        PASSED
  Testing H5Dcreate_anon with an invalid dataset datatype              PASSED
  Testing H5Dcreate_anon with an invalid dataset dataspace             PASSED
  Testing H5Dcreate_anon with an invalid DCPL                          PASSED
  Testing H5Dcreate_anon with an invalid DAPL                          PASSED
  Testing test cleanup                                                 PASSED
Testing dataset creation with a NULL dataspace                         PASSED
Testing dataset creation with a SCALAR dataspace                       PASSED
Testing creation of 0-sized dataset                                    PASSED
Testing dataset creation with random dimension sizes                   PASSED
Testing dataset creation with predefined datatypes                     PASSED
Testing dataset creation with string types                            
  Testing test setup                                                   PASSED
  Testing creation of fixed-size string dataset                        PASSED
  Testing creation of variable-length string dataset                   PASSED
  Testing test cleanup                                                 PASSED
Testing dataset creation with compound datatypes                       PASSED
Testing dataset creation with enum types                               PASSED
Testing dataset creation with array types                              PASSED
Testing dataset creation properties                                   
  Testing test setup                                                   PASSED
  Testing dataset storage space allocation time property               PASSED
  Testing attribute creation order property for DCPL                   PASSED
  Testing attribute phase change property for DCPL                     PASSED
  Testing dataset fill time property                                   PASSED
  Testing fill values                                                  PASSED
  Testing dataset filters                                              PASSED
  Testing user-defined dataset filters                                 PASSED
  Testing dataset storage layouts                                      PASSED
  Testing object time tracking property for DCPL                       PASSED
  Testing test cleanup                                                 PASSED
Testing creating many datasets                                        
\r 1/100\r 2/100\r 3/100\r 4/100\r 5/100\r 6/100\r 7/100\r 8/100\r 9/100\r 10/100\r 11/100\r 12/100\r 13/100\r 14/100\r 15/100\r 16/100\r 17/100\r 18/100\r 19/100\r 20/100\r 21/100\r 22/100\r 23/100\r 24/100\r 25/100\r 26/100\r 27/100\r 28/100\r 29/100\r 30/100\r 31/100\r 32/100\r 33/100\r 34/100\r 35/100\r 36/100\r 37/100\r 38/100\r 39/100\r 40/100\r 41/100\r 42/100\r 43/100\r 44/100\r 45/100\r 46/100\r 47/100\r 48/100\r 49/100\r 50/100\r 51/100\r 52/100\r 53/100\r 54/100\r 55/100\r 56/100\r 57/100\r 58/100\r 59/100\r 60/100\r 61/100\r 62/100\r 63/100\r 64/100\r 65/100\r 66/100\r 67/100\r 68/100\r 69/100\r 70/100\r 71/100\r 72/100\r 73/100\r 74/100\r 75/100\r 76/100\r 77/100\r 78/100\r 79/100\r 80/100\r 81/100\r 82/100\r 83/100\r 84/100\r 85/100\r 86/100\r 87/100\r 88/100\r 89/100\r 90/100\r 91/100\r 92/100\r 93/100\r 94/100\r 95/100\r 96/100\r 97/100\r 98/100\r 99/100\r 100/100 PASSED
Testing H5Dopen                                                        -SKIP-
Testing H5Dopen with invalid parameters                               
  Testing test setup                                                   PASSED
  Testing H5Dopen with an invalid loc_id                               PASSED
  Testing H5Dopen with an invalid dataset name                         PASSED
  Testing H5Dopen with an invalid DAPL                                 PASSED
  Testing test cleanup                                                 PASSED
Testing H5Dclose with an invalid dataset ID                            PASSED
Testing retrieval of a dataset's dataspace and datatype               
  Testing test setup                                                   PASSED
  Testing H5Dget_type                                                  PASSED
  Testing H5Dget_space                                                 PASSED
  Testing H5Dget_type after re-opening a dataset                       PASSED
  Testing H5Dget_space after re-opening a dataset                      PASSED
  Testing test cleanup                                                 PASSED
Testing H5Dget_type/H5Dget_space with invalid parameters              
  Testing test setup                                                   PASSED
  Testing H5Dget_type with an invalid dset_id                          PASSED
  Testing H5Dget_space with an invalid dset_id                         PASSED
  Testing test cleanup                                                 PASSED
Testing H5Dget_space_status                                            -SKIP-
Testing H5Dget_space_status with invalid parameters                    -SKIP-
Testing dataset property list operations                              
  Testing test setup                                                   PASSED
  Testing H5Dget_create_plist                                          PASSED
  Testing H5Dget_access_plist                                          PASSED
  Testing H5Dget_create_plist after re-opening a dataset               PASSED
  Testing test cleanup                                                 PASSED
Testing H5Dget_storage_size                                            -SKIP-
Testing H5Dget_storage_size with invalid parameters                    -SKIP-
Testing H5Dget_chunk_storage_size                                      -SKIP-
Testing H5Dget_chunk_storage_size with invalid parameters              -SKIP-
Testing H5Dget_offset                                                  -SKIP-
Testing H5Dget_offset with invalid parameters                          -SKIP-
Testing small read from dataset with H5S_ALL                           PASSED
Testing small read from dataset with a hyperslab selection             PASSED
Testing small read from dataset with a point selection                 PASSED
Testing small multi read from datasets with H5S_ALL                    PASSED
Testing small multi read from datasets with a hyperslab selection      PASSED
Testing small multi read from datasets with point selections           PASSED
Testing point selection I/O with all selection in memory and points in file PASSED
Testing point selection I/O with points in memory and file (same shape) PASSED
Testing point selection I/O with points in memory and file (different shape) PASSED
Testing point selection I/O with hyperslab in memory and points in file PASSED
Testing point selection I/O with points in memory and hyperslab in file PASSED
Testing point selection I/O with all selection in memory and points in file with chunking PASSED
Testing point selection I/O with points in memory and file (same shape) with chunking PASSED
Testing point selection I/O with points in memory and file (different shape) with chunking PASSED
Testing point selection I/O with hyperslab in memory and points in file with chunking PASSED
Testing point selection I/O with points in memory and hyperslab in file with chunking PASSED
Testing H5Dread with invalid parameters                               
  Testing test setup                                                   PASSED
  Testing H5Dread with an invalid dataset ID                           PASSED
  Testing H5Dread with an invalid memory datatype                      PASSED
  Testing H5Dread with an invalid memory dataspace                     PASSED
  Testing H5Dread with an invalid file dataspace                       PASSED
  Testing H5Dread with an invalid DXPL                                 PASSED
  Testing H5Dread with an invalid data buffer                          PASSED
  Testing test cleanup                                                 PASSED
Testing string encoding read/write correctness on datasets            
  Testing test setup                                                   PASSED
  Testing ASCII character set                                          PASSED
  Testing UTF-8 character set                                          PASSED
 PASSED
  Testing test cleanup                                                 PASSED
Testing small write to dataset with H5S_ALL                            PASSED
Testing small write to dataset with a hyperslab selection              PASSED
Testing small write to dataset with a point selection                  PASSED
Testing verification of dataset data using H5Dwrite then H5Dread      
  Testing test setup                                                   PASSED
  Testing H5Dwrite using H5S_ALL then H5Dread                          PASSED
  Testing H5Dwrite using hyperslab selection then H5Dread              PASSED
  Testing H5Dwrite using point selection then H5Dread                  PASSED
  Testing test cleanup                                                 PASSED
Testing small multi write to datasets with H5S_ALL                     PASSED
Testing small multi write to datasets with hyperslab selections        PASSED
Testing small multi write to datasets with point selections            PASSED
Testing verification of datasets' data using H5Dwrite_multi then H5Dread_multi
  Testing test setup                                                   PASSED
  Testing H5Dwrite_multi using H5S_ALL then H5Dread_multi              PASSED
  Testing H5Dwrite_multi using hyperslab selection then H5Dread_multi  PASSED
  Testing H5Dwrite_multi using point selection then H5Dread_multi      PASSED
  Testing test cleanup                                                 PASSED
Testing H5Dwrite with invalid parameters                              
  Testing test setup                                                   PASSED
  Testing H5Dwrite with an invalid dataset ID                          PASSED
  Testing H5Dwrite with an invalid memory datatype                     PASSED
  Testing H5Dwrite with an invalid memory dataspace                    PASSED
  Testing H5Dwrite with an invalid file dataspace                      PASSED
  Testing H5Dwrite with an invalid DXPL                                PASSED
  Testing H5Dwrite with an invalid data buffer                         PASSED
  Testing test cleanup                                                 PASSED
Testing verification of dataset data using H5Dwrite then H5Dread with type conversion of builtin types
  Testing test setup                                                   PASSED
  Testing H5Dwrite then H5Dread with H5S_ALL selection                 PASSED
  Testing H5Dwrite using hyperslab selection then H5Dread              PASSED
  Testing H5Dwrite using point selection then H5Dread                  PASSED
  Testing test cleanup                                                 PASSED
Testing verification of dataset data using H5Dwrite then H5Dread with real <-> integer type conversion
  Testing test setup                                                   PASSED
  Testing write then read int from real dataset with H5S_ALL selection PASSED
  Testing write then read int from real dataset with hyperslab selection PASSED
  Testing write then read int from real dataset with point selection   PASSED
  Testing test cleanup                                                 PASSED
Testing verification of dataset data using H5Dwrite then H5Dread with partial element compound type I/O
  Testing test setup                                                   PASSED
  Testing H5Dwrite then H5Dread with all compound members              PASSED
  Testing H5Dread with compound member a                               PASSED
  Testing H5Dwrite with compound member b then H5Dread with all compound members PASSED
  Testing test cleanup                                                 PASSED
Testing verification of dataset data with H5Dwrite and then H5D read with variable length sequence data
  Testing test setup                                                   PASSED
  Testing write and read entire dataspace with integer sequence        PASSED
  Testing write and read entire dataspace with float sequence          PASSED
  Testing write and read entire dataspace with string sequence         PASSED
  Testing write with point selection                                   PASSED
  Testing write with hyperslab selection                               PASSED
  Testing test cleanup                                                 PASSED
Testing H5Dset_extent on chunked dataset with unlimited dimensions     PASSED
Testing H5Dset_extent on chunked dataset with fixed dimensions         PASSED
Testing H5Dset_extent on data correctness                             
  Testing test setup                                                   PASSED
  Testing H5Dset_extent for data expansion                             PASSED
  Testing H5Dset_extent for data shrinking                             PASSED
  Testing H5Dset_extent for data back to the original size             PASSED
  Testing H5Dset_extent for data shrink to zero size                   PASSED
  Testing H5Dset_extent for data expansion back to the original again  PASSED
  Testing test cleanup                                                 PASSED
Testing H5Dset_extent on double dataset handles                        PASSED
Testing H5Dset_extent with invalid parameters                         
  Testing test setup                                                   PASSED
  Testing H5Dset_extent with an invalid dataset layout (compact)       PASSED
  Testing H5Dset_extent with an invalid dataset layout (contiguous)    PASSED
  Testing H5Dset_extent with an invalid dataset ID                     PASSED
  Testing H5Dset_extent with NULL dimension pointer                    PASSED
  Testing test cleanup                                                 PASSED
Testing H5Dflush                                                       -SKIP-
Testing H5Dflush with invalid parameters                               -SKIP-
Testing H5Drefresh                                                     -SKIP-
Testing H5Drefresh with invalid parameters                             -SKIP-
Testing creation of dataset with single chunk                          PASSED
Testing write to dataset with single chunk                             PASSED
Testing creation of dataset with multiple chunks                       PASSED
Testing write to dataset with multiple chunks using same shaped dataspaces
\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99 PASSED
Testing write to dataset with multiple chunks using differently shaped dataspaces
\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99 PASSED
Testing several overwrites to dataset with multiple chunks using same shaped dataspaces
\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99 PASSED
Testing several overwrites to dataset with multiple chunks using differently shaped dataspaces
\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99\r Reading chunk 0\r Reading chunk 1\r Reading chunk 2\r Reading chunk 3\r Reading chunk 4\r Reading chunk 5\r Reading chunk 6\r Reading chunk 7\r Reading chunk 8\r Reading chunk 9\r Reading chunk 10\r Reading chunk 11\r Reading chunk 12\r Reading chunk 13\r Reading chunk 14\r Reading chunk 15\r Reading chunk 16\r Reading chunk 17\r Reading chunk 18\r Reading chunk 19\r Reading chunk 20\r Reading chunk 21\r Reading chunk 22\r Reading chunk 23\r Reading chunk 24\r Reading chunk 25\r Reading chunk 26\r Reading chunk 27\r Reading chunk 28\r Reading chunk 29\r Reading chunk 30\r Reading chunk 31\r Reading chunk 32\r Reading chunk 33\r Reading chunk 34\r Reading chunk 35\r Reading chunk 36\r Reading chunk 37\r Reading chunk 38\r Reading chunk 39\r Reading chunk 40\r Reading chunk 41\r Reading chunk 42\r Reading chunk 43\r Reading chunk 44\r Reading chunk 45\r Reading chunk 46\r Reading chunk 47\r Reading chunk 48\r Reading chunk 49\r Reading chunk 50\r Reading chunk 51\r Reading chunk 52\r Reading chunk 53\r Reading chunk 54\r Reading chunk 55\r Reading chunk 56\r Reading chunk 57\r Reading chunk 58\r Reading chunk 59\r Reading chunk 60\r Reading chunk 61\r Reading chunk 62\r Reading chunk 63\r Reading chunk 64\r Reading chunk 65\r Reading chunk 66\r Reading chunk 67\r Reading chunk 68\r Reading chunk 69\r Reading chunk 70\r Reading chunk 71\r Reading chunk 72\r Reading chunk 73\r Reading chunk 74\r Reading chunk 75\r Reading chunk 76\r Reading chunk 77\r Reading chunk 78\r Reading chunk 79\r Reading chunk 80\r Reading chunk 81\r Reading chunk 82\r Reading chunk 83\r Reading chunk 84\r Reading chunk 85\r Reading chunk 86\r Reading chunk 87\r Reading chunk 88\r Reading chunk 89\r Reading chunk 90\r Reading chunk 91\r Reading chunk 92\r Reading chunk 93\r Reading chunk 94\r Reading chunk 95\r Reading chunk 96\r Reading chunk 97\r Reading chunk 98\r Reading chunk 99 PASSED
Testing reading a partial chunk using H5S_ALL for file dataspace       PASSED
Testing reading a partial chunk using a hyperslab selection in file dataspace
\r Writing chunk 0\r Reading chunk 0\r Writing chunk 1\r Reading chunk 1\r Writing chunk 2\r Reading chunk 2\r Writing chunk 3\r Reading chunk 3\r Writing chunk 4\r Reading chunk 4\r Writing chunk 5\r Reading chunk 5\r Writing chunk 6\r Reading chunk 6\r Writing chunk 7\r Reading chunk 7\r Writing chunk 8\r Reading chunk 8 PASSED
Testing reading a partial chunk using a point selection in file dataspace -SKIP-
Testing H5Dvlen_get_buf_size                                           PASSED

**********************************************
*                                            *
*             API Datatype Tests             *
*                                            *
**********************************************

Testing creation of a committed datatype                               PASSED
Testing H5Tcommit2 with invalid parameters                            
  Testing test setup                                                   PASSED
  Testing H5Tcommit2 with an invalid loc_id                            PASSED
  Testing H5Tcommit2 with an invalid datatype name                     PASSED
  Testing H5Tcommit2 with an invalid datatype ID                       PASSED
  Testing H5Tcommit2 with an invalid LCPL                              PASSED
  Testing H5Tcommit2 with an invalid TCPL                              PASSED
  Testing H5Tcommit2 with an invalid TAPL                              PASSED
  Testing test cleanup                                                 PASSED
Testing creation of anonymous committed datatype                       PASSED
Testing H5Tcommit_anon with invalid parameters                        
  Testing test setup                                                   PASSED
  Testing H5Tcommit_anon with an invalid loc_id                        PASSED
  Testing H5Tcommit_anon with an invalid datatype ID                   PASSED
  Testing H5Tcommit_anon with an invalid TCPL                          PASSED
  Testing H5Tcommit_anon with an invalid TAPL                          PASSED
  Testing test cleanup                                                 PASSED
Testing inability to re-commit a committed datatype                    PASSED
Testing H5Topen2                                                       PASSED
Testing H5Topen2 with invalid parameters                              
  Testing test setup                                                   PASSED
  Testing H5Topen2 with an invalid location ID                         PASSED
  Testing H5Topen2 with an invalid datatype name                       PASSED
  Testing H5Topen2 with an invalid TAPL                                PASSED
  Testing test cleanup                                                 PASSED
Testing reopening open committed datatypes using H5Dget_type          
  Testing test setup                                                   PASSED
  Testing re-open of compound datatype                                 PASSED
  Testing re-open of enum datatype                                     PASSED
  Testing reopen of a variable-length datatype                         PASSED
  Testing reopen of an opaque datatype                                 PASSED
  Testing reopen of an array datatype                                  PASSED
  Testing test cleanup                                                 PASSED
Testing H5Tclose with an invalid committed datatype ID                 PASSED
Testing datatype property list operations                             
  Testing test setup                                                   PASSED
  Testing H5Tget_create_plist                                          PASSED
  Testing H5Tget_create_plist after re-opening committed datatype      PASSED
  Testing test cleanup                                                 PASSED
Testing dataset creation with a committed datatype                     PASSED
Testing attribute creation with a committed datatype                   PASSED
Testing committed datatype deletion                                    PASSED
Testing resurrecting datatype after deletion                           PASSED
Testing H5Tflush                                                       -SKIP-
Testing H5Tflush with invalid parameters                               -SKIP-
Testing H5Trefresh                                                     -SKIP-
Testing H5Trefresh with invalid parameters                             -SKIP-
Testing inability to modify a committed datatype                       PASSED

**********************************************
*                                            *
*            API Attribute Tests             *
*                                            *
**********************************************

Testing attribute creation on the root group                          
  Testing test setup                                                   PASSED
  Testing H5Acreate on the root group                                  PASSED
  Testing H5Acreate_by_name on the root group                          PASSED
  Testing test cleanup                                                 PASSED
Testing attribute creation on a dataset                               
  Testing test setup                                                   PASSED
  Testing H5Acreate on a dataset                                       PASSED
  Testing H5Acreate_by_name on a dataset                               PASSED
  Testing test cleanup                                                 PASSED
Testing attribute creation on a committed datatype                    
  Testing test setup                                                   PASSED
  Testing H5Acreate on a committed datatype                            PASSED
  Testing H5Acreate_by_name on a committed datatype                    PASSED
  Testing test cleanup                                                 PASSED
Testing attribute creation with a NULL dataspace                       PASSED
Testing attribute creation with a SCALAR dataspace                     PASSED
Testing attribute creation with a space in attribute's name            PASSED
Testing attribute creation with invalid parameters                    
  Testing test setup                                                   PASSED
  Testing H5Acreate with invalid loc_id                                PASSED
  Testing H5Acreate with invalid attribute name                        PASSED
  Testing H5Acreate with an invalid datatype                           PASSED
  Testing H5Acreate with an invalid dataspace                          PASSED
  Testing H5Acreate with an invalid ACPL                               PASSED
  Testing H5Acreate with an invalid AAPL                               PASSED
  Testing H5Acreate_by_name with an invalid loc_id                     PASSED
  Testing H5Acreate_by_name with invalid object name                   PASSED
  Testing H5Acreate_by_name with invalid attribute name                PASSED
  Testing H5Acreate_by_name with invalid datatype                      PASSED
  Testing H5Acreate_by_name with invalid dataspace                     PASSED
  Testing H5Acreate_by_name with invalid ACPL                          PASSED
  Testing H5Acreate_by_name with invalid AAPL                          PASSED
  Testing H5Acreate_by_name with invalid LAPL                          PASSED
  Testing test cleanup                                                 PASSED
Testing attribute opening                                             
  Testing test setup                                                   PASSED
  Testing H5Aopen                                                      PASSED
  Testing H5Aopen_by_name                                              PASSED
  Testing H5Aopen_by_idx by creation order in increasing order         PASSED
  Testing H5Aopen_by_idx by creation order in decreasing order         PASSED
  Testing H5Aopen_by_idx by alphabetical order in increasing order     PASSED
  Testing H5Aopen_by_idx by alphabetical order in decreasing order     PASSED
  Testing test cleanup                                                 PASSED
Testing attribute opening with invalid parameters                     
  Testing test setup                                                   PASSED
  Testing H5Aopen with an invalid loc_id                               PASSED
  Testing H5Aopen with an invalid attribute name                       PASSED
  Testing H5Aopen with an invalid AAPL                                 PASSED
  Testing H5Aopen_by_name with an invalid loc_id                       PASSED
  Testing H5Aopen_by_name with an invalid object name                  PASSED
  Testing H5Aopen_by_name with an invalid attribute name               PASSED
  Testing H5Aopen_by_name with an invalid AAPL                         PASSED
  Testing H5Aopen_by_name with an invalid LAPL                         PASSED
  Testing H5Aopen_by_idx with an invalid loc_id                        PASSED
  Testing H5Aopen_by_idx with an invalid object name                   PASSED
  Testing H5Aopen_by_idx with an invalid index type                    PASSED
  Testing H5Aopen_by_idx with an invalid iteration order               PASSED
  Testing H5Aopen_by_idx with an invalid AAPL                          PASSED
  Testing H5Aopen_by_idx with an invalid LAPL                          PASSED
  Testing test cleanup                                                 PASSED
Testing H5Awrite                                                       PASSED
Testing H5Awrite with invalid parameters                              
  Testing test setup                                                   PASSED
  Testing H5Awrite with an invalid attr_id                             PASSED
  Testing H5Awrite with an invalid datatype                            PASSED
  Testing H5Awrite with an invalid data buffer                         PASSED
  Testing test cleanup                                                 PASSED
Testing H5Aread                                                        PASSED
Testing H5Aread with invalid parameters                               
  Testing test setup                                                   PASSED
  Testing H5Aread with an invalid attr_id                              PASSED
  Testing H5Aread with an invalid datatype                             PASSED
  Testing H5Aread with an invalid read buffer                          PASSED
  Testing test cleanup                                                 PASSED
Testing reading an empty attribute                                     PASSED
Testing H5Aclose with an invalid attribute ID                          PASSED
Testing retrieval of an attribute's dataspace and datatype            
  Testing test setup                                                   PASSED
  Testing H5Aget_type                                                  PASSED
  Testing H5Aget_space                                                 PASSED
  Testing H5Aget_type after re-opening an attribute                    PASSED
  Testing H5Aget_space after re-opening an attribute                   PASSED
  Testing test cleanup                                                 PASSED
Testing H5Aget_type/H5Aget_space with invalid parameters              
  Testing test setup                                                   PASSED
  Testing H5Aget_type with an invalid attr_id                          PASSED
  Testing H5Aget_space with an invalid attr_id                         PASSED
  Testing test cleanup                                                 PASSED
Testing attribute property list operations                            
  Testing test setup                                                   PASSED
  Testing H5Aget_create_plist                                          PASSED
  Testing H5Aget_create_plist after re-opening an attribute            PASSED
  Testing test cleanup                                                 PASSED
Testing retrieval of an attribute's name                              
  Testing test setup                                                   PASSED
  Testing H5Aget_name                                                  PASSED
  Testing H5Aget_name_by_idx by creation order in increasing order     PASSED
  Testing H5Aget_name_by_idx by creation order in decreasing order     PASSED
  Testing H5Aget_name_by_idx by alphabetical order in increasing order PASSED
  Testing H5Aget_name_by_idx by alphabetical order in decreasing order PASSED
  Testing test cleanup                                                 PASSED
Testing retrieval of an attribute's name with invalid parameters      
  Testing test setup                                                   PASSED
  Testing H5Aget_name with an invalid attr_id                          PASSED
  Testing H5Aget_name with an invalid name buffer                      PASSED
  Testing H5Aget_name_by_idx with an invalid loc_id                    PASSED
  Testing H5Aget_name_by_idx with an invalid object name               PASSED
  Testing H5Aget_name_by_idx with an invalid index type                PASSED
  Testing H5Aget_name_by_idx with an invalid iteration order           PASSED
  Testing H5Aget_name_by_idx with an invalid name buffer               PASSED
  Testing H5Aget_name_by_idx with an invalid LAPL                      PASSED
  Testing test cleanup                                                 PASSED
Testing H5Aget_storage_size                                            -SKIP-
Testing retrieval of attribute info                                   
  Testing test setup                                                   PASSED
  Testing H5Aget_info                                                  PASSED
  Testing H5Aget_info_by_name                                          PASSED
  Testing H5Aget_info_by_idx by creation order in increasing order     PASSED
  Testing H5Aget_info_by_idx by creation order in decreasing order     PASSED
  Testing H5Aget_info_by_idx by alphabetical order in increasing order PASSED
  Testing H5Aget_info_by_idx by alphabetical order in decreasing order PASSED
  Testing test cleanup                                                 PASSED
Testing retrieval of attribute info with invalid parameters           
  Testing test setup                                                   PASSED
  Testing H5Aget_info with an invalid attr_id                          PASSED
  Testing H5Aget_info with an invalid attribute info pointer           PASSED
  Testing H5Aget_info_by_name with an invalid loc_id                   PASSED
  Testing H5Aget_info_by_name with an invalid object name              PASSED
  Testing H5Aget_info_by_name with an invalid attribute name           PASSED
  Testing H5Aget_info_by_name with an invalid attribute info pointer   PASSED
  Testing H5Aget_info_by_name with an invalid LAPL                     PASSED
  Testing H5Aget_info_by_idx with an invalid loc_id                    PASSED
  Testing H5Aget_info_by_idx with an invalid object name               PASSED
  Testing H5Aget_info_by_idx with an invalid index type                PASSED
  Testing H5Aget_info_by_idx with an invalid iteration order           PASSED
  Testing H5Aget_info_by_idx with an invalid attribute info pointer    PASSED
  Testing H5Aget_info_by_idx with an invalid LAPL                      PASSED
  Testing test cleanup                                                 PASSED
Testing attribute renaming                                            
  Testing test setup                                                   PASSED
  Testing H5Arename                                                    PASSED
  Testing H5Arename_by_name                                            PASSED
  Testing test cleanup                                                 PASSED
Testing attribute renaming with invalid parameters                    
  Testing test setup                                                   PASSED
  Testing H5Arename with an invalid loc_id                             PASSED
  Testing H5Arename with an invalid old attribute name                 PASSED
  Testing H5Arename with an invalid new attribute name                 PASSED
  Testing H5Arename_by_name with an invalid loc_id                     PASSED
  Testing H5Arename_by_name with an invalid object name                PASSED
  Testing H5Arename_by_name with an invalid old attribute name         PASSED
  Testing H5Arename_by_name with an invalid new attribute name         PASSED
  Testing H5Arename_by_name with an invalid LAPL                       PASSED
  Testing test cleanup                                                 PASSED
Testing attribute iteration on a group                                
  Testing test setup                                                   PASSED
  Testing H5Aiterate by attribute name in increasing order             PASSED
  Testing H5Aiterate by attribute name in decreasing order             PASSED
  Testing H5Aiterate by creation order in increasing order             PASSED
  Testing H5Aiterate by creation order in decreasing order             PASSED
  Testing H5Aiterate_by_name by attribute name in increasing order     PASSED
  Testing H5Aiterate_by_name by attribute name in decreasing order     PASSED
  Testing H5Aiterate_by_name by creation order in increasing order     PASSED
  Testing H5Aiterate_by_name by creation order in decreasing order     PASSED
  Testing test cleanup                                                 PASSED
Testing attribute iteration on a dataset                              
  Testing test setup                                                   PASSED
  Testing H5Aiterate by attribute name in increasing order             PASSED
  Testing H5Aiterate by attribute name in decreasing order             PASSED
  Testing H5Aiterate by creation order in increasing order             PASSED
  Testing H5Aiterate by creation order in decreasing order             PASSED
  Testing H5Aiterate_by_name by attribute name in increasing order     PASSED
  Testing H5Aiterate_by_name by attribute name in decreasing order     PASSED
  Testing H5Aiterate_by_name by creation order in increasing order     PASSED
  Testing H5Aiterate_by_name by creation order in decreasing order     PASSED
  Testing test cleanup                                                 PASSED
Testing attribute iteration on a committed datatype                   
  Testing test setup                                                   PASSED
  Testing H5Aiterate by attribute name in increasing order             PASSED
  Testing H5Aiterate by attribute name in decreasing order             PASSED
  Testing H5Aiterate by creation order in increasing order             PASSED
  Testing H5Aiterate by creation order in decreasing order             PASSED
  Testing H5Aiterate_by_name by attribute name in increasing order     PASSED
  Testing H5Aiterate_by_name by attribute name in decreasing order     PASSED
  Testing H5Aiterate_by_name by creation order in increasing order     PASSED
  Testing H5Aiterate_by_name by creation order in decreasing order     PASSED
  Testing test cleanup                                                 PASSED
Testing attribute iteration index saving capability                    -SKIP-
Testing attribute iteration with invalid parameters                   
  Testing test setup                                                   PASSED
  Testing H5Aiterate with an invalid loc_id                            PASSED
  Testing H5Aiterate with an invalid index type                        PASSED
  Testing H5Aiterate with an invalid index ordering                    PASSED
  Testing H5Aiterate_by_name with an invalid loc_id                    PASSED
  Testing H5Aiterate_by_name with an invalid object name               PASSED
  Testing H5Aiterate_by_name with an invalid index type                PASSED
  Testing H5Aiterate_by_name with an invalid index ordering            PASSED
  Testing H5Aiterate_by_name with an invalid LAPL                      PASSED
  Testing test cleanup                                                 PASSED
Testing attribute iteration on object with 0 attributes               
  Testing test setup                                                   PASSED
  Testing H5Aiterate (native order)                                    PASSED
  Testing H5Aiterate (increasing order)                                PASSED
  Testing H5Aiterate (decreasing order)                                PASSED
  Testing H5Aiterate_by_name (native order)                            PASSED
  Testing H5Aiterate_by_name (increasing order)                        PASSED
  Testing H5Aiterate_by_name (decreasing order)                        PASSED
  Testing test cleanup                                                 PASSED
Testing verification of attribute data using H5Awrite then H5Aread with compound type subsets
  Testing test setup                                                   PASSED
  Testing H5Awrite then H5Aread with all compound members              PASSED
  Testing H5Aread with compound member a                               PASSED
  Testing H5Awrite with compound member b then H5Aread with all compound members PASSED
  Testing test cleanup                                                 PASSED
Testing string encoding read/write correctness on attributes          
  Testing test setup                                                   PASSED
  Testing ASCII character set                                          PASSED
  Testing UTF-8 character set                                          PASSED
  Testing test cleanup                                                 PASSED
Testing attribute deletion                                            
  Testing test setup                                                   PASSED
  Testing H5Adelete                                                    PASSED
  Testing H5Adelete_by_name                                            PASSED
  Testing H5Adelete_by_idx by creation order in increasing order       PASSED
  Testing H5Adelete_by_idx by creation order in decreasing order       PASSED
  Testing H5Adelete_by_idx by alphabetical order in increasing order   PASSED
  Testing H5Adelete_by_idx by alphabetical order in decreasing order   PASSED
  Testing test cleanup                                                 PASSED
Testing attribute deletion with invalid parameters                    
  Testing test setup                                                   PASSED
  Testing H5Adelete with an invalid loc_id                             PASSED
  Testing H5Adelete with an invalid attribute name                     PASSED
  Testing H5Adelete_by_name with an invalid loc_id                     PASSED
  Testing H5Adelete_by_name with an invalid object name                PASSED
  Testing H5Adelete_by_name with an invalid attribute name             PASSED
  Testing H5Adelete_by_name with an invalid LAPL                       PASSED
  Testing H5Adelete_by_idx with an invalid loc_id                      PASSED
  Testing H5Adelete_by_idx with an invalid object name                 PASSED
  Testing H5Adelete_by_idx with an invalid index type                  PASSED
  Testing H5Adelete_by_idx with an invalid index ordering              PASSED
  Testing H5Adelete_by_idx with an invalid LAPL                        PASSED
  Testing test cleanup                                                 PASSED
Testing attribute existence                                           
  Testing test setup                                                   PASSED
  Testing H5Aexists                                                    PASSED
  Testing H5Aexists_by_name                                            PASSED
  Testing test cleanup                                                 PASSED
Testing attribute existence with invalid parameters                   
  Testing test setup                                                   PASSED
  Testing H5Aexists with an invalid loc_id                             PASSED
  Testing H5Aexists with invalid attribute name                        PASSED
  Testing H5Aexists_by_name with an invalid loc_id                     PASSED
  Testing H5Aexists_by_name with invalid object name                   PASSED
  Testing H5Aexists_by_name with invalid attribute name                PASSED
  Testing H5Aexists_by_name with an invalid link access property list  PASSED
  Testing test cleanup                                                 PASSED
Testing duplicated IDs for an attribute                                PASSED
Testing creating many attributes                                       PASSED
Testing retrieval of the number of attributes on an object            
  Testing test setup                                                   PASSED
  Testing H5Oget_info                                                  PASSED
  Testing H5Oget_info_by_name                                          PASSED
  Testing H5Oget_info_by_idx                                           PASSED
  Testing test cleanup                                                 PASSED
Testing shared datatype for attributes                                 PASSED

**********************************************
*                                            *
*              API Link Tests                *
*                                            *
**********************************************

Testing hard link creation                                             PASSED
Testing hard link creation with a long name                            PASSED
Testing hard link creation of many links                               PASSED
Testing hard link creation with H5L_SAME_LOC                          
  Testing test setup                                                   PASSED
  Testing usage of H5L_SAME_LOC for first parameter of H5Lcreate_hard  PASSED
  Testing usage of H5L_SAME_LOC for third parameter of H5Lcreate_hard  PASSED
  Testing test cleanup                                                 PASSED
Testing hard link creation with invalid parameters                    
  Testing test setup                                                   PASSED
  Testing H5Lcreate_hard with an invalid cur_loc_id                    PASSED
  Testing H5Lcreate_hard with an invalid cur_name                      PASSED
  Testing H5Lcreate_hard with an invalid new_loc_id                    PASSED
  Testing H5Lcreate_hard with an invalid new_name                      PASSED
  Testing H5Lcreate_hard with an invalid LCPL                          PASSED
  Testing H5Lcreate_hard with an invalid LAPL                          PASSED
  Testing H5Lcreate_hard with the invalid same location                PASSED
  Testing H5Lcreate_hard across files                                  PASSED
  Testing invalid link existence after previous invalid H5Lcreate_hard calls PASSED
  Testing test cleanup                                                 PASSED
Testing soft link creation to existing object by relative path         PASSED
Testing soft link creation to existing object by absolute path         PASSED
Testing dangling soft link creation to object by relative path         PASSED
Testing dangling soft link creation to object by absolute path         PASSED
Testing soft link creation with a long name                            PASSED
Testing soft link creation of many links                               PASSED
Testing soft link creation with invalid parameters                    
  Testing test setup                                                   PASSED
  Testing H5Lcreate_soft with an invalid link target                   PASSED
  Testing H5Lcreate_soft with an invalid link_loc_id                   PASSED
  Testing H5Lcreate_soft with an invalid link name                     PASSED
  Testing H5Lcreate_soft with an invalid LCPL                          PASSED
  Testing H5Lcreate_soft with an invalid LAPL                          PASSED
  Testing invalid link existence after previous invalid H5Lcreate_soft calls PASSED
  Testing test cleanup                                                 PASSED
Testing external link creation to existing object                      PASSED
Testing dangling external link creation                                PASSED
Testing external link creation to an object across several files      
  Testing Create the first external file to be pointed to              PASSED
  Testing Create the second external file to be pointed to             PASSED
  Testing Create the third external file to be pointed to              PASSED
  Testing Open the file and create the final external link             PASSED
  Testing Check the group being created through the external link      PASSED
Testing external link creation to an object in ping pong style        
  Testing Create the first external file                               PASSED
  Testing Create the second external file                              PASSED
  Testing Open the first file to verify the object being pointed to    PASSED
  Testing Open the first file to verify the object being created       PASSED
Testing H5Lcreate_external with invalid parameters                    
  Testing test setup                                                   PASSED
  Testing H5Lcreate_external with an invalid file name                 PASSED
  Testing H5Lcreate_external with an invalid external object name      PASSED
  Testing H5Lcreate_external with an invalid link_loc_id               PASSED
  Testing H5Lcreate_external with an invalid link name                 PASSED
  Testing H5Lcreate_external with an invalid LCPL                      PASSED
  Testing H5Lcreate_external with an invalid LAPL                      PASSED
  Testing invalid link existence after previous invalid H5Lcreate_external calls PASSED
  Testing test cleanup                                                 PASSED
Testing user-defined link creation                                     PASSED
Testing H5Lcreate_ud with invalid parameters                          
  Testing test setup                                                   PASSED
  Testing H5Lcreate_ud with an invalid link location ID                PASSED
  Testing H5Lcreate_ud with an invalid link name                       PASSED
  Testing H5Lcreate_ud with an invalid link type                       PASSED
  Testing H5Lcreate_ud with an invalid udata pointer                   PASSED
  Testing H5Lcreate_ud with an invalid LCPL                            PASSED
  Testing H5Lcreate_ud with an invalid LAPL                            PASSED
  Testing invalid link existence after previous invalid H5Lcreate_ud calls PASSED
  Testing test cleanup                                                 PASSED
Testing link deletion                                                 
  Testing test setup                                                   PASSED
  Testing H5Ldelete on hard link                                       PASSED
  Testing H5Ldelete on nested hard link                                PASSED
  Testing H5Ldelete on soft link                                       PASSED
  Testing H5Ldelete on external link                                   PASSED
  Testing H5Ldelete on user-defined link                               -SKIP-
  Testing H5Ldelete_by_idx on hard link by creation order in increasing order PASSED
  Testing H5Ldelete_by_idx on hard link by creation order in decreasing order PASSED
  Testing H5Ldelete_by_idx on hard link by alphabetical order in increasing order PASSED
  Testing H5Ldelete_by_idx on hard link by alphabetical order in decreasing order PASSED
  Testing H5Ldelete_by_idx on soft link by creation order in increasing order PASSED
  Testing H5Ldelete_by_idx on soft link by creation order in decreasing order PASSED
  Testing H5Ldelete_by_idx on soft link by alphabetical order in increasing order PASSED
  Testing H5Ldelete_by_idx on soft link by alphabetical order in decreasing order PASSED
  Testing H5Ldelete_by_idx on external link by creation order in increasing order PASSED
  Testing H5Ldelete_by_idx on external link by creation order in decreasing order PASSED
  Testing H5Ldelete_by_idx on external link by alphabetical order in increasing order PASSED
  Testing H5Ldelete_by_idx on external link by alphabetical order in decreasing order PASSED
  Testing H5Ldelete_by_idx on user-defined link by creation order in increasing order -SKIP-
  Testing H5Ldelete_by_idx on user-defined link by creation order in decreasing order -SKIP-
  Testing H5Ldelete_by_idx on user-defined link by alphabetical order in increasing order -SKIP-
  Testing H5Ldelete_by_idx on user-defined link by alphabetical order in decreasing order -SKIP-
  Testing test cleanup                                                 PASSED
Testing H5Ldelete of all links in group resets group's maximum link creation order value
  Testing test setup                                                   PASSED
  Testing H5Ldelete from least-recently created link to most-recently created link PASSED
  Testing H5Ldelete from most-recently created link to least-recently created link PASSED
  Testing test cleanup                                                 PASSED
Testing H5Ldelete with invalid parameters                             
  Testing test setup                                                   PASSED
  Testing H5Ldelete with an invalid location ID                        PASSED
  Testing H5Ldelete with an invalid link name                          PASSED
  Testing H5Ldelete with an invalid LAPL                               PASSED
  Testing H5Ldelete_by_idx with an invalid location ID                 PASSED
  Testing H5Ldelete_by_idx with an invalid group name                  PASSED
  Testing H5Ldelete_by_idx with an invalid index type                  PASSED
  Testing H5Ldelete_by_idx with an invalid iteration ordering          PASSED
  Testing H5Ldelete_by_idx with an invalid LAPL                        PASSED
  Testing valid link existence after previous invalid H5Ldelete(_by_idx) calls PASSED
  Testing test cleanup                                                 PASSED
Testing link copying                                                  
  Testing test setup                                                   PASSED
  Testing H5Lcopy on hard link (copied link's properties not checked)  PASSED
  Testing H5Lcopy on hard link (copied link's properties checked)      PASSED
  Testing H5Lcopy on hard link using H5L_SAME_LOC                      PASSED
  Testing H5Lcopy on soft link (copied link's properties not checked)  PASSED
  Testing H5Lcopy on soft link (copied link's properties checked)      PASSED
  Testing H5Lcopy on soft link using H5L_SAME_LOC                      PASSED
  Testing H5Lcopy on external link (copied link's properties not checked) PASSED
  Testing H5Lcopy on external link (copied link's properties checked)  PASSED
  Testing H5Lcopy on external link using H5L_SAME_LOC                  PASSED
  Testing H5Lcopy on user-defined link (copied link's properties not checked) -SKIP-
  Testing H5Lcopy on user-defined link (copied link's properties checked) -SKIP-
  Testing H5Lcopy on user-defined link using H5L_SAME_LOC              -SKIP-
  Testing test cleanup                                                 PASSED
Testing H5Lcopy adjusting creation order values for copied links       -SKIP-
Testing link copying across files                                      -SKIP-
Testing H5Lcopy with invalid parameters                               
  Testing test setup                                                   PASSED
  Testing H5Lcopy with an invalid source location ID                   PASSED
  Testing H5Lcopy with an invalid source name                          PASSED
  Testing H5Lcopy with an invalid destination location ID              PASSED
  Testing H5Lcopy with an invalid destination name                     PASSED
  Testing H5Lcopy with an invalid LCPL                                 PASSED
  Testing H5Lcopy with an invalid LAPL                                 PASSED
  Testing H5Lcopy with an invalid same location                        PASSED
  Testing H5Lcopy invalid across files                                 PASSED
  Testing test cleanup                                                 PASSED
Testing link moving                                                   
  Testing test setup                                                   PASSED
  Testing H5Lmove on hard link (moved link's properties not checked)   PASSED
  Testing H5Lmove on hard link (moved link's properties checked)       PASSED
  Testing H5Lmove on hard link using H5L_SAME_LOC                      PASSED
  Testing H5Lmove to rename hard link without moving it                PASSED
  Testing H5Lmove on soft link (moved link's properties not checked)   PASSED
  Testing H5Lmove on soft link (moved link's properties checked)       PASSED
  Testing H5Lmove on soft link using H5L_SAME_LOC                      PASSED
  Testing H5Lmove to rename soft link without moving it                PASSED
  Testing H5Lmove on external link (moved link's properties not checked) PASSED
  Testing H5Lmove on external link (moved link's properties checked)   PASSED
  Testing H5Lmove on external link using H5L_SAME_LOC                  PASSED
  Testing H5Lmove to rename external link without moving it            PASSED
  Testing H5Lmove on user-defined link (moved link's properties not checked) -SKIP-
  Testing H5Lmove on user-defined link (moved link's properties checked) -SKIP-
  Testing H5Lmove on user-defined link using H5L_SAME_LOC              -SKIP-
  Testing H5Lmove to rename user-defined link without moving it        -SKIP-
  Testing test cleanup                                                 PASSED
Testing H5Lmove adjusting creation order values for moved links        PASSED
Testing link moving across files                                       -SKIP-
Testing H5Lmove of all links out of group resets group's maximum link creation order value PASSED
Testing H5Lmove with invalid parameters                               
  Testing test setup                                                   PASSED
  Testing H5Lmove with an invalid source location ID                   PASSED
  Testing H5Lmove with an invalid source name                          PASSED
  Testing H5Lmove with an invalid destination location ID              PASSED
  Testing H5Lmove with an invalid destination name                     PASSED
  Testing H5Lmove with an invalid LCPL                                 PASSED
  Testing H5Lmove with an invalid LAPL                                 PASSED
  Testing valid link existence in original group after previous invalid H5Lmove calls PASSED
  Testing H5Lmove with an invalid same location                        PASSED
  Testing H5Lmove into another file                                    PASSED
  Testing test cleanup                                                 PASSED
Testing link value retrieval                                          
  Testing test setup                                                   PASSED
  Testing H5Lget_val on soft link                                      PASSED
  Testing H5Lget_val on external link                                  PASSED
  Testing H5Lget_val on user-defined link                              -SKIP-
  Testing H5Lget_val_by_idx on soft link by creation order in increasing order PASSED
  Testing H5Lget_val_by_idx on soft link by creation order in decreasing order PASSED
  Testing H5Lget_val_by_idx on soft link by alphabetical order in increasing order PASSED
  Testing H5Lget_val_by_idx on soft link by alphabetical order in decreasing order PASSED
  Testing H5Lget_val_by_idx on external link by creation order in increasing order PASSED
  Testing H5Lget_val_by_idx on external link by creation order in decreasing order PASSED
  Testing H5Lget_val_by_idx on external link by alphabetical order in increasing order PASSED
  Testing H5Lget_val_by_idx on external link by alphabetical order in decreasing order PASSED
  Testing H5Lget_val_by_idx on user-defined link by creation order in increasing order -SKIP-
  Testing H5Lget_val_by_idx on user-defined link by creation order in decreasing order -SKIP-
  Testing H5Lget_val_by_idx on user-defined link by alphabetical order in increasing order -SKIP-
  Testing H5Lget_val_by_idx on user-defined link by alphabetical order in decreasing order -SKIP-
  Testing test cleanup                                                 PASSED
Testing link value retrieval with invalid parameters                  
  Testing test setup                                                   PASSED
  Testing H5Lget_val with an invalid location ID                       PASSED
  Testing H5Lget_val with an invalid link name                         PASSED
  Testing H5Lget_val with an invalid LAPL                              PASSED
  Testing H5Lget_val_by_idx with an invalid location ID                PASSED
  Testing H5Lget_val_by_idx with an invalid group name                 PASSED
  Testing H5Lget_val_by_idx with an invalid index type                 PASSED
  Testing H5Lget_val_by_idx with an invalid iteration ordering         PASSED
  Testing H5Lget_val_by_idx with an invalid LAPL                       PASSED
  Testing test cleanup                                                 PASSED
Testing link info retrieval                                           
  Testing test setup                                                   PASSED
  Testing H5Lget_info2 on hard link                                    PASSED
  Testing H5Lget_info2 on soft link                                    PASSED
  Testing H5Lget_info2 on external link                                PASSED
  Testing H5Lget_info2 on user-defined link                            -SKIP-
  Testing H5Lget_info_by_idx2 on hard link by creation order in increasing order PASSED
  Testing H5Lget_info_by_idx2 on hard link by creation order in decreasing order PASSED
  Testing H5Lget_info_by_idx2 on hard link by alphabetical order in increasing order PASSED
  Testing H5Lget_info_by_idx2 on hard link by alphabetical order in decreasing order PASSED
  Testing H5Lget_info_by_idx2 on soft link by creation order in increasing order PASSED
  Testing H5Lget_info_by_idx2 on soft link by creation order in decreasing order PASSED
  Testing H5Lget_info_by_idx2 on soft link by alphabetical order in increasing order PASSED
  Testing H5Lget_info_by_idx2 on soft link by alphabetical order in decreasing order PASSED
  Testing H5Lget_info_by_idx2 on external link by creation order in increasing order PASSED
  Testing H5Lget_info_by_idx2 on external link by creation order in decreasing order PASSED
  Testing H5Lget_info_by_idx2 on external link by alphabetical order in increasing order PASSED
  Testing H5Lget_info_by_idx2 on external link by alphabetical order in decreasing order PASSED
  Testing H5Lget_info_by_idx2 on user-defined link by creation order in increasing order -SKIP-
  Testing H5Lget_info_by_idx2 on user-defined link by creation order in decreasing order -SKIP-
  Testing H5Lget_info_by_idx2 on user-defined link by alphabetical order in increasing order -SKIP-
  Testing H5Lget_info_by_idx2 on user-defined link by alphabetical order in decreasing order -SKIP-
  Testing test cleanup                                                 PASSED
Testing link info retrieval with invalid parameters                   
  Testing test setup                                                   PASSED
  Testing H5Lget_info2 with an invalid location ID                     PASSED
  Testing H5Lget_info2 with an invalid link name                       PASSED
  Testing H5Lget_info2 with an invalid LAPL                            PASSED
  Testing H5Lget_info_by_idx2 with an invalid location ID              PASSED
  Testing H5Lget_info_by_idx2 with an invalid group name               PASSED
  Testing H5Lget_info_by_idx2 with an invalid index type               PASSED
  Testing H5Lget_info_by_idx2 with an invalid iteration ordering       PASSED
  Testing H5Lget_info_by_idx2 with an invalid LAPL                     PASSED
  Testing test cleanup                                                 PASSED
Testing link name retrieval                                           
  Testing test setup                                                   PASSED
  Testing H5Lget_name_by_idx on hard link by creation order in increasing order PASSED
  Testing H5Lget_name_by_idx on hard link by creation order in decreasing order PASSED
  Testing H5Lget_name_by_idx on hard link by alphabetical order in increasing order PASSED
  Testing H5Lget_name_by_idx on hard link by alphabetical order in decreasing order PASSED
  Testing H5Lget_name_by_idx on soft link by creation order in increasing order PASSED
  Testing H5Lget_name_by_idx on soft link by creation order in decreasing order PASSED
  Testing H5Lget_name_by_idx on soft link by alphabetical order in increasing order PASSED
  Testing H5Lget_name_by_idx on soft link by alphabetical order in decreasing order PASSED
  Testing H5Lget_name_by_idx on external link by creation order in increasing order PASSED
  Testing H5Lget_name_by_idx on external link by creation order in decreasing order PASSED
  Testing H5Lget_name_by_idx on external link by alphabetical order in increasing order PASSED
  Testing H5Lget_name_by_idx on external link by alphabetical order in decreasing order PASSED
  Testing H5Lget_name_by_idx on user-defined link by creation order in increasing order -SKIP-
  Testing H5Lget_name_by_idx on user-defined link by creation order in decreasing order -SKIP-
  Testing H5Lget_name_by_idx on user-defined link by alphabetical order in increasing order -SKIP-
  Testing H5Lget_name_by_idx on user-defined link by alphabetical order in decreasing order -SKIP-
  Testing test cleanup                                                 PASSED
Testing link name retrieval with invalid parameters                   
  Testing test setup                                                   PASSED
  Testing H5Lget_name_by_idx with an invalid location ID               PASSED
  Testing H5Lget_name_by_idx with an invalid group name                PASSED
  Testing H5Lget_name_by_idx with an invalid index type                PASSED
  Testing H5Lget_name_by_idx with an invalid iteration ordering        PASSED
  Testing H5Lget_name_by_idx with an invalid LAPL                      PASSED
  Testing test cleanup                                                 PASSED
Testing link iteration (only hard links)                              
  Testing test setup                                                   PASSED
  Testing H5Literate2 by link name in increasing order                 PASSED
  Testing H5Literate2 by link name in decreasing order                 PASSED
  Testing H5Literate2 by creation order in increasing order            PASSED
  Testing H5Literate2 by creation order in decreasing order            PASSED
  Testing H5Literate_by_name2 by link name in increasing order         PASSED
  Testing H5Literate_by_name2 by link name in decreasing order         PASSED
  Testing H5Literate_by_name2 by creation order in increasing order    PASSED
  Testing H5Literate_by_name2 by creation order in decreasing order    PASSED
  Testing test cleanup                                                 PASSED
Testing link iteration (only soft links)                              
  Testing test setup                                                   PASSED
  Testing H5Literate2 by link name in increasing order                 PASSED
  Testing H5Literate2 by link name in decreasing order                 PASSED
  Testing H5Literate2 by creation order in increasing order            PASSED
  Testing H5Literate2 by creation order in decreasing order            PASSED
  Testing H5Literate_by_name2 by link name in increasing order         PASSED
  Testing H5Literate_by_name2 by link name in decreasing order         PASSED
  Testing H5Literate_by_name2 by creation order in increasing order    PASSED
  Testing H5Literate_by_name2 by creation order in decreasing order    PASSED
  Testing test cleanup                                                 PASSED
Testing link iteration (only external links)                          
  Testing test setup                                                   PASSED
  Testing H5Literate2 by link name in increasing order                 PASSED
  Testing H5Literate2 by link name in decreasing order                 PASSED
  Testing H5Literate2 by creation order in increasing order            PASSED
  Testing H5Literate2 by creation order in decreasing order            PASSED
  Testing H5Literate_by_name2 by link name in increasing order         PASSED
  Testing H5Literate_by_name2 by link name in decreasing order         PASSED
  Testing H5Literate_by_name2 by creation order in increasing order    PASSED
  Testing H5Literate_by_name2 by creation order in decreasing order    PASSED
  Testing test cleanup                                                 PASSED
Testing link iteration (only user-defined links)                       -SKIP-
Testing link iteration (mixed link types)                             
  Testing test setup                                                   PASSED
  Testing H5Literate2 by link name in increasing order                 PASSED
  Testing H5Literate2 by link name in decreasing order                 PASSED
  Testing H5Literate2 by creation order in increasing order            PASSED
  Testing H5Literate2 by creation order in decreasing order            PASSED
  Testing H5Literate_by_name2 by link name in increasing order         PASSED
  Testing H5Literate_by_name2 by link name in decreasing order         PASSED
  Testing H5Literate_by_name2 by creation order in increasing order    PASSED
  Testing H5Literate_by_name2 by creation order in decreasing order    PASSED
  Testing H5Literate2 index-saving capabilities in increasing order    PASSED
  Testing test cleanup                                                 PASSED
Testing link iteration with invalid parameters                        
  Testing test setup                                                   PASSED
  Testing H5Literate2 with an invalid group ID                         PASSED
  Testing H5Literate2 with an invalid index type                       PASSED
  Testing H5Literate2 with an invalid iteration ordering               PASSED
  Testing H5Literate_by_name2 with an invalid location ID              PASSED
  Testing H5Literate_by_name2 with an invalid group name               PASSED
  Testing H5Literate_by_name2 with an invalid index type               PASSED
  Testing H5Literate_by_name2 with an invalid iteration ordering       PASSED
  Testing H5Literate_by_name2 with an invalid LAPL                     PASSED
  Testing test cleanup                                                 PASSED
Testing link iteration on group with 0 links                          
  Testing test setup                                                   PASSED
  Testing H5Literate2 by link name in increasing order                 PASSED
  Testing H5Literate2 by link name in decreasing order                 PASSED
  Testing H5Literate2 by creation order in increasing order            PASSED
  Testing H5Literate2 by creation order in decreasing order            PASSED
  Testing H5Literate_by_name2 by link name in increasing order         PASSED
  Testing H5Literate_by_name2 by link name in decreasing order         PASSED
  Testing H5Literate_by_name2 by creation order in increasing order    PASSED
  Testing H5Literate_by_name2 by creation order in decreasing order    PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting without cycles (only hard links)                
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting without cycles (only soft links)                
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting without cycles (only external links)            
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting without cycles (only user-defined links)         -SKIP-
Testing link visiting without cycles (mixed link types)               
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting with cycles (only hard links)                   
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting with cycles (only soft links)                   
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting with cycles (only external links)               
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting with cycles (only user-defined links)            -SKIP-
Testing link visiting with cycles (mixed link types)                  
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting with invalid parameters                         
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 with an invalid group ID                           PASSED
  Testing H5Lvisit2 with an invalid index type                         PASSED
  Testing H5Lvisit2 with an invalid iteration ordering                 PASSED
  Testing H5Lvisit_by_name2 with an invalid location ID                PASSED
  Testing H5Lvisit_by_name2 with an invalid group name                 PASSED
  Testing H5Lvisit_by_name2 with an invalid index type                 PASSED
  Testing H5Lvisit_by_name2 with an invalid iteration ordering         PASSED
  Testing H5Lvisit_by_name2 with an invalid LAPL                       PASSED
  Testing test cleanup                                                 PASSED
Testing link visiting on group with subgroups containing 0 links      
  Testing test setup                                                   PASSED
  Testing H5Lvisit2 by link name in increasing order                   PASSED
  Testing H5Lvisit2 by link name in decreasing order                   PASSED
  Testing H5Lvisit2 by creation order in increasing order              PASSED
  Testing H5Lvisit2 by creation order in decreasing order              PASSED
  Testing H5Lvisit_by_name2 by link name in increasing order           PASSED
  Testing H5Lvisit_by_name2 by link name in decreasing order           PASSED
  Testing H5Lvisit_by_name2 by creation order in increasing order      PASSED
  Testing H5Lvisit_by_name2 by creation order in decreasing order      PASSED
  Testing test cleanup                                                 PASSED

**********************************************
*                                            *
*              API Object Tests              *
*                                            *
**********************************************

Testing object opening                                                
  Testing test setup                                                   PASSED
  Testing H5Oopen on a group                                           PASSED
  Testing H5Oopen on a dataset                                         PASSED
  Testing H5Oopen on a committed datatype                              PASSED
  Testing H5Oopen_by_idx on a group                                    PASSED
  Testing H5Oopen_by_idx on a dataset                                  PASSED
  Testing H5Oopen_by_idx on a committed datatype                       PASSED
  Testing test cleanup                                                 PASSED
Testing object opening with invalid parameters                        
  Testing test setup                                                   PASSED
  Testing H5Oopen with an invalid location ID                          PASSED
  Testing H5Oopen with an invalid object name                          PASSED
  Testing H5Oopen with an invalid LAPL                                 PASSED
  Testing H5Oopen_by_idx with an invalid location ID                   PASSED
  Testing H5Oopen_by_idx with an invalid group name                    PASSED
  Testing H5Oopen_by_idx with an invalid index type                    PASSED
  Testing H5Oopen_by_idx with an invalid iteration order               PASSED
  Testing H5Oopen_by_idx with an invalid LAPL                          PASSED
  Testing H5Oopen_by_token with an invalid location ID                 PASSED
  Testing H5Oopen_by_token with an invalid token                       PASSED
  Testing test cleanup                                                 PASSED
Testing object existence                                              
  Testing test setup                                                   PASSED
  Testing H5Oexists_by_name on a group                                 PASSED
  Testing H5Oexists_by_name on a dataset                               PASSED
  Testing H5Oexists_by_name on a committed datatype                    PASSED
  Testing H5Oexists_by_name for a soft link                            PASSED
  Testing H5Oexists_by_name for a dangling soft link                   PASSED
  Testing test cleanup                                                 PASSED
Testing object existence with invalid parameters                      
  Testing test setup                                                   PASSED
  Testing H5Oexists_by_name with an invalid location ID                PASSED
  Testing H5Oexists_by_name with an invalid object name                PASSED
  Testing H5Oexists_by_name with an invalid LAPL                       PASSED
  Testing test cleanup                                                 PASSED
Testing object info retrieval                                          -SKIP-
Testing object info retrieval with invalid parameters                  -SKIP-
Testing object linking                                                
  Testing test setup                                                   PASSED
  Testing H5Olink an anonymous group                                   PASSED
  Testing H5Olink an anonymous dataset                                 PASSED
  Testing H5Olink an anonymous datatype                                PASSED
  Testing test cleanup                                                 PASSED
Testing object linking with invalid parameters                        
  Testing test setup                                                   PASSED
  Testing H5Olink with an invalid object ID                            PASSED
  Testing H5Olink with an invalid location ID                          PASSED
  Testing H5Olink with an invalid name                                 PASSED
  Testing H5Olink with an invalid LCPL                                 PASSED
  Testing H5Olink with an invalid LAPL                                 PASSED
  Testing test cleanup                                                 PASSED
Testing increment/decrement the reference count of object             
  Testing test setup                                                   PASSED
  Testing H5Oincr_refcount/H5Odecr_refcount on a group                 PASSED
  Testing H5Oincr_refcount/H5Odecr_refcount on a dataset               PASSED
  Testing H5Oincr_refcount/H5Odecr_refcount on a committed datatype    PASSED
  Testing test cleanup                                                 PASSED
Testing object reference count incr./decr. with an invalid parameter  
  Testing H5Oincr_refcount with invalid object ID                      PASSED
  Testing H5Odecr_refcount with invalid object ID                      PASSED
Testing basic object copying                                          
  Testing test setup                                                   PASSED
  Testing H5Ocopy on a group (default copy options)                    PASSED
  Testing H5Ocopy on a dataset (default copy options)                  PASSED
  Testing H5Ocopy on a committed datatype (default copy options)       PASSED
  Testing test cleanup                                                 PASSED
Testing object copying to location where objects already exist        
  Testing test setup                                                   PASSED
  Testing H5Ocopy group to location where group already exists         PASSED
  Testing H5Ocopy dataset to location where dataset already exists     PASSED
  Testing H5Ocopy committed datatype to location where committed datatype already exists PASSED
  Testing test cleanup                                                 PASSED
Testing object copying with H5O_COPY_SHALLOW_HIERARCHY_FLAG flag       PASSED
Testing object copying with H5O_COPY_WITHOUT_ATTR_FLAG flag           
  Testing test setup                                                   PASSED
  Testing H5Ocopy on a group (without attributes)                      PASSED
  Testing H5Ocopy on a dataset (without attributes)                    PASSED
  Testing H5Ocopy on a committed datatype (without attributes)         PASSED
  Testing test cleanup                                                 PASSED
Testing object copying through use of soft links                      
  Testing test setup                                                   PASSED
  Testing H5Ocopy through use of a soft link                           PASSED
  Testing H5Ocopy through use of a dangling soft link                  PASSED
  Testing test cleanup                                                 PASSED
Testing group copying when group contains soft links                  
  Testing test setup                                                   PASSED
  Testing H5Ocopy on group with soft links (soft links not expanded)   PASSED
  Testing H5Ocopy on group with soft links (soft links expanded)       PASSED
  Testing test cleanup                                                 PASSED
Testing object copying between files                                  
  Testing test setup                                                   PASSED
  Testing H5Ocopy on group between different files                     PASSED
  Testing H5Ocopy on dataset between different files                   PASSED
  Testing H5Ocopy on committed datatype between different files        PASSED
  Testing test cleanup                                                 PASSED
Testing object copying with invalid parameters                        
  Testing test setup                                                   PASSED
  Testing H5Ocopy with an invalid source location ID                   PASSED
  Testing H5Ocopy with an invalid source object name                   PASSED
  Testing H5Ocopy with an invalid destination location ID              PASSED
  Testing H5Ocopy with an invalid destination object name              PASSED
  Testing H5Ocopy with an invalid OcpyPL                               PASSED
  Testing H5Ocopy with an invalid LCPL                                 PASSED
  Testing test cleanup                                                 PASSED
Testing object comments                                                -SKIP-
Testing object comments with invalid parameters                        -SKIP-
Testing object visiting                                               
  Testing test setup                                                   PASSED
  Testing H5Ovisit by object name in increasing order                  PASSED
  Testing H5Ovisit by object name in decreasing order                  PASSED
  Testing H5Ovisit by creation order in increasing order               PASSED
  Testing H5Ovisit by creation order in decreasing order               PASSED
  Testing H5Ovisit on a group                                          PASSED
  Testing H5Ovisit on a file ID                                        PASSED
  Testing H5Ovisit on a dataset ID                                     PASSED
  Testing H5Ovisit on a committed datatype ID                          PASSED
  Testing H5Ovisit on an attribute                                     PASSED
  Testing H5Ovisit_by_name by object name in increasing order          PASSED
  Testing H5Ovisit_by_name by object name in decreasing order          PASSED
  Testing H5Ovisit_by_name by creation order in increasing order       PASSED
  Testing H5Ovisit_by_name by creation order in decreasing order       PASSED
  Testing H5Ovisit_by_name on a file ID                                PASSED
  Testing H5Ovisit_by_name on a dataset ID                             PASSED
  Testing H5Ovisit_by_name on a committed datatype ID                  PASSED
  Testing H5Ovisit_by_name on an attribute                             PASSED
  Testing test cleanup                                                 PASSED
Testing object visiting with soft links                               
  Testing test setup                                                   PASSED
  Testing H5Ovisit by object name in increasing order                  PASSED
  Testing H5Ovisit by object name in decreasing order                  PASSED
  Testing H5Ovisit by creation order in increasing order               PASSED
  Testing H5Ovisit by creation order in decreasing order               PASSED
  Testing H5Ovisit_by_name by object name in increasing order          PASSED
  Testing H5Ovisit_by_name by object name in decreasing order          PASSED
  Testing H5Ovisit_by_name by creation order in increasing order       PASSED
  Testing H5Ovisit_by_name by creation order in decreasing order       PASSED
  Testing test cleanup                                                 PASSED
Testing object visiting with invalid parameters                       
  Testing test setup                                                   PASSED
  Testing H5Ovisit with an invalid object ID                           PASSED
  Testing H5Ovisit with an invalid index type                          PASSED
  Testing H5Ovisit with an invalid iteration ordering                  PASSED
  Testing H5Ovisit_by_name with an invalid location ID                 PASSED
  Testing H5Ovisit_by_name with an invalid object name                 PASSED
  Testing H5Ovisit_by_name with an invalid index type                  PASSED
  Testing H5Ovisit_by_name with an invalid iteration ordering          PASSED
  Testing H5Ovisit_by_name with an invalid LAPL                        PASSED
  Testing test cleanup                                                 PASSED
Testing H5Oclose                                                      
  Testing test setup                                                   PASSED
  Testing H5Oclose on a group                                          PASSED
  Testing H5Oclose on a dataset                                        PASSED
  Testing H5Oclose on a committed datatype                             PASSED
  Testing test cleanup                                                 PASSED
Testing H5Oclose with an invalid object ID                             PASSED
Testing H5Oclose invalid objects                                      
  Testing test setup                                                   PASSED
  Testing H5Oclose with an invalid object - file                       PASSED
  Testing H5Oclose with an invalid object - property list              PASSED
  Testing H5Oclose with an invalid object - data space                 PASSED
  Testing H5Oclose with an invalid object - attribute                  PASSED
  Testing test cleanup                                                 PASSED
Testing H5Oflush                                                       -SKIP-
Testing H5Oflush with invalid parameters                               -SKIP-
Testing H5Orefresh                                                     -SKIP-
Testing H5Orefresh with invalid parameters                             -SKIP-

**********************************************
*                                            *
*          API Miscellaneous Tests           *
*                                            *
**********************************************

Testing opening a link without a leading slash                         PASSED
Testing object creation by absolute path                              
  Testing test setup                                                   PASSED
  Testing creation of group using absolute pathname                    PASSED
  Testing creation of dataset using absolute pathname                  PASSED
  Testing creation of committed datatype using absolute pathname       PASSED
  Testing test cleanup                                                 PASSED
Testing absolute vs. relative pathnames                               
  Testing test setup                                                   PASSED
  Testing dataset creation by absolute path from root group            PASSED
  Testing dataset creation by absolute path from non-root group        PASSED
  Testing dataset creation by relative path from root group            -SKIP-
  Testing dataset creation by relative path from non-root group        PASSED
  Testing dataset creation by path with leading '.' from root group    PASSED
  Testing dataset creation by path with leading '.' from non-root group PASSED
  Testing test cleanup                                                 PASSED
Testing creating objects with "." as the name                         
  Testing test setup                                                   PASSED
  Testing invalid creation of group with '.' as name                   PASSED
  Testing invalid creation of dataset with '.' as name                 PASSED
  Testing invalid creation of committed datatype with '.' as name      PASSED
  Testing test cleanup                                                 PASSED
Testing usage of '{', '}' and '\"' symbols in compound field name      PASSED
Testing double init/term correctness                                   -SKIP-

Deleting container file for tests

1081/1142 (94.66%) API tests passed with VOL connector 'native'
0/1142 (0.00%) API tests did not pass with VOL connector 'native'
62/1142 (5.43%) API tests were skipped with VOL connector 'native'
```

</details>

The native VOL run reported 1,080 API passes and 62 skips. None of the executed API cases failed.

| Case | Result |
|---|---|
| `Testing H5Fcreate` | PASS |
| `Testing H5Fcreate with invalid file name` | PASS |
| `Testing H5Fcreate with invalid flags` | PASS |
| `Testing H5Fcreate with invalid FCPL` | PASS |
| `Testing H5Fcreate with H5F_ACC_EXCL/H5F_ACC_TRUNC flag` | PASS |
| `Testing H5Fopen in read-only mode` | PASS |
| `Testing H5Fopen in read-write mode` | PASS |
| `Testing H5Fopen with invalid file name` | PASS |
| `Testing H5Fopen with invalid flags` | PASS |
| `Testing for invalid opening of a non-existent file` | PASS |
| `Testing overlapping file opens` | PASS |
| `Testing test setup` | PASS |
| `Testing invalid creation of group in read-only file` | PASS |
| `Testing invalid creation of dataset in read-only file` | PASS |
| `Testing invalid creation of attribute in read-only file` | PASS |
| `Testing invalid creation of committed datatype in read-only file` | PASS |
| `Testing test cleanup` | PASS |
| `Testing re-open of a file with H5Freopen` | PASS |
| `Testing H5Fclose with an invalid ID` | PASS |
| `Testing test setup` | PASS |
| `Testing file flushing at local scope` | PASS |
| `Testing file flushing at global scope` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Fis_accessible on existing file` | PASS |
| `Testing H5Fis_accessible on non-existing file` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Fget_create_plist` | PASS |
| `Testing H5Fget_access_plist` | PASS |
| `Testing H5Fget_create_plist after re-opening file` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Fget_intent on newly-created file` | PASS |
| `Testing H5Fget_intent for file opened read-only` | PASS |
| `Testing H5Fget_intent for file opened read-write` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Fget_obj_count for files` | PASS |
| `Testing H5Fget_obj_count for groups in single file` | PASS |
| `Testing H5Fget_obj_count for groups` | PASS |
| `Testing H5Fget_obj_count for datatypes` | PASS |
| `Testing H5Fget_obj_count for attributes` | PASS |
| `Testing H5Fget_obj_count for datasets` | PASS |
| `Testing H5Fget_obj_count for all object types in single file` | PASS |
| `Testing H5Fget_obj_count for all object types` | PASS |
| `Testing H5Fget_obj_ids for a singular group` | PASS |
| `Testing test cleanup` | PASS |
| `Testing file mounting/unmounting` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Fget_name using file ID` | PASS |
| `Testing H5Fget_name using non-root group ID` | PASS |
| `Testing H5Fget_name using dataset ID` | PASS |
| `Testing H5Fget_name using attribute ID` | PASS |
| `Testing H5Fget_name using committed datatype ID` | PASS |
| `Testing invalid H5Fget_name using dataspace ID` | PASS |
| `Testing test cleanup` | PASS |
| `Testing creation of group under the root group` | PASS |
| `Testing creation of group under existing group using a relative path` | PASS |
| `Testing H5Gcreate many groups` | PASS |
| `Testing H5Gcreate groups of great depths` | PASS |
| `Testing H5Gcreate group with intermediate group creation` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Gcreate with an invalid loc_id` | PASS |
| `Testing H5Gcreate with an invalid group name` | PASS |
| `Testing H5Gcreate with an invalid LCPL` | PASS |
| `Testing H5Gcreate with an invalid GCPL` | PASS |
| `Testing H5Gcreate with an invalid GAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing creation of anonymous group` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Gcreate_anon with an invalid loc_id` | PASS |
| `Testing H5Gcreate_anon with an invalid GCPL` | PASS |
| `Testing H5Gcreate_anon with an invalid GAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing for invalid opening of a nonexistent group` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Gopen with an invalid loc_id` | PASS |
| `Testing H5Gopen with an invalid group name` | PASS |
| `Testing H5Gopen with an invalid GAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Gclose with an invalid group ID` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Gget_create_plist` | PASS |
| `Testing H5Gget_create_plist after re-opening a group` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing retrieval of group info with H5Gget_info` | PASS |
| `Testing retrieval of group info with H5Gget_info_by_name` | PASS |
| `Testing H5Gget_info_by_idx by creation order in increasing order` | PASS |
| `Testing H5Gget_info_by_idx by creation order in decreasing order` | PASS |
| `Testing H5Gget_info_by_idx by alphabetical order in increasing order` | PASS |
| `Testing H5Gget_info_by_idx by alphabetical order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Gget_info with an invalid loc_id` | PASS |
| `Testing H5Gget_info with an invalid group info pointer` | PASS |
| `Testing H5Gget_info_by_name with an invalid loc_id` | PASS |
| `Testing H5Gget_info_by_name with an invalid group name` | PASS |
| `Testing H5Gget_info_by_name with an invalid group info pointer` | PASS |
| `Testing H5Gget_info_by_name with an invalid LAPL` | PASS |
| `Testing H5Gget_info_by_idx with an invalid loc_id` | PASS |
| `Testing H5Gget_info_by_idx with an invalid group name` | PASS |
| `Testing H5Gget_info_by_idx with an invalid index type` | PASS |
| `Testing H5Gget_info_by_idx with an invalid iteration order` | PASS |
| `Testing H5Gget_info_by_idx with an invalid group info pointer` | PASS |
| `Testing H5Gget_info_by_idx with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Gflush` | PASS |
| `Testing H5Gflush with invalid parameters` | PASS |
| `Testing H5Grefresh` | PASS |
| `Testing H5Grefresh with invalid parameters` | PASS |
| `Testing dataset creation under root group` | PASS |
| `Testing dataset creation under an existing group` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dcreate with an invalid loc_id` | PASS |
| `Testing H5Dcreate with an invalid dataset name` | PASS |
| `Testing H5Dcreate with an invalid datatype` | PASS |
| `Testing H5Dcreate with an invalid dataspace` | PASS |
| `Testing H5Dcreate with an invalid LCPL` | PASS |
| `Testing H5Dcreate with an invalid DCPL` | PASS |
| `Testing H5Dcreate with an invalid DAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing anonymous dataset creation` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dcreate_anon with an invalid loc_id` | PASS |
| `Testing H5Dcreate_anon with an invalid dataset datatype` | PASS |
| `Testing H5Dcreate_anon with an invalid dataset dataspace` | PASS |
| `Testing H5Dcreate_anon with an invalid DCPL` | PASS |
| `Testing H5Dcreate_anon with an invalid DAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing dataset creation with a NULL dataspace` | PASS |
| `Testing dataset creation with a SCALAR dataspace` | PASS |
| `Testing creation of 0-sized dataset` | PASS |
| `Testing dataset creation with random dimension sizes` | PASS |
| `Testing dataset creation with predefined datatypes` | PASS |
| `Testing test setup` | PASS |
| `Testing creation of fixed-size string dataset` | PASS |
| `Testing creation of variable-length string dataset` | PASS |
| `Testing test cleanup` | PASS |
| `Testing dataset creation with compound datatypes` | PASS |
| `Testing dataset creation with enum types` | PASS |
| `Testing dataset creation with array types` | PASS |
| `Testing test setup` | PASS |
| `Testing dataset storage space allocation time property` | PASS |
| `Testing attribute creation order property for DCPL` | PASS |
| `Testing attribute phase change property for DCPL` | PASS |
| `Testing dataset fill time property` | PASS |
| `Testing fill values` | PASS |
| `Testing dataset filters` | PASS |
| `Testing user-defined dataset filters` | PASS |
| `Testing dataset storage layouts` | PASS |
| `Testing object time tracking property for DCPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing creating many datasets` | PASS |
| `Testing H5Dopen` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Dopen with an invalid loc_id` | PASS |
| `Testing H5Dopen with an invalid dataset name` | PASS |
| `Testing H5Dopen with an invalid DAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Dclose with an invalid dataset ID` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dget_type` | PASS |
| `Testing H5Dget_space` | PASS |
| `Testing H5Dget_type after re-opening a dataset` | PASS |
| `Testing H5Dget_space after re-opening a dataset` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dget_type with an invalid dset_id` | PASS |
| `Testing H5Dget_space with an invalid dset_id` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Dget_space_status` | SKIP |
| `Testing H5Dget_space_status with invalid parameters` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Dget_create_plist` | PASS |
| `Testing H5Dget_access_plist` | PASS |
| `Testing H5Dget_create_plist after re-opening a dataset` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Dget_storage_size` | SKIP |
| `Testing H5Dget_storage_size with invalid parameters` | SKIP |
| `Testing H5Dget_chunk_storage_size` | SKIP |
| `Testing H5Dget_chunk_storage_size with invalid parameters` | SKIP |
| `Testing H5Dget_offset` | SKIP |
| `Testing H5Dget_offset with invalid parameters` | SKIP |
| `Testing small read from dataset with H5S_ALL` | PASS |
| `Testing small read from dataset with a hyperslab selection` | PASS |
| `Testing small read from dataset with a point selection` | PASS |
| `Testing small multi read from datasets with H5S_ALL` | PASS |
| `Testing small multi read from datasets with a hyperslab selection` | PASS |
| `Testing small multi read from datasets with point selections` | PASS |
| `Testing point selection I/O with all selection in memory and points in file` | PASS |
| `Testing point selection I/O with points in memory and file (same shape)` | PASS |
| `Testing point selection I/O with points in memory and file (different shape)` | PASS |
| `Testing point selection I/O with hyperslab in memory and points in file` | PASS |
| `Testing point selection I/O with points in memory and hyperslab in file` | PASS |
| `Testing point selection I/O with all selection in memory and points in file with chunking` | PASS |
| `Testing point selection I/O with points in memory and file (same shape) with chunking` | PASS |
| `Testing point selection I/O with points in memory and file (different shape) with chunking` | PASS |
| `Testing point selection I/O with hyperslab in memory and points in file with chunking` | PASS |
| `Testing point selection I/O with points in memory and hyperslab in file with chunking` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dread with an invalid dataset ID` | PASS |
| `Testing H5Dread with an invalid memory datatype` | PASS |
| `Testing H5Dread with an invalid memory dataspace` | PASS |
| `Testing H5Dread with an invalid file dataspace` | PASS |
| `Testing H5Dread with an invalid DXPL` | PASS |
| `Testing H5Dread with an invalid data buffer` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing ASCII character set` | PASS |
| `Testing UTF-8 character set` | PASS |
| `Testing test cleanup` | PASS |
| `Testing small write to dataset with H5S_ALL` | PASS |
| `Testing small write to dataset with a hyperslab selection` | PASS |
| `Testing small write to dataset with a point selection` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dwrite using H5S_ALL then H5Dread` | PASS |
| `Testing H5Dwrite using hyperslab selection then H5Dread` | PASS |
| `Testing H5Dwrite using point selection then H5Dread` | PASS |
| `Testing test cleanup` | PASS |
| `Testing small multi write to datasets with H5S_ALL` | PASS |
| `Testing small multi write to datasets with hyperslab selections` | PASS |
| `Testing small multi write to datasets with point selections` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dwrite_multi using H5S_ALL then H5Dread_multi` | PASS |
| `Testing H5Dwrite_multi using hyperslab selection then H5Dread_multi` | PASS |
| `Testing H5Dwrite_multi using point selection then H5Dread_multi` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dwrite with an invalid dataset ID` | PASS |
| `Testing H5Dwrite with an invalid memory datatype` | PASS |
| `Testing H5Dwrite with an invalid memory dataspace` | PASS |
| `Testing H5Dwrite with an invalid file dataspace` | PASS |
| `Testing H5Dwrite with an invalid DXPL` | PASS |
| `Testing H5Dwrite with an invalid data buffer` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dwrite then H5Dread with H5S_ALL selection` | PASS |
| `Testing H5Dwrite using hyperslab selection then H5Dread` | PASS |
| `Testing H5Dwrite using point selection then H5Dread` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing write then read int from real dataset with H5S_ALL selection` | PASS |
| `Testing write then read int from real dataset with hyperslab selection` | PASS |
| `Testing write then read int from real dataset with point selection` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dwrite then H5Dread with all compound members` | PASS |
| `Testing H5Dread with compound member a` | PASS |
| `Testing H5Dwrite with compound member b then H5Dread with all compound members` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing write and read entire dataspace with integer sequence` | PASS |
| `Testing write and read entire dataspace with float sequence` | PASS |
| `Testing write and read entire dataspace with string sequence` | PASS |
| `Testing write with point selection` | PASS |
| `Testing write with hyperslab selection` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Dset_extent on chunked dataset with unlimited dimensions` | PASS |
| `Testing H5Dset_extent on chunked dataset with fixed dimensions` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dset_extent for data expansion` | PASS |
| `Testing H5Dset_extent for data shrinking` | PASS |
| `Testing H5Dset_extent for data back to the original size` | PASS |
| `Testing H5Dset_extent for data shrink to zero size` | PASS |
| `Testing H5Dset_extent for data expansion back to the original again` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Dset_extent on double dataset handles` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Dset_extent with an invalid dataset layout (compact)` | PASS |
| `Testing H5Dset_extent with an invalid dataset layout (contiguous)` | PASS |
| `Testing H5Dset_extent with an invalid dataset ID` | PASS |
| `Testing H5Dset_extent with NULL dimension pointer` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Dflush` | SKIP |
| `Testing H5Dflush with invalid parameters` | SKIP |
| `Testing H5Drefresh` | SKIP |
| `Testing H5Drefresh with invalid parameters` | SKIP |
| `Testing creation of dataset with single chunk` | PASS |
| `Testing write to dataset with single chunk` | PASS |
| `Testing creation of dataset with multiple chunks` | PASS |
| `Testing write to dataset with multiple chunks using same shaped dataspaces` | PASS |
| `Testing write to dataset with multiple chunks using differently shaped dataspaces` | PASS |
| `Testing several overwrites to dataset with multiple chunks using same shaped dataspaces` | PASS |
| `Testing several overwrites to dataset with multiple chunks using differently shaped dataspaces` | PASS |
| `Testing reading a partial chunk using H5S_ALL for file dataspace` | PASS |
| `Testing reading a partial chunk using a hyperslab selection in file dataspace` | PASS |
| `Testing reading a partial chunk using a point selection in file dataspace` | SKIP |
| `Testing H5Dvlen_get_buf_size` | PASS |
| `Testing creation of a committed datatype` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Tcommit2 with an invalid loc_id` | PASS |
| `Testing H5Tcommit2 with an invalid datatype name` | PASS |
| `Testing H5Tcommit2 with an invalid datatype ID` | PASS |
| `Testing H5Tcommit2 with an invalid LCPL` | PASS |
| `Testing H5Tcommit2 with an invalid TCPL` | PASS |
| `Testing H5Tcommit2 with an invalid TAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing creation of anonymous committed datatype` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Tcommit_anon with an invalid loc_id` | PASS |
| `Testing H5Tcommit_anon with an invalid datatype ID` | PASS |
| `Testing H5Tcommit_anon with an invalid TCPL` | PASS |
| `Testing H5Tcommit_anon with an invalid TAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing inability to re-commit a committed datatype` | PASS |
| `Testing H5Topen2` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Topen2 with an invalid location ID` | PASS |
| `Testing H5Topen2 with an invalid datatype name` | PASS |
| `Testing H5Topen2 with an invalid TAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing re-open of compound datatype` | PASS |
| `Testing re-open of enum datatype` | PASS |
| `Testing reopen of a variable-length datatype` | PASS |
| `Testing reopen of an opaque datatype` | PASS |
| `Testing reopen of an array datatype` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Tclose with an invalid committed datatype ID` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Tget_create_plist` | PASS |
| `Testing H5Tget_create_plist after re-opening committed datatype` | PASS |
| `Testing test cleanup` | PASS |
| `Testing dataset creation with a committed datatype` | PASS |
| `Testing attribute creation with a committed datatype` | PASS |
| `Testing committed datatype deletion` | PASS |
| `Testing resurrecting datatype after deletion` | PASS |
| `Testing H5Tflush` | SKIP |
| `Testing H5Tflush with invalid parameters` | SKIP |
| `Testing H5Trefresh` | SKIP |
| `Testing H5Trefresh with invalid parameters` | SKIP |
| `Testing inability to modify a committed datatype` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Acreate on the root group` | PASS |
| `Testing H5Acreate_by_name on the root group` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Acreate on a dataset` | PASS |
| `Testing H5Acreate_by_name on a dataset` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Acreate on a committed datatype` | PASS |
| `Testing H5Acreate_by_name on a committed datatype` | PASS |
| `Testing test cleanup` | PASS |
| `Testing attribute creation with a NULL dataspace` | PASS |
| `Testing attribute creation with a SCALAR dataspace` | PASS |
| `Testing attribute creation with a space in attribute's name` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Acreate with invalid loc_id` | PASS |
| `Testing H5Acreate with invalid attribute name` | PASS |
| `Testing H5Acreate with an invalid datatype` | PASS |
| `Testing H5Acreate with an invalid dataspace` | PASS |
| `Testing H5Acreate with an invalid ACPL` | PASS |
| `Testing H5Acreate with an invalid AAPL` | PASS |
| `Testing H5Acreate_by_name with an invalid loc_id` | PASS |
| `Testing H5Acreate_by_name with invalid object name` | PASS |
| `Testing H5Acreate_by_name with invalid attribute name` | PASS |
| `Testing H5Acreate_by_name with invalid datatype` | PASS |
| `Testing H5Acreate_by_name with invalid dataspace` | PASS |
| `Testing H5Acreate_by_name with invalid ACPL` | PASS |
| `Testing H5Acreate_by_name with invalid AAPL` | PASS |
| `Testing H5Acreate_by_name with invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aopen` | PASS |
| `Testing H5Aopen_by_name` | PASS |
| `Testing H5Aopen_by_idx by creation order in increasing order` | PASS |
| `Testing H5Aopen_by_idx by creation order in decreasing order` | PASS |
| `Testing H5Aopen_by_idx by alphabetical order in increasing order` | PASS |
| `Testing H5Aopen_by_idx by alphabetical order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aopen with an invalid loc_id` | PASS |
| `Testing H5Aopen with an invalid attribute name` | PASS |
| `Testing H5Aopen with an invalid AAPL` | PASS |
| `Testing H5Aopen_by_name with an invalid loc_id` | PASS |
| `Testing H5Aopen_by_name with an invalid object name` | PASS |
| `Testing H5Aopen_by_name with an invalid attribute name` | PASS |
| `Testing H5Aopen_by_name with an invalid AAPL` | PASS |
| `Testing H5Aopen_by_name with an invalid LAPL` | PASS |
| `Testing H5Aopen_by_idx with an invalid loc_id` | PASS |
| `Testing H5Aopen_by_idx with an invalid object name` | PASS |
| `Testing H5Aopen_by_idx with an invalid index type` | PASS |
| `Testing H5Aopen_by_idx with an invalid iteration order` | PASS |
| `Testing H5Aopen_by_idx with an invalid AAPL` | PASS |
| `Testing H5Aopen_by_idx with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Awrite` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Awrite with an invalid attr_id` | PASS |
| `Testing H5Awrite with an invalid datatype` | PASS |
| `Testing H5Awrite with an invalid data buffer` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Aread` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aread with an invalid attr_id` | PASS |
| `Testing H5Aread with an invalid datatype` | PASS |
| `Testing H5Aread with an invalid read buffer` | PASS |
| `Testing test cleanup` | PASS |
| `Testing reading an empty attribute` | PASS |
| `Testing H5Aclose with an invalid attribute ID` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aget_type` | PASS |
| `Testing H5Aget_space` | PASS |
| `Testing H5Aget_type after re-opening an attribute` | PASS |
| `Testing H5Aget_space after re-opening an attribute` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aget_type with an invalid attr_id` | PASS |
| `Testing H5Aget_space with an invalid attr_id` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aget_create_plist` | PASS |
| `Testing H5Aget_create_plist after re-opening an attribute` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aget_name` | PASS |
| `Testing H5Aget_name_by_idx by creation order in increasing order` | PASS |
| `Testing H5Aget_name_by_idx by creation order in decreasing order` | PASS |
| `Testing H5Aget_name_by_idx by alphabetical order in increasing order` | PASS |
| `Testing H5Aget_name_by_idx by alphabetical order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aget_name with an invalid attr_id` | PASS |
| `Testing H5Aget_name with an invalid name buffer` | PASS |
| `Testing H5Aget_name_by_idx with an invalid loc_id` | PASS |
| `Testing H5Aget_name_by_idx with an invalid object name` | PASS |
| `Testing H5Aget_name_by_idx with an invalid index type` | PASS |
| `Testing H5Aget_name_by_idx with an invalid iteration order` | PASS |
| `Testing H5Aget_name_by_idx with an invalid name buffer` | PASS |
| `Testing H5Aget_name_by_idx with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Aget_storage_size` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Aget_info` | PASS |
| `Testing H5Aget_info_by_name` | PASS |
| `Testing H5Aget_info_by_idx by creation order in increasing order` | PASS |
| `Testing H5Aget_info_by_idx by creation order in decreasing order` | PASS |
| `Testing H5Aget_info_by_idx by alphabetical order in increasing order` | PASS |
| `Testing H5Aget_info_by_idx by alphabetical order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aget_info with an invalid attr_id` | PASS |
| `Testing H5Aget_info with an invalid attribute info pointer` | PASS |
| `Testing H5Aget_info_by_name with an invalid loc_id` | PASS |
| `Testing H5Aget_info_by_name with an invalid object name` | PASS |
| `Testing H5Aget_info_by_name with an invalid attribute name` | PASS |
| `Testing H5Aget_info_by_name with an invalid attribute info pointer` | PASS |
| `Testing H5Aget_info_by_name with an invalid LAPL` | PASS |
| `Testing H5Aget_info_by_idx with an invalid loc_id` | PASS |
| `Testing H5Aget_info_by_idx with an invalid object name` | PASS |
| `Testing H5Aget_info_by_idx with an invalid index type` | PASS |
| `Testing H5Aget_info_by_idx with an invalid iteration order` | PASS |
| `Testing H5Aget_info_by_idx with an invalid attribute info pointer` | PASS |
| `Testing H5Aget_info_by_idx with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Arename` | PASS |
| `Testing H5Arename_by_name` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Arename with an invalid loc_id` | PASS |
| `Testing H5Arename with an invalid old attribute name` | PASS |
| `Testing H5Arename with an invalid new attribute name` | PASS |
| `Testing H5Arename_by_name with an invalid loc_id` | PASS |
| `Testing H5Arename_by_name with an invalid object name` | PASS |
| `Testing H5Arename_by_name with an invalid old attribute name` | PASS |
| `Testing H5Arename_by_name with an invalid new attribute name` | PASS |
| `Testing H5Arename_by_name with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aiterate by attribute name in increasing order` | PASS |
| `Testing H5Aiterate by attribute name in decreasing order` | PASS |
| `Testing H5Aiterate by creation order in increasing order` | PASS |
| `Testing H5Aiterate by creation order in decreasing order` | PASS |
| `Testing H5Aiterate_by_name by attribute name in increasing order` | PASS |
| `Testing H5Aiterate_by_name by attribute name in decreasing order` | PASS |
| `Testing H5Aiterate_by_name by creation order in increasing order` | PASS |
| `Testing H5Aiterate_by_name by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aiterate by attribute name in increasing order` | PASS |
| `Testing H5Aiterate by attribute name in decreasing order` | PASS |
| `Testing H5Aiterate by creation order in increasing order` | PASS |
| `Testing H5Aiterate by creation order in decreasing order` | PASS |
| `Testing H5Aiterate_by_name by attribute name in increasing order` | PASS |
| `Testing H5Aiterate_by_name by attribute name in decreasing order` | PASS |
| `Testing H5Aiterate_by_name by creation order in increasing order` | PASS |
| `Testing H5Aiterate_by_name by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aiterate by attribute name in increasing order` | PASS |
| `Testing H5Aiterate by attribute name in decreasing order` | PASS |
| `Testing H5Aiterate by creation order in increasing order` | PASS |
| `Testing H5Aiterate by creation order in decreasing order` | PASS |
| `Testing H5Aiterate_by_name by attribute name in increasing order` | PASS |
| `Testing H5Aiterate_by_name by attribute name in decreasing order` | PASS |
| `Testing H5Aiterate_by_name by creation order in increasing order` | PASS |
| `Testing H5Aiterate_by_name by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing attribute iteration index saving capability` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Aiterate with an invalid loc_id` | PASS |
| `Testing H5Aiterate with an invalid index type` | PASS |
| `Testing H5Aiterate with an invalid index ordering` | PASS |
| `Testing H5Aiterate_by_name with an invalid loc_id` | PASS |
| `Testing H5Aiterate_by_name with an invalid object name` | PASS |
| `Testing H5Aiterate_by_name with an invalid index type` | PASS |
| `Testing H5Aiterate_by_name with an invalid index ordering` | PASS |
| `Testing H5Aiterate_by_name with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aiterate (native order)` | PASS |
| `Testing H5Aiterate (increasing order)` | PASS |
| `Testing H5Aiterate (decreasing order)` | PASS |
| `Testing H5Aiterate_by_name (native order)` | PASS |
| `Testing H5Aiterate_by_name (increasing order)` | PASS |
| `Testing H5Aiterate_by_name (decreasing order)` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Awrite then H5Aread with all compound members` | PASS |
| `Testing H5Aread with compound member a` | PASS |
| `Testing H5Awrite with compound member b then H5Aread with all compound members` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing ASCII character set` | PASS |
| `Testing UTF-8 character set` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Adelete` | PASS |
| `Testing H5Adelete_by_name` | PASS |
| `Testing H5Adelete_by_idx by creation order in increasing order` | PASS |
| `Testing H5Adelete_by_idx by creation order in decreasing order` | PASS |
| `Testing H5Adelete_by_idx by alphabetical order in increasing order` | PASS |
| `Testing H5Adelete_by_idx by alphabetical order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Adelete with an invalid loc_id` | PASS |
| `Testing H5Adelete with an invalid attribute name` | PASS |
| `Testing H5Adelete_by_name with an invalid loc_id` | PASS |
| `Testing H5Adelete_by_name with an invalid object name` | PASS |
| `Testing H5Adelete_by_name with an invalid attribute name` | PASS |
| `Testing H5Adelete_by_name with an invalid LAPL` | PASS |
| `Testing H5Adelete_by_idx with an invalid loc_id` | PASS |
| `Testing H5Adelete_by_idx with an invalid object name` | PASS |
| `Testing H5Adelete_by_idx with an invalid index type` | PASS |
| `Testing H5Adelete_by_idx with an invalid index ordering` | PASS |
| `Testing H5Adelete_by_idx with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aexists` | PASS |
| `Testing H5Aexists_by_name` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Aexists with an invalid loc_id` | PASS |
| `Testing H5Aexists with invalid attribute name` | PASS |
| `Testing H5Aexists_by_name with an invalid loc_id` | PASS |
| `Testing H5Aexists_by_name with invalid object name` | PASS |
| `Testing H5Aexists_by_name with invalid attribute name` | PASS |
| `Testing H5Aexists_by_name with an invalid link access property list` | PASS |
| `Testing test cleanup` | PASS |
| `Testing duplicated IDs for an attribute` | PASS |
| `Testing creating many attributes` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Oget_info` | PASS |
| `Testing H5Oget_info_by_name` | PASS |
| `Testing H5Oget_info_by_idx` | PASS |
| `Testing test cleanup` | PASS |
| `Testing shared datatype for attributes` | PASS |
| `Testing hard link creation` | PASS |
| `Testing hard link creation with a long name` | PASS |
| `Testing hard link creation of many links` | PASS |
| `Testing test setup` | PASS |
| `Testing usage of H5L_SAME_LOC for first parameter of H5Lcreate_hard` | PASS |
| `Testing usage of H5L_SAME_LOC for third parameter of H5Lcreate_hard` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lcreate_hard with an invalid cur_loc_id` | PASS |
| `Testing H5Lcreate_hard with an invalid cur_name` | PASS |
| `Testing H5Lcreate_hard with an invalid new_loc_id` | PASS |
| `Testing H5Lcreate_hard with an invalid new_name` | PASS |
| `Testing H5Lcreate_hard with an invalid LCPL` | PASS |
| `Testing H5Lcreate_hard with an invalid LAPL` | PASS |
| `Testing H5Lcreate_hard with the invalid same location` | PASS |
| `Testing H5Lcreate_hard across files` | PASS |
| `Testing invalid link existence after previous invalid H5Lcreate_hard calls` | PASS |
| `Testing test cleanup` | PASS |
| `Testing soft link creation to existing object by relative path` | PASS |
| `Testing soft link creation to existing object by absolute path` | PASS |
| `Testing dangling soft link creation to object by relative path` | PASS |
| `Testing dangling soft link creation to object by absolute path` | PASS |
| `Testing soft link creation with a long name` | PASS |
| `Testing soft link creation of many links` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lcreate_soft with an invalid link target` | PASS |
| `Testing H5Lcreate_soft with an invalid link_loc_id` | PASS |
| `Testing H5Lcreate_soft with an invalid link name` | PASS |
| `Testing H5Lcreate_soft with an invalid LCPL` | PASS |
| `Testing H5Lcreate_soft with an invalid LAPL` | PASS |
| `Testing invalid link existence after previous invalid H5Lcreate_soft calls` | PASS |
| `Testing test cleanup` | PASS |
| `Testing external link creation to existing object` | PASS |
| `Testing dangling external link creation` | PASS |
| `Testing Create the first external file to be pointed to` | PASS |
| `Testing Create the second external file to be pointed to` | PASS |
| `Testing Create the third external file to be pointed to` | PASS |
| `Testing Open the file and create the final external link` | PASS |
| `Testing Check the group being created through the external link` | PASS |
| `Testing Create the first external file` | PASS |
| `Testing Create the second external file` | PASS |
| `Testing Open the first file to verify the object being pointed to` | PASS |
| `Testing Open the first file to verify the object being created` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lcreate_external with an invalid file name` | PASS |
| `Testing H5Lcreate_external with an invalid external object name` | PASS |
| `Testing H5Lcreate_external with an invalid link_loc_id` | PASS |
| `Testing H5Lcreate_external with an invalid link name` | PASS |
| `Testing H5Lcreate_external with an invalid LCPL` | PASS |
| `Testing H5Lcreate_external with an invalid LAPL` | PASS |
| `Testing invalid link existence after previous invalid H5Lcreate_external calls` | PASS |
| `Testing test cleanup` | PASS |
| `Testing user-defined link creation` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lcreate_ud with an invalid link location ID` | PASS |
| `Testing H5Lcreate_ud with an invalid link name` | PASS |
| `Testing H5Lcreate_ud with an invalid link type` | PASS |
| `Testing H5Lcreate_ud with an invalid udata pointer` | PASS |
| `Testing H5Lcreate_ud with an invalid LCPL` | PASS |
| `Testing H5Lcreate_ud with an invalid LAPL` | PASS |
| `Testing invalid link existence after previous invalid H5Lcreate_ud calls` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ldelete on hard link` | PASS |
| `Testing H5Ldelete on nested hard link` | PASS |
| `Testing H5Ldelete on soft link` | PASS |
| `Testing H5Ldelete on external link` | PASS |
| `Testing H5Ldelete on user-defined link` | SKIP |
| `Testing H5Ldelete_by_idx on hard link by creation order in increasing order` | PASS |
| `Testing H5Ldelete_by_idx on hard link by creation order in decreasing order` | PASS |
| `Testing H5Ldelete_by_idx on hard link by alphabetical order in increasing order` | PASS |
| `Testing H5Ldelete_by_idx on hard link by alphabetical order in decreasing order` | PASS |
| `Testing H5Ldelete_by_idx on soft link by creation order in increasing order` | PASS |
| `Testing H5Ldelete_by_idx on soft link by creation order in decreasing order` | PASS |
| `Testing H5Ldelete_by_idx on soft link by alphabetical order in increasing order` | PASS |
| `Testing H5Ldelete_by_idx on soft link by alphabetical order in decreasing order` | PASS |
| `Testing H5Ldelete_by_idx on external link by creation order in increasing order` | PASS |
| `Testing H5Ldelete_by_idx on external link by creation order in decreasing order` | PASS |
| `Testing H5Ldelete_by_idx on external link by alphabetical order in increasing order` | PASS |
| `Testing H5Ldelete_by_idx on external link by alphabetical order in decreasing order` | PASS |
| `Testing H5Ldelete_by_idx on user-defined link by creation order in increasing order` | SKIP |
| `Testing H5Ldelete_by_idx on user-defined link by creation order in decreasing order` | SKIP |
| `Testing H5Ldelete_by_idx on user-defined link by alphabetical order in increasing order` | SKIP |
| `Testing H5Ldelete_by_idx on user-defined link by alphabetical order in decreasing order` | SKIP |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ldelete from least-recently created link to most-recently created link` | PASS |
| `Testing H5Ldelete from most-recently created link to least-recently created link` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ldelete with an invalid location ID` | PASS |
| `Testing H5Ldelete with an invalid link name` | PASS |
| `Testing H5Ldelete with an invalid LAPL` | PASS |
| `Testing H5Ldelete_by_idx with an invalid location ID` | PASS |
| `Testing H5Ldelete_by_idx with an invalid group name` | PASS |
| `Testing H5Ldelete_by_idx with an invalid index type` | PASS |
| `Testing H5Ldelete_by_idx with an invalid iteration ordering` | PASS |
| `Testing H5Ldelete_by_idx with an invalid LAPL` | PASS |
| `Testing valid link existence after previous invalid H5Ldelete(_by_idx) calls` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lcopy on hard link (copied link's properties not checked)` | PASS |
| `Testing H5Lcopy on hard link (copied link's properties checked)` | PASS |
| `Testing H5Lcopy on hard link using H5L_SAME_LOC` | PASS |
| `Testing H5Lcopy on soft link (copied link's properties not checked)` | PASS |
| `Testing H5Lcopy on soft link (copied link's properties checked)` | PASS |
| `Testing H5Lcopy on soft link using H5L_SAME_LOC` | PASS |
| `Testing H5Lcopy on external link (copied link's properties not checked)` | PASS |
| `Testing H5Lcopy on external link (copied link's properties checked)` | PASS |
| `Testing H5Lcopy on external link using H5L_SAME_LOC` | PASS |
| `Testing H5Lcopy on user-defined link (copied link's properties not checked)` | SKIP |
| `Testing H5Lcopy on user-defined link (copied link's properties checked)` | SKIP |
| `Testing H5Lcopy on user-defined link using H5L_SAME_LOC` | SKIP |
| `Testing test cleanup` | PASS |
| `Testing H5Lcopy adjusting creation order values for copied links` | SKIP |
| `Testing link copying across files` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Lcopy with an invalid source location ID` | PASS |
| `Testing H5Lcopy with an invalid source name` | PASS |
| `Testing H5Lcopy with an invalid destination location ID` | PASS |
| `Testing H5Lcopy with an invalid destination name` | PASS |
| `Testing H5Lcopy with an invalid LCPL` | PASS |
| `Testing H5Lcopy with an invalid LAPL` | PASS |
| `Testing H5Lcopy with an invalid same location` | PASS |
| `Testing H5Lcopy invalid across files` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lmove on hard link (moved link's properties not checked)` | PASS |
| `Testing H5Lmove on hard link (moved link's properties checked)` | PASS |
| `Testing H5Lmove on hard link using H5L_SAME_LOC` | PASS |
| `Testing H5Lmove to rename hard link without moving it` | PASS |
| `Testing H5Lmove on soft link (moved link's properties not checked)` | PASS |
| `Testing H5Lmove on soft link (moved link's properties checked)` | PASS |
| `Testing H5Lmove on soft link using H5L_SAME_LOC` | PASS |
| `Testing H5Lmove to rename soft link without moving it` | PASS |
| `Testing H5Lmove on external link (moved link's properties not checked)` | PASS |
| `Testing H5Lmove on external link (moved link's properties checked)` | PASS |
| `Testing H5Lmove on external link using H5L_SAME_LOC` | PASS |
| `Testing H5Lmove to rename external link without moving it` | PASS |
| `Testing H5Lmove on user-defined link (moved link's properties not checked)` | SKIP |
| `Testing H5Lmove on user-defined link (moved link's properties checked)` | SKIP |
| `Testing H5Lmove on user-defined link using H5L_SAME_LOC` | SKIP |
| `Testing H5Lmove to rename user-defined link without moving it` | SKIP |
| `Testing test cleanup` | PASS |
| `Testing H5Lmove adjusting creation order values for moved links` | PASS |
| `Testing link moving across files` | SKIP |
| `Testing H5Lmove of all links out of group resets group's maximum link creation order value` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lmove with an invalid source location ID` | PASS |
| `Testing H5Lmove with an invalid source name` | PASS |
| `Testing H5Lmove with an invalid destination location ID` | PASS |
| `Testing H5Lmove with an invalid destination name` | PASS |
| `Testing H5Lmove with an invalid LCPL` | PASS |
| `Testing H5Lmove with an invalid LAPL` | PASS |
| `Testing valid link existence in original group after previous invalid H5Lmove calls` | PASS |
| `Testing H5Lmove with an invalid same location` | PASS |
| `Testing H5Lmove into another file` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lget_val on soft link` | PASS |
| `Testing H5Lget_val on external link` | PASS |
| `Testing H5Lget_val on user-defined link` | SKIP |
| `Testing H5Lget_val_by_idx on soft link by creation order in increasing order` | PASS |
| `Testing H5Lget_val_by_idx on soft link by creation order in decreasing order` | PASS |
| `Testing H5Lget_val_by_idx on soft link by alphabetical order in increasing order` | PASS |
| `Testing H5Lget_val_by_idx on soft link by alphabetical order in decreasing order` | PASS |
| `Testing H5Lget_val_by_idx on external link by creation order in increasing order` | PASS |
| `Testing H5Lget_val_by_idx on external link by creation order in decreasing order` | PASS |
| `Testing H5Lget_val_by_idx on external link by alphabetical order in increasing order` | PASS |
| `Testing H5Lget_val_by_idx on external link by alphabetical order in decreasing order` | PASS |
| `Testing H5Lget_val_by_idx on user-defined link by creation order in increasing order` | SKIP |
| `Testing H5Lget_val_by_idx on user-defined link by creation order in decreasing order` | SKIP |
| `Testing H5Lget_val_by_idx on user-defined link by alphabetical order in increasing order` | SKIP |
| `Testing H5Lget_val_by_idx on user-defined link by alphabetical order in decreasing order` | SKIP |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lget_val with an invalid location ID` | PASS |
| `Testing H5Lget_val with an invalid link name` | PASS |
| `Testing H5Lget_val with an invalid LAPL` | PASS |
| `Testing H5Lget_val_by_idx with an invalid location ID` | PASS |
| `Testing H5Lget_val_by_idx with an invalid group name` | PASS |
| `Testing H5Lget_val_by_idx with an invalid index type` | PASS |
| `Testing H5Lget_val_by_idx with an invalid iteration ordering` | PASS |
| `Testing H5Lget_val_by_idx with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lget_info2 on hard link` | PASS |
| `Testing H5Lget_info2 on soft link` | PASS |
| `Testing H5Lget_info2 on external link` | PASS |
| `Testing H5Lget_info2 on user-defined link` | SKIP |
| `Testing H5Lget_info_by_idx2 on hard link by creation order in increasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on hard link by creation order in decreasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on hard link by alphabetical order in increasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on hard link by alphabetical order in decreasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on soft link by creation order in increasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on soft link by creation order in decreasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on soft link by alphabetical order in increasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on soft link by alphabetical order in decreasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on external link by creation order in increasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on external link by creation order in decreasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on external link by alphabetical order in increasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on external link by alphabetical order in decreasing order` | PASS |
| `Testing H5Lget_info_by_idx2 on user-defined link by creation order in increasing order` | SKIP |
| `Testing H5Lget_info_by_idx2 on user-defined link by creation order in decreasing order` | SKIP |
| `Testing H5Lget_info_by_idx2 on user-defined link by alphabetical order in increasing order` | SKIP |
| `Testing H5Lget_info_by_idx2 on user-defined link by alphabetical order in decreasing order` | SKIP |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lget_info2 with an invalid location ID` | PASS |
| `Testing H5Lget_info2 with an invalid link name` | PASS |
| `Testing H5Lget_info2 with an invalid LAPL` | PASS |
| `Testing H5Lget_info_by_idx2 with an invalid location ID` | PASS |
| `Testing H5Lget_info_by_idx2 with an invalid group name` | PASS |
| `Testing H5Lget_info_by_idx2 with an invalid index type` | PASS |
| `Testing H5Lget_info_by_idx2 with an invalid iteration ordering` | PASS |
| `Testing H5Lget_info_by_idx2 with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lget_name_by_idx on hard link by creation order in increasing order` | PASS |
| `Testing H5Lget_name_by_idx on hard link by creation order in decreasing order` | PASS |
| `Testing H5Lget_name_by_idx on hard link by alphabetical order in increasing order` | PASS |
| `Testing H5Lget_name_by_idx on hard link by alphabetical order in decreasing order` | PASS |
| `Testing H5Lget_name_by_idx on soft link by creation order in increasing order` | PASS |
| `Testing H5Lget_name_by_idx on soft link by creation order in decreasing order` | PASS |
| `Testing H5Lget_name_by_idx on soft link by alphabetical order in increasing order` | PASS |
| `Testing H5Lget_name_by_idx on soft link by alphabetical order in decreasing order` | PASS |
| `Testing H5Lget_name_by_idx on external link by creation order in increasing order` | PASS |
| `Testing H5Lget_name_by_idx on external link by creation order in decreasing order` | PASS |
| `Testing H5Lget_name_by_idx on external link by alphabetical order in increasing order` | PASS |
| `Testing H5Lget_name_by_idx on external link by alphabetical order in decreasing order` | PASS |
| `Testing H5Lget_name_by_idx on user-defined link by creation order in increasing order` | SKIP |
| `Testing H5Lget_name_by_idx on user-defined link by creation order in decreasing order` | SKIP |
| `Testing H5Lget_name_by_idx on user-defined link by alphabetical order in increasing order` | SKIP |
| `Testing H5Lget_name_by_idx on user-defined link by alphabetical order in decreasing order` | SKIP |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lget_name_by_idx with an invalid location ID` | PASS |
| `Testing H5Lget_name_by_idx with an invalid group name` | PASS |
| `Testing H5Lget_name_by_idx with an invalid index type` | PASS |
| `Testing H5Lget_name_by_idx with an invalid iteration ordering` | PASS |
| `Testing H5Lget_name_by_idx with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Literate2 by link name in increasing order` | PASS |
| `Testing H5Literate2 by link name in decreasing order` | PASS |
| `Testing H5Literate2 by creation order in increasing order` | PASS |
| `Testing H5Literate2 by creation order in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in increasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Literate2 by link name in increasing order` | PASS |
| `Testing H5Literate2 by link name in decreasing order` | PASS |
| `Testing H5Literate2 by creation order in increasing order` | PASS |
| `Testing H5Literate2 by creation order in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in increasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Literate2 by link name in increasing order` | PASS |
| `Testing H5Literate2 by link name in decreasing order` | PASS |
| `Testing H5Literate2 by creation order in increasing order` | PASS |
| `Testing H5Literate2 by creation order in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in increasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing link iteration (only user-defined links)` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Literate2 by link name in increasing order` | PASS |
| `Testing H5Literate2 by link name in decreasing order` | PASS |
| `Testing H5Literate2 by creation order in increasing order` | PASS |
| `Testing H5Literate2 by creation order in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in increasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in decreasing order` | PASS |
| `Testing H5Literate2 index-saving capabilities in increasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Literate2 with an invalid group ID` | PASS |
| `Testing H5Literate2 with an invalid index type` | PASS |
| `Testing H5Literate2 with an invalid iteration ordering` | PASS |
| `Testing H5Literate_by_name2 with an invalid location ID` | PASS |
| `Testing H5Literate_by_name2 with an invalid group name` | PASS |
| `Testing H5Literate_by_name2 with an invalid index type` | PASS |
| `Testing H5Literate_by_name2 with an invalid iteration ordering` | PASS |
| `Testing H5Literate_by_name2 with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Literate2 by link name in increasing order` | PASS |
| `Testing H5Literate2 by link name in decreasing order` | PASS |
| `Testing H5Literate2 by creation order in increasing order` | PASS |
| `Testing H5Literate2 by creation order in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in increasing order` | PASS |
| `Testing H5Literate_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Literate_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing link visiting without cycles (only user-defined links)` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing link visiting with cycles (only user-defined links)` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 with an invalid group ID` | PASS |
| `Testing H5Lvisit2 with an invalid index type` | PASS |
| `Testing H5Lvisit2 with an invalid iteration ordering` | PASS |
| `Testing H5Lvisit_by_name2 with an invalid location ID` | PASS |
| `Testing H5Lvisit_by_name2 with an invalid group name` | PASS |
| `Testing H5Lvisit_by_name2 with an invalid index type` | PASS |
| `Testing H5Lvisit_by_name2 with an invalid iteration ordering` | PASS |
| `Testing H5Lvisit_by_name2 with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Lvisit2 by link name in increasing order` | PASS |
| `Testing H5Lvisit2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit2 by creation order in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by link name in decreasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in increasing order` | PASS |
| `Testing H5Lvisit_by_name2 by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Oopen on a group` | PASS |
| `Testing H5Oopen on a dataset` | PASS |
| `Testing H5Oopen on a committed datatype` | PASS |
| `Testing H5Oopen_by_idx on a group` | PASS |
| `Testing H5Oopen_by_idx on a dataset` | PASS |
| `Testing H5Oopen_by_idx on a committed datatype` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Oopen with an invalid location ID` | PASS |
| `Testing H5Oopen with an invalid object name` | PASS |
| `Testing H5Oopen with an invalid LAPL` | PASS |
| `Testing H5Oopen_by_idx with an invalid location ID` | PASS |
| `Testing H5Oopen_by_idx with an invalid group name` | PASS |
| `Testing H5Oopen_by_idx with an invalid index type` | PASS |
| `Testing H5Oopen_by_idx with an invalid iteration order` | PASS |
| `Testing H5Oopen_by_idx with an invalid LAPL` | PASS |
| `Testing H5Oopen_by_token with an invalid location ID` | PASS |
| `Testing H5Oopen_by_token with an invalid token` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Oexists_by_name on a group` | PASS |
| `Testing H5Oexists_by_name on a dataset` | PASS |
| `Testing H5Oexists_by_name on a committed datatype` | PASS |
| `Testing H5Oexists_by_name for a soft link` | PASS |
| `Testing H5Oexists_by_name for a dangling soft link` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Oexists_by_name with an invalid location ID` | PASS |
| `Testing H5Oexists_by_name with an invalid object name` | PASS |
| `Testing H5Oexists_by_name with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing object info retrieval` | SKIP |
| `Testing object info retrieval with invalid parameters` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Olink an anonymous group` | PASS |
| `Testing H5Olink an anonymous dataset` | PASS |
| `Testing H5Olink an anonymous datatype` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Olink with an invalid object ID` | PASS |
| `Testing H5Olink with an invalid location ID` | PASS |
| `Testing H5Olink with an invalid name` | PASS |
| `Testing H5Olink with an invalid LCPL` | PASS |
| `Testing H5Olink with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Oincr_refcount/H5Odecr_refcount on a group` | PASS |
| `Testing H5Oincr_refcount/H5Odecr_refcount on a dataset` | PASS |
| `Testing H5Oincr_refcount/H5Odecr_refcount on a committed datatype` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Oincr_refcount with invalid object ID` | PASS |
| `Testing H5Odecr_refcount with invalid object ID` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ocopy on a group (default copy options)` | PASS |
| `Testing H5Ocopy on a dataset (default copy options)` | PASS |
| `Testing H5Ocopy on a committed datatype (default copy options)` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ocopy group to location where group already exists` | PASS |
| `Testing H5Ocopy dataset to location where dataset already exists` | PASS |
| `Testing H5Ocopy committed datatype to location where committed datatype already exists` | PASS |
| `Testing test cleanup` | PASS |
| `Testing object copying with H5O_COPY_SHALLOW_HIERARCHY_FLAG flag` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ocopy on a group (without attributes)` | PASS |
| `Testing H5Ocopy on a dataset (without attributes)` | PASS |
| `Testing H5Ocopy on a committed datatype (without attributes)` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ocopy through use of a soft link` | PASS |
| `Testing H5Ocopy through use of a dangling soft link` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ocopy on group with soft links (soft links not expanded)` | PASS |
| `Testing H5Ocopy on group with soft links (soft links expanded)` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ocopy on group between different files` | PASS |
| `Testing H5Ocopy on dataset between different files` | PASS |
| `Testing H5Ocopy on committed datatype between different files` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ocopy with an invalid source location ID` | PASS |
| `Testing H5Ocopy with an invalid source object name` | PASS |
| `Testing H5Ocopy with an invalid destination location ID` | PASS |
| `Testing H5Ocopy with an invalid destination object name` | PASS |
| `Testing H5Ocopy with an invalid OcpyPL` | PASS |
| `Testing H5Ocopy with an invalid LCPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing object comments` | SKIP |
| `Testing object comments with invalid parameters` | SKIP |
| `Testing test setup` | PASS |
| `Testing H5Ovisit by object name in increasing order` | PASS |
| `Testing H5Ovisit by object name in decreasing order` | PASS |
| `Testing H5Ovisit by creation order in increasing order` | PASS |
| `Testing H5Ovisit by creation order in decreasing order` | PASS |
| `Testing H5Ovisit on a group` | PASS |
| `Testing H5Ovisit on a file ID` | PASS |
| `Testing H5Ovisit on a dataset ID` | PASS |
| `Testing H5Ovisit on a committed datatype ID` | PASS |
| `Testing H5Ovisit on an attribute` | PASS |
| `Testing H5Ovisit_by_name by object name in increasing order` | PASS |
| `Testing H5Ovisit_by_name by object name in decreasing order` | PASS |
| `Testing H5Ovisit_by_name by creation order in increasing order` | PASS |
| `Testing H5Ovisit_by_name by creation order in decreasing order` | PASS |
| `Testing H5Ovisit_by_name on a file ID` | PASS |
| `Testing H5Ovisit_by_name on a dataset ID` | PASS |
| `Testing H5Ovisit_by_name on a committed datatype ID` | PASS |
| `Testing H5Ovisit_by_name on an attribute` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ovisit by object name in increasing order` | PASS |
| `Testing H5Ovisit by object name in decreasing order` | PASS |
| `Testing H5Ovisit by creation order in increasing order` | PASS |
| `Testing H5Ovisit by creation order in decreasing order` | PASS |
| `Testing H5Ovisit_by_name by object name in increasing order` | PASS |
| `Testing H5Ovisit_by_name by object name in decreasing order` | PASS |
| `Testing H5Ovisit_by_name by creation order in increasing order` | PASS |
| `Testing H5Ovisit_by_name by creation order in decreasing order` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Ovisit with an invalid object ID` | PASS |
| `Testing H5Ovisit with an invalid index type` | PASS |
| `Testing H5Ovisit with an invalid iteration ordering` | PASS |
| `Testing H5Ovisit_by_name with an invalid location ID` | PASS |
| `Testing H5Ovisit_by_name with an invalid object name` | PASS |
| `Testing H5Ovisit_by_name with an invalid index type` | PASS |
| `Testing H5Ovisit_by_name with an invalid iteration ordering` | PASS |
| `Testing H5Ovisit_by_name with an invalid LAPL` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Oclose on a group` | PASS |
| `Testing H5Oclose on a dataset` | PASS |
| `Testing H5Oclose on a committed datatype` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Oclose with an invalid object ID` | PASS |
| `Testing test setup` | PASS |
| `Testing H5Oclose with an invalid object - file` | PASS |
| `Testing H5Oclose with an invalid object - property list` | PASS |
| `Testing H5Oclose with an invalid object - data space` | PASS |
| `Testing H5Oclose with an invalid object - attribute` | PASS |
| `Testing test cleanup` | PASS |
| `Testing H5Oflush` | SKIP |
| `Testing H5Oflush with invalid parameters` | SKIP |
| `Testing H5Orefresh` | SKIP |
| `Testing H5Orefresh with invalid parameters` | SKIP |
| `Testing opening a link without a leading slash` | PASS |
| `Testing test setup` | PASS |
| `Testing creation of group using absolute pathname` | PASS |
| `Testing creation of dataset using absolute pathname` | PASS |
| `Testing creation of committed datatype using absolute pathname` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing dataset creation by absolute path from root group` | PASS |
| `Testing dataset creation by absolute path from non-root group` | PASS |
| `Testing dataset creation by relative path from root group` | SKIP |
| `Testing dataset creation by relative path from non-root group` | PASS |
| `Testing dataset creation by path with leading '.' from root group` | PASS |
| `Testing dataset creation by path with leading '.' from non-root group` | PASS |
| `Testing test cleanup` | PASS |
| `Testing test setup` | PASS |
| `Testing invalid creation of group with '.' as name` | PASS |
| `Testing invalid creation of dataset with '.' as name` | PASS |
| `Testing invalid creation of committed datatype with '.' as name` | PASS |
| `Testing test cleanup` | PASS |
| `Testing usage of '{', '}' and '\"' symbols in compound field name` | PASS |
| `Testing double init/term correctness` | SKIP |

<a id="on-2"></a>

## 2. testhdf5 · 2 passed

Run the core HDF5 regression driver.

```sh
/usr/bin/testhdf5
```

<details>
<summary>Command output · exit 0</summary>

```text

For help use: /usr/bin/testhdf5 -help
Linked with hdf5 version 2.3 release 0
Testing  -- Configure definitions (config) 
Testing  -- H5system routines (h5system) 
Testing  -- Encoding/decoding metadata (metadata) 
Testing  -- Checksum algorithm (checksum) 
Testing  -- Skip Lists (skiplist) 
Testing  -- Reference Counted Strings (refstr) 
Testing  -- Low-Level File I/O (file) 
Testing  -- Generic Object Functions (objects) 
Testing  -- Dataspaces (h5s) 
Testing  -- Dataspace coordinates (coords) 
Testing  -- Shared Object Header Messages (sohm) 
Testing  -- Attributes (attr) 
Testing  -- Selections (select) 
Testing deserialization of malformed serialized selections             PASSED
Testing serialization of hyperslab selection on a scalar extent        PASSED
Testing  -- Time Datatypes (time) 
Testing  -- Deprecated References (ref_deprec) 
Testing  -- References (ref) 
Testing  -- Variable-Length Datatypes (vltypes) 
Testing  -- Variable-Length Strings (vlstrings) 
Testing  -- Group & Attribute Iteration (iterate) 
Testing  -- Array Datatypes (array) 
Testing  -- Generic Properties (genprop) 
Testing  -- UTF-8 Encoding (unicode) 
Testing  -- User-Created Identifiers (id) 
Testing  -- Miscellaneous (misc) 


All tests were successful. 

```

</details>

| Case | Result |
|---|---|
| `Testing deserialization of malformed serialized selections` | PASS |
| `Testing serialization of hyperslab selection on a scalar extent` | PASS |
