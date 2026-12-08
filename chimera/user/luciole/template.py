pkgname = "luciole"
pkgver = "1.1.0"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dtests=disabled",
    "-Dnative_optimizations=false",
    f"-Dbuild_revision={pkgver}-r{pkgrel}",
    "-Dwerror=false",
]
hostmakedepends = [
    "dbus",
    "glib-devel",
    "meson",
    "pkgconf",
    "python",
    "wayland-progs",
]
makedepends = [
    "acl-devel",
    "cairo-devel",
    "curl-devel",
    "fontconfig-devel",
    "freetype-devel",
    "function2",
    "gdk-pixbuf-devel",
    "glib-devel",
    "harfbuzz-devel",
    "libarchive-devel",
    "libglvnd-devel",
    "libpng-devel",
    "librsvg-devel",
    "libwebp-devel",
    "libxkbcommon-devel",
    "libxml2-devel",
    "nlohmann-json",
    "pango-devel",
    "stb",
    "tomlplusplus-devel",
    "wayland-devel",
    "wayland-protocols",
    "xz-devel",
]
checkdepends = ["7zip", "ffmpeg", "fonts-dejavu-ttf", "poppler"]
depends = [
    "adwaita-icon-theme",
    "dbus",
    "dconf",
    "glib-networking",
    "gsettings-desktop-schemas",
    "gvfs",
    "hicolor-icon-theme",
    "shared-mime-info",
]
renames = ["luciole-git"]
replaces = ["luciole-git"]
pkgdesc = "Native Wayland file manager using Noctalia rendering and controls"
license = "MIT"
url = "https://github.com/noctalia-dev/luciole"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "cb87975e25f1e5108dafbd5671acc1618e33c511744c042815edefa1956665cb"


def post_install(self):
    self.install_license("lib/assets/fonts/tabler-icons-license.txt")
