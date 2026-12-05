pkgname = "function2"
pkgver = "4.2.5"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DBUILD_TESTING=OFF"]
hostmakedepends = ["cmake", "ninja"]
pkgdesc = "Copyable and move-only C++ function wrappers"
license = "BSL-1.0"
url = "https://github.com/Naios/function2"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "a1f15327c542fb0d3e5affed352784d1126dc0b109e611fca93df804b8f19241"
# tests download googletest
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
    self.install_file("Readme.md", "usr/share/doc/function2")
    self.rm(self.destdir / "usr/LICENSE.txt")
    self.rm(self.destdir / "usr/Readme.md")
