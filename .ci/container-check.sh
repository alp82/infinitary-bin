#!/usr/bin/env bash
set -euo pipefail
mkdir /build
cp /repo/PKGBUILD /build/
chown builder:builder /build
cd /build
build() { runuser -u builder -- makepkg "$@"; }
build --syncdeps --noconfirm
build --printsrcinfo > /out/.SRCINFO
package=$(build --packagelist)
pacman -U --noconfirm "$package"
test -x /usr/bin/infinitary
test -x /usr/bin/infinitary-axi
test -x /usr/bin/infinitary-inbox-axi
test -s /usr/share/licenses/infinitary-bin/Infinitary-LICENSE.txt
desktop-file-validate /usr/share/applications/infinitary.desktop
ldd /opt/infinitary/infinitary | tee /out/ldd.txt
if grep -q 'not found' /out/ldd.txt; then exit 1; fi
cp "$package" /out/
pacman -R --noconfirm infinitary-bin
test ! -e /opt/infinitary/infinitary
# Repackage the precompiled ARM payload on the same runner.
cp /etc/makepkg.conf /build/arm.conf
echo 'CARCH=aarch64' >> /build/arm.conf
build --config /build/arm.conf --cleanbuild --nodeps --noconfirm
arm_package=$(build --config /build/arm.conf --packagelist)
readelf -h pkg/infinitary-bin/opt/infinitary/infinitary | grep -q AArch64
cp "$arm_package" /out/
