#!/bin/sh
set -eu
: "${srcdir:?Set srcdir to the absolute directory containing the matching HDF5 test data}"
cd "${OPENRUYI_TEST_WORKDIR:?}"
exec "/usr/bin/$1"
