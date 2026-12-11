from pathlib import Path
import unittest

from scripts.update import update


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        self.recipe = Path("PKGBUILD").read_text()
        self.release = dict(tag_name="v999.0.0", draft=False, prerelease=False, assets=[
            dict(name=f"infinitary-999.0.0-linux-{arch}.deb", digest="sha256:" + digit * 64)
            for arch, digit in (("amd64", "1"), ("arm64", "2"))])

    def test_both_pins_and_version(self):
        result = update(self.recipe, self.release)
        self.assertIn("pkgver=999.0.0", result)
        for arch, digit in (("x86_64", "1"), ("aarch64", "2")):
            self.assertIn(f"sha256sums_{arch}=('{digit * 64}')", result)
        self.assertEqual(update(result, self.release), result)

    def test_incomplete_release(self):
        self.release["assets"].pop()
        with self.assertRaises(ValueError):
            update(self.recipe, self.release)
