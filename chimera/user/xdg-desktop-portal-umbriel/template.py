pkgname = "xdg-desktop-portal-umbriel"
pkgver = "1.1.0"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dpicker=true"]
hostmakedepends = ["dbus", "glib-devel", "meson", "pkgconf", "wayland-progs"]
makedepends = [
    "cairo-devel",
    "fontconfig-devel",
    "freetype-devel",
    "glib-devel",
    "harfbuzz-devel",
    "libdrm-devel",
    "libei-devel",
    "libglvnd-devel",
    "libxkbcommon-devel",
    "mesa-gbm-devel",
    "nlohmann-json",
    "pango-devel",
    "pipewire-devel",
    "sdbus-cpp-devel",
    "stb",
    "tomlplusplus-devel",
    "wayland-devel",
    "wayland-protocols",
]
depends = ["xdg-desktop-portal", "xdg-desktop-portal-gtk"]
pkgdesc = "XDG desktop portal backend for Umbriel"
license = "MIT"
url = "https://github.com/noctalia-dev/xdg-desktop-portal-umbriel"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "931feba6639a48db81dead93861be5c0213dc373b9de1a27537c5f8c3338471e"


def post_install(self):
    self.install_license("LICENSE")
    self.rm(self.destdir / "usr/lib/systemd", recursive=True)
