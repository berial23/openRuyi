set -eu
case "$(uname -m)" in
 x86_64) img=dfd3b70e0fce68bfb46acee25a855efc0e14ac0d54b284ee268544d8c808e0ac;;
 riscv64) img=0127910d545d722f5091896791b4f14d07f009e683d2fe9e7206d5039ec2f4b1;;
esac
podman run --rm --pull=never --network=none --read-only -i "$img" sh -es <<'RPM'
uname -m
rpm --version
for o in default OFF ON; do
 case "$o" in
 default) set -- ;;
 OFF) set -- --define 'bcond_override_default_tests 0' ;;
 ON) set -- --define 'bcond_override_default_tests 1' ;;
 esac
 printf '%s ' "$o"
 rpm "$@" --eval '%bcond tests 1
BuildOption(conf):  -Dbuild-tests=%{?with_tests:true}%{!?with_tests:false}' | sed '/^$/d'
done
RPM
