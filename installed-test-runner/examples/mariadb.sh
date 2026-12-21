#!/bin/sh
set -eu
cd /usr/share/mariadb-test
exec perl ./mariadb-test-run.pl --parallel=1 --vardir="${OPENRUYI_TEST_WORKDIR:?}/mtr-var" "$@"
