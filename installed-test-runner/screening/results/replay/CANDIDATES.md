# 源码包筛选候选清单

**全量输入 6688 包 → 初筛 243 包 → 复核通过 36 包 → 最终纳入 29 包。**

初筛识别构建配置中的测试安装选项；复核确认专门安装配置、实际安装规则和 SPEC 构建入口；结合静态支持库用途、构建检查宏和双架构构建结果确定范围。

复核通过名单中：排除静态支持库 2 包、暂缓 4 包、排除构建失败 1 包。最终范围包括宏修改 26 包和原 SPEC 验证 3 包。

分级：A 为明确安装配置，B 为组合开关，C 为安装目标或路径，D 为框架、夹具及其他相关命中，U 为待复核。

处理顺序：P0 补充复核，P1 宏修改，P2 暂缓，P3 原 SPEC 验证，P4 排除。

| 包 | 输入版本 | 分级 | 优先级 | 处理方式 | 配置/信号 | 源码位置 | 筛选依据 |
|---|---|---|---|---|---|---|---|
| dbus | 1.16.2 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | dbus-1.16.2/cmake/modules/Macros.cmake:102 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| gcab | 1.6 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | gcab-v1.6/meson_options.txt:6 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| gdk-pixbuf | 2.44.6 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | gdk-pixbuf-2.44.6/meson.build:424 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| gimp | 3.2.0 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dfile-plug-ins-test=true | gimp-3.2.0/meson_options.txt:59 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| glib-networking | 2.80.1 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | glib-networking-2.80.1/meson.build:15 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| graphene | 1.10.8 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | graphene-1.10.8/meson.build:460 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| hdf5 | 2.2.0 | A | P1 | 纳入最终 29 包：宏修改通道 | -DHDF5_TEST_API_INSTALL=ON | ./hdf5-2.2.0/CMakeTests.cmake:61 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| ibus | 1.5.33 | A | P1 | 纳入最终 29 包：宏修改通道 | --enable-install-tests | ibus-1.5.33/configure:733 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| json-glib | 1.10.8 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | json-glib-1.10.8/json-glib/tests/meson.build:31 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| kpipewire | 6.8.2 | A | P1 | 纳入最终 29 包：宏修改通道 | -DINSTALL_TESTS=ON | kpipewire-v6.8.2/tests/CMakeLists.txt:43 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| kronosnet | 1.33 | A | P1 | 纳入最终 29 包：宏修改通道 | --enable-install-tests | kronosnet-1.33/Makefile.am:168 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| libdrm | 2.4.134 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstall-test-programs=true | libdrm-2.4.134/meson.build:47 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| libqb | 2.0.9 | A | P1 | 纳入最终 29 包：宏修改通道 | --enable-install-tests | libqb-2.0.9/configure:672 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| libsoup | 3.7.1 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | libsoup-3.7.1/meson.build:419 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| llama-cpp | 0.4.1 | A | P1 | 纳入最终 29 包：宏修改通道 | -DLLAMA_TESTS_INSTALL=ON | llama.cpp-0.4.1/CMakeLists.txt:141 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| mesa | 26.3.1 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstall-intel-gpu-tests=true | mesa-26.3.1/meson.options:515 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| opencv | 5.1.0 | A | P1 | 纳入最终 29 包：宏修改通道 | -DINSTALL_TESTS=ON | opencv-5.1.0/CMakeLists.txt:477 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| pipewire | 1.5.84 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=enabled | pipewire-1.5.84/meson.build:560 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| python-dbus-python | 1.4.0 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true [当前 Meson/Pyproject 构建入口] | dbus-python-1.4.0/Makefile.am:6 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| python-pyside6 | 6.12.0 | A | P1 | 纳入最终 29 包：宏修改通道 | -DINSTALL_TESTS=ON | pyside-setup-everywhere-src-6.12.0/sources/pyside6/tests/QtCore/CMakeLists.txt:84 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| python-torch-ruyiai | 2.15.0~a0+git20260921.%{shortcommit} | A | P1 | 纳入最终 29 包：宏修改通道 | INSTALL_TEST=ON（上游 CMake 选项） | pytorch-6d667e1e03a30da647baea22b06ad3564019d002/CMakeLists.txt:359 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| rtkit | 0.14 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | rtkit-v0.14/meson.build:37 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| signon | 8.61 | A | P1 | 纳入最终 29 包：宏修改通道 | qmake CONFIG+=install_tests | signond-VERSION_8.61/common-project-config.pri:101 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| strace | 6.19 | A | P1 | 纳入最终 29 包：宏修改通道 | --enable-install-tests=yes | strace-6.19/configure:662 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| systemd | 262.2 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstall-tests=true | systemd-262.2/meson.build:356 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| upower | 1.91.1 | A | P1 | 纳入最终 29 包：宏修改通道 | -Dinstalled_tests=true | upower-v1.91.1/meson_options.txt:47 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| bolt | 0.9.11 | A | P2 | 既有宏控制构建期检查，暂缓操作 | -Dinstall-tests=true | bolt-0.9.11/meson.build:100 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 既有 test/tests 宏控制构建期检查，按要求暂缓操作。 |
| libinput | 1.32.0 | A | P2 | 既有宏控制构建期检查，暂缓操作 | -Dinstall-tests=true | libinput-1.32.0/meson.build:160 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 既有 test/tests 宏控制构建期检查，按要求暂缓操作。 |
| python-torch | 2.13.0 | A | P2 | 既有宏控制构建期检查，暂缓操作 | INSTALL_TEST=ON（上游 CMake 选项） | pytorch-v2.13.0/CMakeLists.txt:245 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 既有 test/tests 宏控制构建期检查，按要求暂缓操作。 |
| xdg-desktop-portal | 1.22.1 | A | P2 | 既有宏控制构建期检查，暂缓操作 | -Dinstalled-tests=true | xdg-desktop-portal-1.22.1/meson.build:46 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 既有 test/tests 宏控制构建期检查，按要求暂缓操作。 |
| colord | 1.4.8 | A | P3 | 纳入最终 29 包：原 SPEC 验证通道 | -Dinstalled_tests=true | colord-1.4.8/data/tests/meson.build:1 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| glib | 2.87.1 | A | P3 | 纳入最终 29 包：原 SPEC 验证通道 | -Dinstalled_tests=true | glib-2.87.1/gio/tests/gdbus-object-manager-example/meson.build:56 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| gtk3 | 3.24.51 | A | P3 | 纳入最终 29 包：原 SPEC 验证通道 | -Dinstalled_tests=true | gtk-3.24.51/meson.build:1031 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 |
| SDL2 | 2.32.10 | A | P4 | 已有 test 为静态支持库，排除 | -DSDL_INSTALL_TESTS=ON | SDL-release-2.32.10/CMakeLists.txt:511 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 现有 test 内容提供静态测试支持库，用途为测试支持库，按测试程序安装范围排除。 |
| SDL3 | 3.4.2 | A | P4 | 已有 test 为静态支持库，排除 | -DSDL_INSTALL_TESTS=ON | SDL3-3.4.2/CMakeLists.txt:398 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 现有 SDL3-test 提供 libSDL3_test.a 静态测试支持库，用途为测试支持库，按测试程序安装范围排除。 |
| ada | 4.0.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | ada-4.0.0/CMakeLists.txt:37 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| amdsmi | 7.2.4 | B | P4 | 范围审查拒绝 | INSTALL_GTEST | amdsmi-rocm-7.2.4/tests/amd_smi_test/CMakeLists.txt:1 | 上游通过 BUILD_TESTS 联动编译与安装，归为组合开关。 |
| aom | 3.13.3 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | aom/third_party/googletest/src/CMakeLists.txt:28 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| appstream | 1.2.1 | D | P4 | 范围审查拒绝 | installed-tests | appstream-1.2.1/tests/installed-tests/meson.build:13 | 源码有 installed-tests 路径，但当前版本无专门安装测试配置项；路径命中不构成候选。 |
| appstream-glib | 0.8.3 | D | P4 | 范围审查拒绝 | installed-tests | appstream-glib-0.8.3/data/installed-tests/meson.build:13 | 所读 installed-tests 数据/元数据安装不受测试安装配置控制；路径和无条件安装规则本身不足以证明存在所需配置。 |
| arrow | 24.0.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | arrow-apache-arrow-24.0.0/cpp/cmake_modules/ThirdpartyToolchain.cmake:2439 | 命中一处无条件安装开发测试头文件，以及未被本 SPEC 构建的 R 子项目；当前 cpp 构建入口未提供对应专门测试安装开关。 |
| assimp | 6.0.5 | D | P4 | 范围审查拒绝 | install_test | assimp/contrib/draco/src/draco/tools/install_test/CMakeLists.txt:16 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| augeas | 1.14.1 | D | P4 | 范围审查拒绝 | install-dist_lenstestDATA | augeas-1.14.1/Makefile.in:1797 | dist_lenstest_DATA 无条件安装 lens 测试数据；lenstestdir 是固定布局，没有独立测试安装配置。 |
| autoconf | 2.72 | D | P4 | 范围审查拒绝 | install-dist_autotestlibDATA | autoconf-2.72/Makefile.in:1335 | autotestlib 是 Autoconf 对外提供的 Autotest 功能库；生成的 install-dist_autotestlibDATA 目标不是安装自身测试的配置。 |
| autoconf-archive | 2024.10.16 | D | P4 | 范围审查拒绝 | installcheck-autotest | autoconf-archive-2024.10.16/m4/ax_gnu_autotest.m4:124 | AX_GNU_AUTOTEST_INSTALLCHECK_FLAGS 是 Autotest 安装验证支持宏，不安装该软件自身的测试套件。 |
| automake | 1.18.1 | D | P4 | 范围审查拒绝 | install-sh-unittests | automake-1.18.1/Makefile.in:1495 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| bash-completion | 2.17.0 | D | P4 | 范围审查拒绝 | test_installpkg | bash-completion-2.17.0/test/t/Makefile.am:266 | 命中为测试用例或夹具的名称，未形成可启用的测试安装配置。 |
| bluez | 5.86 | D | P4 | 范围审查拒绝 | install-testSCRIPTS | bluez-5.86/Makefile.in:6471 | install-testSCRIPTS 是 Automake 生成目标；上游 testing 配置编译并安装测试工具，未提供独立测试安装配置。 |
| boost | 1.89.0 | D | P4 | 范围审查拒绝 | cmake_install_test | boost_1_89_0/libs/array/test/cmake_install_test/CMakeLists.txt:7 | 相关 CMake 工程通过 find_package 验证已安装 Boost 或 add_subdirectory 用法，不安装 Boost 自身测试程序。 |
| buddy-mlir | 0.1.4 | D | P4 | 范围审查拒绝 | install-c-index-test | llvm-project-f346011a7ac59144fe085e0bc029cb24835f7a69/clang/tools/c-index-test/CMakeLists.txt:76 | LIBOMPTEST_INSTALL_COMPONENTS 安装 ompTest 框架库、头文件与包配置；其单元测试另由 BUILD_UNITTESTS 控制，不是安装 LLVM 自身测试套件。 |
| calamares | 3.4.2 | D | P4 | 范围审查拒绝 | netinstalltest | calamares-3.4.2/src/modules/netinstall/CMakeLists.txt:26 | 命中为验证安装器、插件安装或系统自动安装行为的用例名称；没有安装这些测试用例的专门配置。 |
| calico | 3.32.0 | D | P4 | 范围审查拒绝 | # Install test | calico-3.32.0/cni-plugin/Makefile:273 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| cbc | 2.10.13 | D | P4 | 范围审查拒绝 | OSITESTS_CFLAGS_INSTALLED | Cbc-releases-2.10.13/Cbc/Makefile.in:353 | OSITESTS_*_INSTALLED 与 osi-unittests-uninstalled.pc 指向 Osi 测试框架的链接参数及开发元数据；不是安装本软件测试程序的配置。 |
| ceph | 21.3.0+git20261027.%{shortcommit} | D | P4 | 范围审查拒绝 | INSTALL_GTEST | ceph-86c0b88b685225074d38441539c0b842cb38cf8e/src/CMakeLists.txt:872 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| clamav | 1.5.5 | D | P4 | 范围审查拒绝 | test_install | clamav-1.5.5/unit_tests/CMakeLists.txt:493 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| clang-wrap | 0+git20261113.6f3e8e4 | D | P4 | 范围审查拒绝 | .PHONY: all build install install-binaries install-links clean-install test clippy fmt-check | clang-wrap-6f3e8e4fa3c2485f18f73cbf2a7e8156c184db76/Makefile:11 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| cli11 | 2.6.2 | D | P4 | 范围审查拒绝 | CLI11_INSTALL_PACKAGE_TESTS | CLI11-2.6.2/tests/CMakeLists.txt:128 | module-include-test 是模块头文件包含测试名称。 |
| cloud-init | 25.3 | D | P4 | 范围审查拒绝 | test_cc_install_hotplug | cloud-init-25.3/pyproject.toml:118 | 命中为验证安装器、插件安装或系统自动安装行为的用例名称；没有安装这些测试用例的专门配置。 |
| clp | 1.17.11 | D | P4 | 范围审查拒绝 | OSITESTS_CFLAGS_INSTALLED | Clp-releases-1.17.11/Clp/Makefile.in:289 | OSITESTS_*_INSTALLED 与 osi-unittests-uninstalled.pc 指向 Osi 测试框架的链接参数及开发元数据；不是安装本软件测试程序的配置。 |
| cmake | 4.4.5 | D | P4 | 范围审查拒绝 | TEST_BEFORE_INSTALL | cmake-4.4.5/Modules/ExternalProject.cmake:823 | 在 CTest 构建树中把 CMake 安装到临时目录并验证安装，不是把 CMake 自身测试套件安装进 RPM。；CMake_TEST_INSTALL 测试软件安装过程，不安装测试套件。 |
| cockpit | 364 | C | P4 | 范围审查拒绝 | install-tests | cockpit-364/Makefile.in:6019 | 上游提供显式安装目标或安装钩子；仅提供安装目标，缺少专门的测试安装配置项。 |
| cpp-httplib | 0.63.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | cpp-httplib-0.63.0/test/CMakeLists.txt:17 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| crc32c | 1.1.2 | D | P4 | 范围审查拒绝 | install_gtest | crc32c-1.1.2/CMakeLists.txt:314 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| cunit | 2.1.3 | B | P4 | 范围审查拒绝 | INSTALL_TEST_DIR | CUnit-2.1-3/CUnit/Sources/Test/Jamfile:102 | 上游通过 test 联动编译与安装，归为组合开关。 |
| curl-impersonate-chrome | 0.7.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | boringssl-d24a38200fef19150eef00cad35b138936c08767/third_party/googletest/CMakeLists.txt:20 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| discover | 6.8.2 | D | P4 | 范围审查拒绝 | test_search_install_uninstall | discover-v6.8.2/appiumtests/CMakeLists.txt:23 | 命中为验证安装器、插件安装或系统自动安装行为的用例名称；没有安装这些测试用例的专门配置。 |
| dkms | 3.2.2 | D | P4 | 范围审查拒绝 | dkms_noautoinstall_test | dkms-3.2.2/test/dkms_noautoinstall_test-1.0/Makefile:1 | 命中为测试用例或夹具的名称，未形成可启用的测试安装配置。 |
| docbook-style-dsssl | 1.79 | D | P4 | 范围审查拒绝 | install-test | SPECS/docbook-style-dsssl/docbook-style-dsssl.Makefile:42 | 命中为下游本地 Makefile 中注释掉的 install-test 目标；没有上游测试安装配置。 |
| doctest | 2.5.2 | D | P4 | 范围审查拒绝 | DOCTEST_NO_INSTALL | doctest-2.5.2/CMakeLists.txt:18 | 控制 doctest 测试框架本身的安装，不是安装用户软件的测试用例。 |
| dotnet10.0 | 10.0.112 | D | P4 | 范围审查拒绝 | test-install | dotnet-10.0.112/src/arcade/src/Microsoft.DotNet.Arcade.Sdk/tools/Version.BeforeCommonTargets.targets:44 | paltests_install 是构建组件/安装目标，另有 MSI 安装行为验证说明；未提供专门的独立测试安装配置。 |
| draco | 1.5.7 | D | P4 | 范围审查拒绝 | install_test | draco-1.5.7/src/draco/tools/install_test/CMakeLists.txt:16 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| dropbear | 2026.91 | D | P4 | 范围审查拒绝 | install_test | dropbear-2026.91/libtomcrypt/makefile_include.mk:431 | install_test 来自随附 libtomcrypt 的 Make 目标，不是 Dropbear 自身的测试安装配置。 |
| efi-rpm-macros | 5 | D | P4 | 范围审查拒绝 | .PHONY : default all clean install test-archive bumpver tag archive | efi-rpm-macros-5/Makefile:119 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| efivar | 39 | D | P4 | 范围审查拒绝 | .PHONY: clean deps install test | efivar-39/src/Makefile:162 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| elfutils | 0.196 | D | P4 | 范围审查拒绝 | installed_TESTS_ENVIRONMENT | elfutils-0.196/tests/Makefile.am:764 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| exiv2 | 0.28.9 | D | P4 | 范围审查拒绝 | if ( NOT ${target} MATCHES ".*test.*")                                # don't install tests | exiv2-0.28.9/samples/CMakeLists.txt:44 | 所读规则明确不安装相关测试目标；没有可仅通过宏启用的上游测试安装配置。 |
| fast_float | 8.2.5 | D | P4 | 范围审查拒绝 | test_install | fast_float-8.2.5/tests/installation_tests/find/CMakeLists.txt:3 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| firebird | 5.0.4 | D | P4 | 范围审查拒绝 | install_test | Firebird-5.0.4.1812-0-source/extern/libtomcrypt/makefile_include.mk:431 | 命中来自 extern/libtomcrypt 的安装目标及 re2 的安装验证工程；不控制 Firebird 自身测试的安装。 |
| firefox | 159.0 | D | P4 | 范围审查拒绝 | installation_dir_layout_test | firefox-159.0/browser/app/installation_dir_layout/tests/gtest/moz.build:11 | 当前 Linux 构建配置中未发现专门测试安装配置；命中来自内嵌依赖、安装器行为测试，以及 Android Gradle 安装测试 APK 的运行目标。已复查 moz.build/moz.configure。 |
| firewalld | 2.4.1 | D | P4 | 范围审查拒绝 | install-dist_testsuiteSCRIPTS | firewalld-2.4.1/src/tests/Makefile.in:372 | src/tests/Makefile.am 无条件安装 testsuite 脚本和数据，configure.ac 没有对应的专门安装配置；不能仅通过现成开关控制。 |
| fwupd | 2.1.8 | B | P4 | 范围审查拒绝 | installed_test_datadir | fwupd-2.1.8/data/device-tests/meson.build:3 | 上游通过 tests 联动编译与安装，归为组合开关。 |
| gawk | 5.4.0 | D | P4 | 范围审查拒绝 | # N.B. Becaues we are not installing testext, we must specify -rpath in | gawk-5.4.0/extension/Makefile.am:109 | 所读规则明确不安装相关测试目标；没有可仅通过宏启用的上游测试安装配置。 |
| gcc16 | 16.2.0 | D | P4 | 范围审查拒绝 | install-toolexeclibgotestingDATA | gcc-16.2.0/libgo/Makefile.in:2216 | install-go-testingDATA 安装 libgo 的生产 testing 标准库数据，不是 GCC 测试套件的安装开关。 |
| gdal | 3.13.1 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | gdal-3.13.1/autotest/cpp/CMakeLists.txt:57 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| gettext | 1.0 | D | P4 | 范围审查拒绝 | install-tests | gettext-1.0/gettext-runtime/Makefile.am:29 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| ghostscript | 10.07.1 | D | P4 | 范围审查拒绝 | test_install | ghostscript-10.07.1/zlib/contrib/blast/test/CMakeLists.txt:13 | 命中的 ZLIB_TESTZLIB_INSTALL 来自内置 zlib 测试工具，并非 Ghostscript 自身安装测试套件的开关。 |
| glibc | 2.44+git20261107.c5c6fc6f449d | D | P4 | 范围审查拒绝 | test-installation | glibc-mirror/Makefile:118 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| go-github-apache-arrow-go-arrow | 0+git20260107.bc21918 | D | P4 | 范围审查拒绝 | GTEST_INSTALL_NAME_DIR | arrow-bc219186db40ec6966eab91ee2dec24b2ebcfca1/cpp/cmake_modules/ThirdpartyToolchain.cmake:1739 | PYARROW_INSTALL_TESTS 属于同一源码归档的 Python 子项目；本 SPEC 构建 Go 模块，不能用于当前构建入口。当前 python-pyarrow 使用不同版本，不能借用这个证据。 |
| go-github-datadog-go-sqllexer | 0.2.4 | D | P4 | 范围审查拒绝 | .PHONY: build clean install test help | go-sqllexer-0.2.4/Makefile:1 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| go-github-gogo-protobuf | 1.3.2 | D | P4 | 范围审查拒绝 | all: clean install regenerate install tests errcheck vet | protobuf-1.3.2/Makefile:39 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| go-github-openshift-api | 0+git20260817.264e80a | D | P4 | 范围审查拒绝 | install-test-deps | api-264e80a2b6e74bdab2212839a617974aa378d2e3/tools/vendor/github.com/securego/gosec/v2/Makefile:25 | 命中用于安装测试依赖或创建开发测试环境；没有控制本软件测试载荷安装的上游配置。 |
| go-github-planetscale-vtprotobuf | 0.6.1+git20260721.0393e58 | D | P4 | 范围审查拒绝 | .PHONY: install test gen-conformance gen-include gen-wkt genall bin/protoc-gen-go bin/protoc-gen-go-vtproto | vtprotobuf-0393e58bdf106fe0347e554d272a8f2c84d12461/Makefile:4 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| go-github-planetscale-vtprotobuf-v0.4 | 0.4.0 | D | P4 | 范围审查拒绝 | .PHONY: install test gen-conformance gen-include genall | vtprotobuf-0.4.0/Makefile:4 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| go-github-wcharczuk-go-chart | 2.1.2 | D | P4 | 范围审查拒绝 | all: new-install test | go-chart-2.1.2/Makefile:1 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| gobject-introspection | 1.86.0 | D | P4 | 范围审查拒绝 | 'Install test libraries': install, | gobject-introspection-1.86.0/gobject-introspection-tests/meson.build:221 | 独立 gobject-introspection-tests 工程的 install_dir 只安装测试夹具库与 typelibs；根工程的测试源码安装也不是专门开关，不形成可选的完整测试套件安装。 |
| gperftools | 2.18.1 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | gperftools-2.18.1/vendor/googletest/CMakeLists.txt:20 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| grpc | 1.85.3 | D | P4 | 范围审查拒绝 | cpp_distribtest_cmake_module_install_linux | grpc-1.85.3/tools/bazelify_tests/test/BUILD:183 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| gstreamer-plugins-base | 1.27.50 | D | P4 | 范围审查拒绝 | installed_tests | gst-plugins-base-1.27.50/ext/gl/meson.build:113 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| gtest | 1.17.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | googletest-1.17.0/CMakeLists.txt:20 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| hipblas | 7.2.4 | D | P4 | 范围审查拒绝 | GTEST_INSTALL_ROOT | hipBLAS-rocm-7.2.4/deps/external-gtest.cmake:112 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| hipblas-common | 7.2.4 | D | P4 | 范围审查拒绝 | installation-tests | hipBLAS-common-rocm-7.2.4/tests/CMakeLists.txt:28 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| hipblaslt | 7.2.4 | D | P4 | 范围审查拒绝 | GTEST_INSTALL_ROOT | hipblaslt/deps/external-gtest.cmake:117 | 当前版本的 hipblaslt-test 编译及安装共同受 HIPBLASLT_BUILD_TESTING/BUILD_TESTING 控制；无独立测试安装配置。 |
| hipcub | 7.2.4 | B | P4 | 范围审查拒绝 | INSTALL_GTEST | hipcub/cmake/Dependencies.cmake:312 | 上游通过 BUILD_TEST 联动编译与安装，归为组合开关。 |
| hipfft | 7.2.4 | D | P4 | 范围审查拒绝 | GTEST_INSTALL_ROOT | hipfft/deps/external-gtest.cmake:116 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| hiprand | 7.2.4 | B | P4 | 范围审查拒绝 | DINSTALL_GTEST | hiprand/cmake/Dependencies.cmake:99 | 上游通过 BUILD_TEST 联动编译与安装，归为组合开关。 |
| hipsolver | 7.2.4 | D | P4 | 范围审查拒绝 | GTEST_INSTALL_ROOT | hipSOLVER-rocm-7.2.4/deps/external-gtest.cmake:117 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| hipsparse | 7.2.4 | D | P4 | 范围审查拒绝 | GTEST_INSTALL_ROOT | hipSPARSE-rocm-7.2.4/deps/external-gtest.cmake:117 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| hipsparselt | 7.2.4 | B | P4 | 范围审查拒绝 | hipsparselt_test_install_program | hipsparselt/clients/test/CMakeLists.txt:58 | 上游通过 HIPSPARSELT_BUILD_TESTING 联动编译与安装，归为组合开关。 |
| iperf | 3.21 | D | P4 | 范围审查拒绝 | noinst_PROGRAMS         = t_timer t_units t_uuid t_api t_auth iperf3_profile   # Build, but don't install the test programs and a profiled version of iperf3 | iperf-3.21/src/Makefile.am:4 | 所读规则明确不安装相关测试目标；没有可仅通过宏启用的上游测试安装配置。 |
| kata-containers | 4.2.0 | D | P4 | 范围审查拒绝 | test-install | ./vendor/lz4-sys/liblz4/Makefile:103 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| kexec-tools | 2.0.32 | D | P4 | 范围审查拒绝 | UNINSTALL_KEXEC_TEST | kexec-tools-2.0.32/Makefile.in:192 | UNINSTALL_KEXEC_TEST 是 kexec_test 工具的卸载规则，不是可启用的测试安装配置。 |
| kf6-extra-cmake-modules | 6.31.0 | D | P4 | 范围审查拒绝 | TEST_MODULES_INSTALL_DIR | extra-cmake-modules-v6.31.0-2958379fb49c71129f119ec17f88df0b5ea21550/CMakeLists.txt:45 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| kf6-knewstuff | 6.31.0 | D | P4 | 范围审查拒绝 | installationtest | knewstuff-6.31.0/autotests/core/CMakeLists.txt:14 | 命中为验证安装器、插件安装或系统自动安装行为的用例名称；没有安装这些测试用例的专门配置。 |
| leveldb | 1.23 | D | P4 | 范围审查拒绝 | install_gtest | leveldb-1.23/CMakeLists.txt:294 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| libbytesize | 2.12 | D | P4 | 范围审查拒绝 | @which ansible-playbook >/dev/null 2>&1 \|\| ( echo "Please install Ansible to install testing dependencies"; exit 1 ) | libbytesize-2.12/Makefile.am:38 | 命中用于安装测试依赖或创建开发测试环境；没有控制本软件测试载荷安装的上游配置。 |
| libiberty | 16.1.0 | D | P4 | 范围审查拒绝 | install-toolexeclibgotestingDATA | gcc-16.1.0/libgo/Makefile.in:2216 | 同归档 libgo 的 install-go-testingDATA 命中为生产 testing 标准库；当前 libiberty 构建入口也未使用该组件。 |
| libiconv | 1.19 | D | P4 | 范围审查拒绝 | install-tests | libiconv-1.19/Makefile.in:40 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| libmodulemd | 2.15.2 | D | P4 | 范围审查拒绝 | test_installed_lib | modulemd-2.15.2/meson.build:223 | 从构建树测试已安装的 libmodulemd，不是把测试程序安装进 RPM。 |
| libosinfo | 1.12.0 | D | P4 | 范围审查拒绝 | test-install-script | libosinfo-1.12.0/tests/meson.build:38 | 命中为测试用例或夹具的名称，未形成可启用的测试安装配置。 |
| libplasma | 6.8.2 | D | P4 | 范围审查拒绝 | # Don't install test applets | libplasma-v6.8.2/autotests/applet/CMakeLists.txt:1 | 所读规则明确不安装相关测试目标；没有可仅通过宏启用的上游测试安装配置。 |
| libtomcrypt | 1.18.2 | C | P4 | 范围审查拒绝 | install_test | libtomcrypt-1.18.2/makefile_include.mk:431 | 上游提供显式安装目标或安装钩子；仅提供安装目标，缺少专门的测试安装配置项。 |
| libtool | 2.5.4 | D | P4 | 范围审查拒绝 | testsuite_deps_uninstalled | libtool-2.5.4/Makefile.am:787 | testsuite_deps_uninstalled 是 check-local 使用的构建目录依赖列表；不控制测试安装。 |
| libunistring | 1.4.2 | D | P4 | 范围审查拒绝 | install-tests | libunistring-1.4.2/Makefile.am:22 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| liburing | 2.15 | C | P4 | 范围审查拒绝 | install-tests | liburing-liburing-2.15/Makefile:74 | 上游提供显式安装目标或安装钩子；仅提供安装目标，缺少专门的测试安装配置项。 |
| libvpx | 1.15.2 | D | P4 | 范围审查拒绝 | # Install test sources only if codec source is included | libvpx/libs.mk:705 | 安装测试源码的注释属于通用源码安装逻辑；不是安装可运行测试程序的专门配置。 |
| libwebsockets | 4.5.8 | B | P4 | 范围审查拒绝 | # Install test apps. | libwebsockets-4.5.8/test-apps/CMakeLists.txt:235 | 上游通过 LWS_WITHOUT_TESTAPPS 联动编译与安装，归为组合开关。 |
| libx86emu | 3.7 | D | P4 | 范围审查拒绝 | .PHONY: all shared install test demo clean | libx86emu-3.7/Makefile:27 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| libxmlb | 0.3.24 | B | P4 | 范围审查拒绝 | installed_test_datadir | libxmlb-0.3.24/data/meson.build:7 | 上游通过 tests 联动编译与安装，归为组合开关。 |
| lief | 1.0.0 | D | P4 | 范围审查拒绝 | _TEST_INSTALL_PREFIX | LIEF-1.0.0/tests/CMakeLists.txt:66 | _TEST_INSTALL_PREFIX 用于测试辅助动态库的生成/查找；所读规则未证明它控制把本项目测试载荷安装到系统。 |
| linux | 7.3.6 | C | P4 | 范围审查拒绝 | kselftest-install | linux-7.3.6/Makefile:1905 | 上游提供 kselftest-install/selftests_install 目标和安装目的地变量；未提供专门的专门安装开关，目标类能力单列而不改 SPEC。 |
| linux-headers | 7.3.5 | C | P4 | 范围审查拒绝 | kselftest-install | linux-7.3.5/Makefile:1904 | 上游提供 kselftest-install/selftests_install 目标和安装目的地变量；未提供专门的专门安装开关，目标类能力单列而不改 SPEC。 |
| linux-lts | 6.18.65 | C | P4 | 范围审查拒绝 | kselftest-install | linux-6.18.65/Makefile:1745 | 上游提供 kselftest-install/selftests_install 目标和安装目的地变量；未提供专门的专门安装开关，目标类能力单列而不改 SPEC。 |
| linux-lts-kmhv2 | 6.18.38 | C | P4 | 范围审查拒绝 | kselftest-install | linux-6.18.38/Makefile:1736 | 上游提供 kselftest-install/selftests_install 目标和安装目的地变量；未提供专门的专门安装开关，目标类能力单列而不改 SPEC。 |
| llvm-snapshot | 24.0.0~git20261109.b1de84e | D | P4 | 范围审查拒绝 | install-c-index-test | llvm-project-b1de84ea1aa8c686639f4c0144e045e4a2a12510/clang/tools/c-index-test/CMakeLists.txt:76 | LIBOMPTEST_INSTALL_COMPONENTS 安装 ompTest 框架库、头文件与包配置；其单元测试另由 BUILD_UNITTESTS 控制，不是安装 LLVM 自身测试套件。 |
| llvm22 | 22.1.8 | D | P4 | 范围审查拒绝 | install-c-index-test | llvm-project-22.1.8.src/clang/tools/c-index-test/CMakeLists.txt:60 | LIBOMPTEST_INSTALL_COMPONENTS 安装 ompTest 框架库、头文件与包配置；其单元测试另由 BUILD_UNITTESTS 控制，不是安装 LLVM 自身测试套件。 |
| llvm23 | 23.1.5 | D | P4 | 范围审查拒绝 | install-c-index-test | llvm-project-23.1.5.src/clang/tools/c-index-test/CMakeLists.txt:67 | LIBOMPTEST_INSTALL_COMPONENTS 安装 ompTest 框架库、头文件与包配置；其单元测试另由 BUILD_UNITTESTS 控制，不是安装 LLVM 自身测试套件。 |
| ltp | 20260529 | D | P4 | 范围审查拒绝 | INSTALL_TESTCASE_BIN_TARGETS | ltp-full-20260529/testcases/open_posix_testsuite/bin/Makefile:12 | 该软件本身是测试套件，命中普通 install/test 目标；未提供专门的软件自身可选测试安装开关。 |
| lua-json | 1.3.5 | D | P4 | 范围审查拒绝 | .PHONY: all clean check $(DISTOPS) distcheck install test-env test-matrix | luajson-1.3.5/Makefile:6 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| lvm2 | 2.03.35 | C | P4 | 范围审查拒绝 | installed_testsuite | LVM2.2.03.35/test/Makefile.in:321 | installed_testsuite 是生成已安装测试脚本时写入的运行标记；并非用户可设置的测试安装配置开关。 |
| lxc | 7.0.0 | B | P4 | 范围审查拒绝 | description: 'build and install tests') | lxc-7.0.0/meson_options.txt:75 | 上游通过 tests 联动编译与安装，归为组合开关。 |
| lz4 | 1.10.0 | D | P4 | 范围审查拒绝 | test-install | lz4-1.10.0/Makefile:103 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| magic_enum | 0.9.8 | D | P4 | 范围审查拒绝 | MAGIC_ENUM_OPT_TEST_INSTALLED_VERSION | CMakeLists.txt:30 | 在构建目录测试系统已安装的 magic_enum，不负责安装测试程序。；在构建目录通过 pkg-config 查找已安装的 magic_enum 并测试，不负责安装测试程序。 |
| mariadb | 11.8.6 | A | P4 | 双架构构建复现失败，排除 | -DINSTALL_MYSQLTESTDIR=share/mariadb-test | mariadb-11.8.6/cmake/build_configurations/mysql_release.cmake:96 | 配置复核通过：上游提供专门测试安装配置及原生安装规则。 x86_64、riscv64 的 tests OFF/ON 构建均在 CTest 阶段失败，未产生匹配 RPM，双架构复现失败后从最终范围排除。 |
| meson | 1.12.1 | D | P4 | 范围审查拒绝 | project('data install test', | meson-1.12.1/test cases/common/12 data/meson.build:1 | test-install 位于构建系统自身的安装功能测试样例；不是安装 Meson 测试套件的开关。 |
| miopen | 7.2.4 | B | P4 | 范围审查拒绝 | CMAKE_INSTALL_TESTBINDIR | MIOpen-rocm-7.2.4/test/CMakeLists.txt:64 | 上游通过 MIOPEN_TEST_PERF 联动编译与安装，归为组合开关。 |
| mold | 2.42.0 | D | P4 | 范围审查拒绝 | test_install | mold-2.42.0/third-party/zlib/contrib/blast/test/CMakeLists.txt:13 | 唯一命中来自 third-party/zlib 的 testzlib 安装选项，未证明 mold 自身具备安装测试开关。 |
| mtd-utils | 2.3.0 | D | P4 | 范围审查拒绝 | install-testPROGRAMS | mtd-utils-2.3.0/Makefile.in:2221 | 测试工具与脚本由通用测试编译条件控制并由 Automake 安装；没有独立测试安装配置，按新范围排除组合开关。 |
| mtools | 4.0.50 | D | P4 | 范围审查拒绝 | floppyd_installtest | mtools-4.0.50/Makefile.in:74 | floppyd_installtest 是正常发布的 floppyd 安装诊断工具名称；没有可选安装自身测试套件的配置。 |
| nss | 3.131.1 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | nss-3.131/nss/gtests/google_test/gtest/CMakeLists.txt:100 | Make/GYP 的测试开关控制构建；NSS_TESTS 控制源码树套件选择。tests/common/init.sh 默认定位 dist/OBJDIR，并设置该目录的 PATH/库路径。现有 SPEC 手工复制 dist/bin 且删除部分 gtest 程序，没有原生安装测试套件的开关可直接打开。；SPEC 版本为 3.131.1，但 Source 使用 NSS_3_131_RTM/nss-3.131.tar.gz；nss.h 为 NSS_VERSION 3.131、NSS_VPATCH 0。SHA256 一致仅证明取得了 SPEC 指定归档，不证明归档是 3.131.1。需区分是否有意使用下游版本标注，当前未修改。；安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| ollama | 0.40.7 | D | P4 | 范围审查拒绝 | LLAMA_TESTS_INSTALL | llama.cpp-f174553e1621c6a22a64e7bfcbb58d3a5c49e6fb/CMakeLists.txt:141 | LLAMA_TESTS_INSTALL 来自额外的 llama.cpp 依赖归档；当前 Ollama 构建入口没有接入该测试安装路径，不把依赖的配置当成软件自身能力。 |
| olm | 3.2.16 | D | P4 | 范围审查拒绝 | DOCTEST_NO_INSTALL | olm-3.2.16/lib/doctest/CMakeLists.txt:22 | 控制 doctest 测试框架本身的安装，不是安装用户软件的测试用例。 |
| onnxruntime | 1.24.1 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | onnxruntime-1.24.1/cmake/external/onnxruntime_external_deps.cmake:56 | 已核实完整原始归档 SHA256 与 SPEC 一致：onnxruntime_INSTALL_UNIT_TESTS 由下游 0001 补丁新增；原始配置只有 onnx_test_runner 安装规则，没有该开关，不满足本次仅限上游已有选项的范围。；安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| openblas | 0.3.31 | D | P4 | 范围审查拒绝 | install_tests | OpenBLAS-0.3.31/Makefile:434 | make install_tests 专用目标可安装测试，但不是测试安装配置开关；单列目标类关联项。 |
| opencc | 1.2.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | OpenCC-ver.1.2.0/deps/googletest-1.15.0/CMakeLists.txt:20 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| openmpi | 5.0.10 | D | P4 | 范围审查拒绝 | # Install tests and examples? | openmpi-5.0.10/3rd-party/openpmix/config/pmix.m4:1137 | tests-examples 来自内置 PMIx 配置；当前 SPEC 使用 --with-pmix=external，不是 OpenMPI 自身测试安装开关。PMIx 本包的安装规则问题另列。 |
| openzl | 0.1.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | openzl-0.1.0/CMakeLists.txt:211 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| osi | 0.108.12 | D | P4 | 范围审查拒绝 | osi-unittests-uninstalled | Osi-releases-0.108.12/Osi/Makefile.in:75 | OSITESTS_*_INSTALLED 与 osi-unittests-uninstalled.pc 指向 Osi 测试框架的链接参数及开发元数据；不是安装本软件测试程序的配置。 |
| ovmf | 202602 | D | P4 | 范围审查拒绝 | .PHONY: all install test uninstall run docker ci | edk2/CryptoPkg/Library/MbedTlsLib/mbedtls/framework/psasim/Makefile:7 | install、test 是并列构建目标；未提供专门测试安装配置。 |
| p11-kit | 0.26.5 | D | P4 | 范围审查拒绝 | post_install_tests | p11-kit-0.26.5/Makefile.am:47 | p11-kit 在安装阶段调用测试脚本，不是安装供软件包安装后独立运行的测试载荷。 |
| p7zip | 17.06 | D | P4 | 范围审查拒绝 | bench: install test | p7zip-17.06/CPP/ANDROID/7za/makefile:24 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| plasma-desktop | 6.8.2 | D | P4 | 范围审查拒绝 | plugininstallerrctest | plasma-desktop-v6.8.2/kcms/runners/plugininstaller/autotests/CMakeLists.txt:3 | 命中为验证安装器、插件安装或系统自动安装行为的用例名称；没有安装这些测试用例的专门配置。 |
| plasma-workspace | 6.8.2 | D | P4 | 范围审查拒绝 | wallpaperinstalltest | plasma-workspace-v6.8.2/appiumtests/wallpapers/CMakeLists.txt:5 | 命中为验证安装器、插件安装或系统自动安装行为的用例名称；没有安装这些测试用例的专门配置。 |
| pmix | 5.0.10 | D | P4 | 范围审查拒绝 | # Install tests and examples? | pmix-5.0.10/config/pmix.m4:1137 | --with-tests-examples 的说明声称安装测试/示例，但 5.0.10 当前规则只控制 SUBDIRS，test 程序为 check_PROGRAMS/noinst_PROGRAMS、脚本 noinst_SCRIPTS，examples 为 noinst_PROGRAMS；未找到由此开关安装的可执行测试载荷，标为上游配置与安装规则不符的关联项。 |
| postgresql | 19.0 | D | P4 | 范围审查拒绝 | test_install_data | postgresql-19.0/meson.build:3693 | test_install_data/test_install_libs 用于 testprep/临时测试安装；没有控制系统内已安装测试套件的专门配置。 |
| protobuf | 36.2 | D | P4 | 范围审查拒绝 | protobuf_INSTALL_TESTS | protobuf-36.2/cmake/install.cmake:194 | protobuf_INSTALL_TESTS 在当前安装规则中仅控制 gmock 辅助库，不安装 Protobuf 自身测试套件。 |
| pybind11 | 3.0.1 | D | P4 | 范围审查拒绝 | test_installed_embed | pybind11-3.0.1/tests/test_cmake_build/installed_embed/CMakeLists.txt:3 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| python | 3.14.9 | B | P4 | 范围审查拒绝 | --disable-test-modules  don't build nor install test modules | Python-3.14.9/configure:1853 | 上游通过 test-modules 联动编译与安装，归为组合开关。 |
| python-accelerate | 1.13.0 | D | P4 | 范围审查拒绝 | install_test_release | accelerate-1.13.0/setup.py:117 | install_test_release 仅是 setup.py 中注释的维护目标，不是安装测试的配置项。 |
| python-apache-tvm-ffi | 0.1.12 | D | P4 | 范围审查拒绝 | TEST_OBJ_INSTALL_SUFFIX | apache_tvm_ffi-0.1.12/addons/tvm_ffi_orcjit/tests/CMakeLists.txt:25 | TEST_OBJ_INSTALL_SUFFIX 只是 ORCJIT 测试生成目标文件的安装目录后缀；不是安装测试套件的布尔开关。；安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| python-awscrt | 0.32.0 | D | P4 | 范围审查拒绝 | # Note: find_packages() without extra args will end up installing test/ | awscrt-0.32.0/setup.py:576 | find_packages 的注释说明避免安装 test 包，未提供控制安装测试的上游配置。 |
| python-blivet | 3.13.1 | D | P4 | 范围审查拒绝 | @which ansible-playbook &>/dev/null \|\| ( echo "Please install Ansible to install testing dependencies"; exit 1 ) | blivet-3.13.1/Makefile:57 | 命中用于安装测试依赖或创建开发测试环境；没有控制本软件测试载荷安装的上游配置。 |
| python-cffsubr | 0.4.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | runtime/_deps/googletest-src/CMakeLists.txt:26 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| python-eccodes | 2.47.0 | D | P4 | 范围审查拒绝 | install-test-req | eccodes-2.47.0/Makefile:55 | 命中用于安装测试依赖或创建开发测试环境；没有控制本软件测试载荷安装的上游配置。 |
| python-faiss | 1.15.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | faiss-1.15.0/tests/CMakeLists.txt:119 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| python-langtable | 0.0.70 | D | P4 | 范围审查拒绝 | install-test | langtable-0.0.70/Makefile:47 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| python-lz4 | 4.4.5 | D | P4 | 范围审查拒绝 | # install testing dependencies. | lz4-4.4.5/setup.py:155 | 命中用于安装测试依赖或创建开发测试环境；没有控制本软件测试载荷安装的上游配置。 |
| python-memray | 1.19.3 | D | P4 | 范围审查拒绝 | test-install | memray-1.19.3/Makefile:68 | 命中用于安装测试依赖或创建开发测试环境；没有控制本软件测试载荷安装的上游配置。 |
| python-numpy | 2.4.6 | D | P4 | 范围审查拒绝 | project('data install test', | numpy-2.4.6/vendored-meson/meson/test cases/common/12 data/meson.build:1 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| python-paddlepaddle | 3.3.1 | D | P4 | 范围审查拒绝 | GTEST_INSTALL_DIR | Paddle-3.3.1/cmake/external/gtest.cmake:25 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| python-psutil | 7.2.2 | D | P4 | 范围审查拒绝 | install-pydeps-test | psutil-7.2.2/Makefile:76 | install-pydeps-test 只安装开发测试依赖，不安装 psutil 自身测试载荷。 |
| python-pyarrow | 23.0.1 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | pyarrow-23.0.1/cmake_modules/ThirdpartyToolchain.cmake:2421 | Python 构建入口未提供专门的测试安装配置；Go Arrow 源包中的 Python 子项目属于不同构建入口。 |
| python-pygobject | 3.56.0 | D | P4 | 范围审查拒绝 | 'Install test libraries': install, | pygobject-3.56.0/subprojects/gobject-introspection-tests/meson.build:221 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| python-pyiceberg | 0.11.1 | D | P4 | 范围审查拒绝 | notebook-infra: notebook-install test-integration-setup ## Launch notebook with integration test infra (Spark, Iceberg Rest Catalog, object storage, etc.) | pyiceberg-0.11.1/Makefile:172 | install 与 test 是并列的 Make 目标、依赖项或说明文字；未定义测试安装配置开关。 |
| python-rapidfuzz | 3.14.5 | D | P4 | 范围审查拒绝 | test-install | rapidfuzz-3.14.5/extern/taskflow/3rd-party/tbb/python/Makefile:18 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| python-tensile | 7.2.4 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | Tensile-rocm-7.2.4/HostLibraryTests/CMakeLists.txt:77 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| python-tqdm | 4.67.3 | D | P4 | 范围审查拒绝 | install_test | tqdm-4.67.3/Makefile:158 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| python-triton | 3.9.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | triton-3.9.0/unittest/googletest.cmake:6 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| python-uvloop | 0.22.1 | D | P4 | 范围审查拒绝 | testinstalled | uvloop-0.22.1/Makefile:1 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| python-xgrammar | 0.2.9 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | xgrammar-0.2.9/3rdparty/googletest/CMakeLists.txt:20 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| qemu | 11.1.2 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | qemu-11.1.2/roms/edk2/UnitTestFrameworkPkg/Library/GoogleTestLib/googletest/CMakeLists.txt:28 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| qt6-qt3d | 6.12.1 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | qt3d-everywhere-src-6.12.1/src/3rdparty/assimp/src/contrib/googletest/googletest/cmake/internal_utils.cmake:298 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| qt6-qtbase | 6.12.1 | D | P4 | 范围审查拒绝 | INSTALL_TESTSDIR | qtbase-everywhere-src-6.12.1/cmake/QtBuildPathsHelpers.cmake:204 | INSTALL_TESTSDIR 是目录布局参数；QtTestHelpers 创建常规测试可执行文件时使用 NO_INSTALL，所见 TESTDATA 和辅助程序目的地未提供独立的完整测试安装配置。 |
| qt6-qtcharts | 6.12.1 | C | P4 | 范围审查拒绝 | QT_INSTALL_TESTS | qtcharts-everywhere-src-6.12.1/tests/tests.pri:5 | 命中为qmake 手动测试工程的 QT_INSTALL_TESTS 目的地；当前 SPEC 使用 CMake，未发现可用于该入口的独立测试安装开关。 |
| qt6-qtdatavis3d | 6.12.1 | C | P4 | 范围审查拒绝 | QT_INSTALL_TESTS | qtdatavis3d-everywhere-src-6.12.1/tests/manual/tests.pri:13 | 命中为qmake 手动测试工程的 QT_INSTALL_TESTS 目的地；当前 SPEC 使用 CMake，未发现可用于该入口的独立测试安装开关。 |
| qt6-qtdeclarative | 6.12.1 | D | P4 | 范围审查拒绝 | test_qml_app_deployment_installed | qtdeclarative-everywhere-src-6.12.1/tests/auto/cmake/CMakeLists.txt:50 | INSTALL_TESTSDIR 是目录布局参数；QtTestHelpers 创建常规测试可执行文件时使用 NO_INSTALL，所见 TESTDATA 和辅助程序目的地未提供独立的完整测试安装配置。 |
| qt6-qtgraphs | 6.12.1 | C | P4 | 范围审查拒绝 | QT_INSTALL_TESTS | qtgraphs-everywhere-src-6.12.1/tests/manual/tests.pri:17 | 命中为qmake 手动测试工程的 QT_INSTALL_TESTS 目的地；当前 SPEC 使用 CMake，未发现可用于该入口的独立测试安装开关。 |
| qt6-qtgrpc | 6.12.1 | D | P4 | 范围审查拒绝 | INSTALL_TESTSDIR | qtgrpc-everywhere-src-6.12.1/tests/auto/grpc/client/shared/test_server/CMakeLists.txt:155 | INSTALL_TESTSDIR 是目录布局参数；QtTestHelpers 创建常规测试可执行文件时使用 NO_INSTALL，所见 TESTDATA 和辅助程序目的地未提供独立的完整测试安装配置。 |
| qt6-qtquick3d | 6.12.1 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | qtquick3d-everywhere-src-6.12.1/src/3rdparty/assimp/src/contrib/googletest/googletest/cmake/internal_utils.cmake:298 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| qt6-qtwebengine | 6.140.0 | D | P4 | 范围审查拒绝 | install_static_unittests | qtwebengine-everywhere-src-6.140.0/src/3rdparty/chromium/BUILD.gn:633 | 命中为内嵌 Chromium 的安装器行为测试、Android 测试部署规则及测试框架；当前 Qt CMake 入口没有独立的系统测试安装配置。 |
| re2 | 2025.11.05 | D | P4 | 范围审查拒绝 | shared-testinstall, static-testinstall | re2-2025-11-05/Makefile:27 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| rocblas | 7.2.4 | D | P4 | 范围审查拒绝 | gtest_install_target | rocBLAS-rocm-7.2.4/deps/CMakeLists.txt:60 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| rocm-cmake | 7.2.4 | D | P4 | 范围审查拒绝 | install-tests | rocm-cmake-rocm-7.2.4/share/rocmcmakebuildtools/cmake/ROCMTest.cmake:22 | 提供通用 install-tests 构建辅助目标，而非此包自身测试套件的安装配置开关。 |
| rocm-llvm | 7.2.4 | D | P4 | 范围审查拒绝 | install-c-index-test | llvm-project-rocm-7.2.4/clang/tools/c-index-test/CMakeLists.txt:59 | LIBOMPTEST_INSTALL_COMPONENTS 安装 ompTest 框架库、头文件与包配置；其单元测试另由 BUILD_UNITTESTS 控制，不是安装 LLVM 自身测试套件。 |
| rocm-smi | 7.2.4 | B | P4 | 范围审查拒绝 | INSTALL_GTEST | rocm_smi_lib-rocm-7.2.4/tests/rocm_smi_test/CMakeLists.txt:11 | 上游通过 BUILD_TESTS 联动编译与安装，归为组合开关。 |
| rocprim | 7.2.4 | B | P4 | 范围审查拒绝 | INSTALL_GTEST | rocPRIM-rocm-7.2.4/cmake/Dependencies.cmake:96 | 上游通过 BUILD_TEST 联动编译与安装，归为组合开关。 |
| rocprofiler-register | 7.2.4 | D | P4 | 范围审查拒绝 | test-simple-hip-install | rocprofiler-register-rocm-7.2.4/tests/bin/CMakeLists.txt:47 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| rocrand | 7.2.4 | B | P4 | 范围审查拒绝 | INSTALL_GTEST | rocRAND-rocm-7.2.4/cmake/Dependencies.cmake:124 | 上游通过 BUILD_TEST 联动编译与安装，归为组合开关。 |
| rocsparse | 7.2.4 | D | P4 | 范围审查拒绝 | GTEST_INSTALL_ROOT | rocSPARSE-rocm-7.2.4/deps/external-gtest.cmake:117 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| rocthrust | 7.2.4 | B | P4 | 范围审查拒绝 | DINSTALL_GTEST | rocThrust-rocm-7.2.4/cmake/Dependencies.cmake:280 | 上游通过 BUILD_TEST 联动编译与安装，归为组合开关。 |
| ruby | 4.0.4 | D | P4 | 范围审查拒绝 | install-for-test-bundled-gems | ruby-4.0.4/common.mk:1564 | install-for-test-bundled-gems 是运行 bundled gems 测试前安装依赖的准备目标；没有安装 Ruby 自身测试套件的专门配置。 |
| rust | 1.99.1 | D | P4 | 范围审查拒绝 | install-c-index-test | rustc-1.99.1-src/src/llvm-project/clang/tools/c-index-test/CMakeLists.txt:67 | installed-tests 等配置来自 vendor/libdbus-sys 中的 D-Bus 以及其他内嵌库；不是 Rust 编译器自身的测试安装配置。 |
| samba | 4.25.1 | D | P4 | 范围审查拒绝 | # Install tests/scripts directory, excluding files that need munging | samba-4.25.1/ctdb/wscript:1217 | CTDB 测试的编译及安装共同受 ENABLE_SELFTEST/standalone_ctdb 控制；没有独立的测试安装配置，按已确认范围排除组合开关。 |
| sdbus-cpp | 2.1.0 | B | P4 | 范围审查拒绝 | SDBUSCPP_TESTS_INSTALL_PATH | sdbus-cpp-2.1.0/CMakeLists.txt:28 | 上游通过 SDBUSCPP_BUILD_TESTS 联动编译与安装，归为组合开关。 |
| seastar | 25.05.0 | D | P4 | 范围审查拒绝 | seastar-testing-install | seastar-seastar-25.05.0/CMakeLists.txt:1292 | seastar-testing-install.pc 为对外提供的测试支持库的 pkg-config 元数据；没有安装 Seastar 自身测试程序的专门配置。 |
| shaderc | 2026.1 | D | P4 | 范围审查拒绝 | SKIP_GOOGLETEST_INSTALL | shaderc-2026.1/third_party/CMakeLists.txt:25 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| simdjson | 5.0.8 | D | P4 | 范围审查拒绝 | test_simdjson_install | simdjson-5.0.8/tests/installation_tests/find/CMakeLists.txt:3 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| simdutf | 9.3.3 | D | P4 | 范围审查拒绝 | test_simdutf_install | simdutf-9.3.3/tests/installation_tests/find/CMakeLists.txt:3 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| snappy | 1.2.2 | D | P4 | 范围审查拒绝 | install_gtest | snappy-1.2.2/CMakeLists.txt:328 | INSTALL_GTEST 等命中只控制内嵌 GoogleTest 框架的安装；安装验证工程另用于测试已安装 SDK，不是当前软件测试套件的专门安装配置。 |
| speech-dispatcher | 0.12.1 | D | P4 | 范围审查拒绝 | testinstall | speech-dispatcher-0.12.1/Makefile.am:53 | testinstall 是运行安装后检查的 Make 目标，依赖 install 和 check；不是测试载荷安装配置。 |
| sqlite | 3.54.1 | D | P4 | 范围审查拒绝 | install-test | sqlite-src-3540100/autoconf/tea/Makefile.in:342 | 命中的是安装行为、已安装 SDK/API 或临时安装前缀的验证用例；不是把该软件的测试载荷安装到系统的配置。 |
| suitesparse | 7.14.1 | D | P4 | 范围审查拒绝 | install_test | SuiteSparse-7.14.1/GraphBLAS/cpu_features/cmake/ci/Makefile:33 | install_test 来自内嵌 cpu_features 的 CI 容器阶段目标；不安装 SuiteSparse 自身测试套件。 |
| swtpm | 0.10.1 | B | P4 | 范围审查拒绝 | installed-tests | swtpm-0.10.1/tests/Makefile.am:231 | 上游通过 tests 联动编译与安装，归为组合开关。 |
| sysbench | 1.0.20 | C | P4 | 范围审查拒绝 | install_test_files | sysbench-1.0.20/tests/Makefile.am:34 | 上游提供显式安装目标或安装钩子；仅提供安装目标，缺少专门的测试安装配置项。 |
| tensorpipe | 0+git20251218.%{shortcommit} | D | P4 | 范围审查拒绝 | GTEST_INSTALL | libnop-35e800d81f28c632956c5a592e3cbe8085ecd430/Makefile:12 | 命中来自内嵌依赖、测试框架安装或其查找路径；不控制当前软件自身的可运行测试载荷安装。 |
| texlive | 20260301 | D | P4 | 范围审查拒绝 | test_install | texlive-20260301-source/libs/zlib/zlib-src/contrib/blast/test/CMakeLists.txt:13 | test_install 命中 vendored zlib 的软件安装验证。；安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| tinysparql | 3.10.1 | D | P4 | 范围审查拒绝 | tracker_uninstalled_testutils_dir | tinysparql-3.10.1/examples/python/meson.build:4 | tracker_uninstalled_testutils_dir 指向源码 utils 供测试运行时加载；tests 选项描述为编译测试，没有专门测试安装配置。 |
| unbound | 1.26.2 | D | P4 | 范围审查拒绝 | .PHONY:	clean realclean doc lint all install uninstall tests test strip lib longtest longcheck check alltargets | unbound-1.26.2/Makefile.in:310 | install、test 是并列构建目标；未提供专门测试安装配置。 |
| universal-ctags | 6.2.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | ctags-6.2.0/Units/parser-cmake.r/cmake-simple.d/input.cmake:27 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| uuid | 1.6.2 | D | P4 | 范围审查拒绝 | install pure_install test: | uuid-1.6.2/Makefile.PL:51 | install、test 是并列构建目标；未提供专门测试安装配置。 |
| vte | 0.82.3 | D | P4 | 范围审查拒绝 | test_install | vte-0.82.3/subprojects/fast_float/tests/installation_tests/find/CMakeLists.txt:3 | 命中为内嵌 fast_float/simdutf 的 SDK 安装验证工程；VTE 自身 Meson 配置不提供专门测试安装选项。 |
| vulkan-headers | 1.4.357.0 | D | P4 | 范围审查拒绝 | test_install_dir | Vulkan-Headers/tests/CMakeLists.txt:19 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| vulkan-loader | 1.4.357.0 | D | P4 | 范围审查拒绝 | GOOGLETEST_INSTALL_DIR | Vulkan-Loader/tests/CMakeLists.txt:28 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| vulkan-tools | 1.4.357.0 | D | P4 | 范围审查拒绝 | GOOGLETEST_INSTALL_DIR | Vulkan-Tools/scripts/CMakeLists.txt:124 | GOOGLETEST_INSTALL_DIR 是查找已安装 GoogleTest 依赖的路径，不安装本软件测试。 |
| vulkan-utility-libraries | 1.4.357.0 | D | P4 | 范围审查拒绝 | GOOGLETEST_INSTALL_DIR | Vulkan-Utility-Libraries/scripts/CMakeLists.txt:125 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| vulkan-validation-layers | 1.4.357.0 | D | P4 | 范围审查拒绝 | GOOGLETEST_INSTALL_DIR | Vulkan-ValidationLayers/CMakeLists.txt:236 | INSTALL_VVL_TEST_ICD 只安装模拟 Vulkan 驱动和 JSON 夹具；tests/CMakeLists.txt 中 vk_layer_validation_tests 测试程序没有对应安装规则，开关不安装可运行套件。 |
| wabt | 1.0.39 | D | P4 | 范围审查拒绝 | .PHONY: all install test | wabt-1.0.39/Makefile:129 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| wolfssl | 5.8.2 | D | P4 | 范围审查拒绝 | install_test | wolfssl-5.8.2-stable/zephyr/include.am:18 | install_test.sh 是 Zephyr 样例附带的脚本名称，未定义本 SPEC 使用的 Linux 构建测试安装配置。 |
| xorg-server | 21.1.21 | D | P4 | 范围审查拒绝 | install-inputtest_drv_laLTLIBRARIES | xorg-server-21.1.21/hw/xfree86/drivers/inputtest/Makefile.in:665 | inputtest 是用于输入驱动测试的模块；其通用编译功能开关同时控制生成及安装，没有独立测试安装配置。 |
| yaml-cpp | 0.8.0 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | yaml-cpp-0.8.0/test/gtest-1.11.0/CMakeLists.txt:26 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| zfp | 1.0.1 | D | P4 | 范围审查拒绝 | INSTALL_GTEST | zfp-1.0.1/CMakeLists.txt:324 | 安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
| zfs | 2.4.1 | D | P4 | 范围审查拒绝 | install-scripts_zfs_tests_binPROGRAMS | zfs-2.4.1/Makefile.in:5061 | 命中为 Automake 生成的测试脚本及数据安装目标；未提供独立测试安装配置，不能只启用原生安装开关满足测试安装配置要求。 |
| zstd | 1.5.7 | D | P4 | 范围审查拒绝 | install_test_dir | zstd-1.5.7/Makefile:194 | 命中为 SDK/软件安装结果的验证工程、临时前缀或 testinstalled 运行目标；未定义本软件测试载荷安装配置。 |
| zxing-cpp | 3.2.0 | D | P4 | 范围审查拒绝 | ZXING_TEST_INSTALL | zxing-cpp-3.2.0/CMakeLists.txt:15 | 从构建目录验证已经安装的 ZXing 公共 API；不安装测试套件，不能按名字误判。；安装 GoogleTest 框架/辅助库，不是安装该软件自身可执行的上游测试套件。 |
