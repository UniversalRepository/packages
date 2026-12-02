pkgname = "xlibre-xf86-video-intel"
pkgver = "25.0.3"
pkgrel = 0
archs = ["x86_64"]
build_style = "gnu_configure"
configure_args = [
    "--disable-backlight-helper",
    "--disable-selective-werror",
    "--disable-xvmc",
    "--disable-tools",
]
hostmakedepends = ["automake", "libtool", "pkgconf", "xlibre-util-macros"]
makedepends = [
    "libdrm-devel",
    "libpciaccess-devel",
    "libx11-devel",
    "libxcb-devel",
    "libxcomposite-devel",
    "libxdamage-devel",
    "libxext-devel",
    "libxfixes-devel",
    "libxrandr-devel",
    "libxrender-devel",
    "libxshmfence-devel",
    "libxxf86vm-devel",
    "udev-devel",
    "xlibre-xorgproto",
    "xlibre-xserver-devel",
]
depends = ["virtual:xlibre-abi-video~28!xlibre-xserver"]
provides = [self.with_pkgver("xserver-xorg-video-intel")]
pkgdesc = "XLibre intel video driver"
license = "MIT"
url = "https://github.com/X11Libre/xf86-video-intel"
source = f"{url}/archive/refs/tags/{pkgname}-{pkgver}.tar.gz"
sha256 = "436303892e1eb72c4e2678510f6af5b0b62d00fbdc6f5be73865212a09cd5480"
tool_flags = {"LDFLAGS": ["-Wl,-z,lazy"]}
hardening = ["!int"]


def post_install(self):
    self.install_license("COPYING")
