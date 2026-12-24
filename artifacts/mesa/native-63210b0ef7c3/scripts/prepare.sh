set -euo pipefail
arch=$(uname -m)
name=mesa-2100-prepare-$arch-1223
base=localhost/openruyi-lm-build-mesa:$arch
rpm -qa | sort > host-before
uname -a > kernel
podman image inspect "$base" > base.json
podman run --name "$name" --pull=never --security-opt=label=disable -v "$PWD/deps:/deps:ro" "$base" bash -ec '
cd /deps
sha256sum -c sha256sums
rpm -Kv *.rpm
rpm -qp --requires *.rpm
dnf -y --refresh --setopt=install_weak_deps=False install llvm23-devel clang23-devel ./*.rpm
dnf check
rpm -q llvm23-devel clang23-devel spirv-llvm-translator-devel meson
llvm-config-23 --version
pkg-config --modversion LLVMSPIRVLib
meson --version
'
podman commit "$name" localhost/mesa2100-build:$arch-1223 > image.id
podman rm "$name"
