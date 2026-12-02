import json
import os
import subprocess
from pathlib import PurePosixPath

rows = [
    dict(
        distro="void",
        arch="x86_64",
        repo="builddir/void/hostdir/binpkgs",
        key="UREPO_KEY_RSA",
        metadata="*-repodata",
    ),
    dict(
        distro="arch",
        arch="x86_64",
        repo="builddir/arch/x86_64",
        key="UREPO_GPG_KEY",
        metadata="universalrepository.db* universalrepository.files*",
    ),
    dict(
        distro="chimera",
        arch="x86_64",
        repo="builddir/chimera/packages",
        runner="ubuntu-24.04",
        key="UREPO_KEY_RSA",
        metadata="Packages.adb APKINDEX.tar.gz",
    ),
    dict(
        distro="alpine",
        arch="x86_64",
        repo="builddir/alpine/packages",
        runner="ubuntu-24.04",
        key="UREPO_KEY_RSA",
        metadata="APKINDEX.tar.gz",
    ),
]
distros = {row["distro"] for row in rows}
selected = set()
index = False
before = os.environ.get("BEFORE")
if (
    not before
    or set(before) == {"0"}
    or subprocess.run(
        ["git", "cat-file", "-e", before + "^{commit}"], stderr=subprocess.DEVNULL
    ).returncode
):
    selected = distros.copy()
else:
    changes = subprocess.check_output(
        ["git", "diff", "--name-only", "--no-renames", "-z", before, "HEAD", "--"]
    )
    for name in changes.split(b"\0"):
        path = PurePosixPath(os.fsdecode(name))
        if not path.parts:
            continue
        if path.parts[0] in distros:
            selected.add(path.parts[0])
        elif path.parent == PurePosixPath(".ci/backends"):
            selected.update({path.stem} & distros)
        elif str(path) == ".ci/index.py":
            index = True
        elif path.parts[0] == "src" or str(path) in {
            "urepo",
            "Containerfile",
            ".containerignore",
            ".ci/publish-matrix.py",
            ".ci/unbuilt.sh",
            ".github/workflows/build.yml",
        }:
            selected = distros.copy()

matrix = {"include": [row for row in rows if row["distro"] in selected]}
print("matrix=" + json.dumps(matrix, separators=(",", ":")))
print("build=" + str(bool(selected)).lower())
print("index=" + str(index or bool(selected)).lower())
