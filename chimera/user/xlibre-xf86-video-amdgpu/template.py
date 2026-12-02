pkgname = "xlibre-xf86-video-amdgpu"
pkgver = "25.1.2"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = ["automake", "libtool", "pkgconf", "xlibre-util-macros"]
makedepends = [
    "libdrm-devel",
    "libpciaccess-devel",
    "mesa-devel",
    "mesa-gbm-devel",
    "udev-devel",
    "xlibre-xorgproto",
    "xlibre-xserver-devel",
]
depends = ["virtual:xlibre-abi-video~28!xlibre-xserver"]
provides = [self.with_pkgver("xserver-xorg-video-amdgpu")]
pkgdesc = "XLibre amdgpu video driver"
license = "MIT"
url = "https://github.com/X11Libre/xf86-video-amdgpu"
source = f"{url}/archive/refs/tags/{pkgname}-{pkgver}.tar.gz"
sha256 = "16feeea266c556cc8cb964aad01a565ebb24e900392245120de504cd0495af46"
tool_flags = {"LDFLAGS": ["-Wl,-z,lazy"]}
hardening = ["!int"]


def post_install(self):
    self.install_license("COPYING")
