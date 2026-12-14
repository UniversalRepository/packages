pkgname = "umbriel"
pkgver = "1.1.0"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dinit=dinit",
    "-Djemalloc=disabled",
    "-Dtests=disabled",
    "-Dtracy=disabled",
]
hostmakedepends = ["meson", "pkgconf", "wayland-progs"]
makedepends = [
    "cairo-devel",
    "dinit-dbus-dinit",
    "lcms2-devel",
    "libdisplay-info-devel",
    "libdrm-devel",
    "libei-devel",
    "libinput-devel",
    "libxcb-devel",
    "libxkbcommon-devel",
    "linux-headers",
    "mesa-devel",
    "mesa-gbm-devel",
    "nlohmann-json",
    "pango-devel",
    "pixman-devel",
    "tomlplusplus-devel",
    "udev-devel",
    "wayland-devel",
    "wayland-protocols",
    "wlroots0.20-devel",
    "xcb-util-wm-devel",
]
depends = ["dbus", "xwayland"]
pkgdesc = "Wayland compositor with a custom effects renderer"
license = "MIT"
url = "https://github.com/noctalia-dev/umbriel"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "b1032404060f4c0d5e783ac0bf3acde70e0f49a2f67c85c3b998cdbad230d13c"


def post_install(self):
    self.install_license("LICENSE")
    self.install_license("umbrielfx/LICENSE", name="LICENSE.umbrielfx")
