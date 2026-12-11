"""Refresh the recipe from the two stable Linux release assets."""
import json
from pathlib import Path
import re
import subprocess


def update(recipe, release):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError(f"Unexpected stable release {tag!r}")
    version = tag[1:]
    current = re.search(r"^pkgver=(.+)$", recipe, re.M)[1]
    if tuple(map(int, version.split("."))) <= tuple(map(int, current.split("."))):
        return recipe
    for arch, suffix in (("x86_64", "amd64"), ("aarch64", "arm64")):
        name = f"infinitary-{version}-linux-{suffix}.deb"
        asset, = (asset for asset in release["assets"] if asset["name"] == name)
        digest = asset["digest"]
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
            raise ValueError(f"Invalid digest for {name}")
        assignment = f"sha256sums_{arch}"
        recipe, count = re.subn(rf"^{assignment}=\('[0-9a-f]{{64}}'\)$",
                                f"{assignment}=('{digest[7:]}')", recipe, flags=re.M)
        if count != 1:
            raise ValueError(f"Unexpected recipe layout for {assignment}")
    recipe = re.sub(r"^pkgver=.+$", f"pkgver={version}", recipe, flags=re.M)
    return re.sub(r"^pkgrel=\d+$", "pkgrel=1", recipe, flags=re.M)


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "PKGBUILD"
    release = json.loads(subprocess.check_output(
        ["gh", "api", "repos/infinitary-labs/infinitary-apps/releases/latest"]))
    path.write_text(update(path.read_text(), release))
