pkgname = "umbriel"
pkgver = "1.0.0"
pkgrel = 0
build_style = "meson"
configure_args = [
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
sha256 = "d10ef32170a990f06137e2b6854f7990cacb3416b5141367c66a8478fa274e05"


def post_install(self):
    self.install_license("LICENSE")
    self.install_license("umbrielfx/LICENSE", name="LICENSE.umbrielfx")
    self.rm(self.destdir / "usr/lib/systemd", recursive=True)
