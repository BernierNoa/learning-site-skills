#!/usr/bin/env python3
"""Tests hors réseau de fetch_images.py."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import fetch_images as fi

COMMONS = {"query": {"pages": {"1": {"pageid": 1, "title": "File:A.jpg", "imageinfo": [{"mime": "image/jpeg", "thumburl": "https://upload.example/a.jpg", "thumbwidth": 900, "thumbheight": 600, "descriptionurl": "https://commons.example/A",
    "extmetadata": {"LicenseShortName": {"value": "CC BY-SA 4.0"}, "Artist": {"value": "<a href='x'>Ana</a> &amp; Bo"}, "ObjectName": {"value": "Ballon"}}}]},
    "2": {"pageid": 2, "title": "File:B.png", "imageinfo": [{"mime": "image/png", "url": "https://upload.example/b.png", "extmetadata": {"LicenseShortName": {"value": "CC BY-NC-ND 4.0"}}}]},
    "3": {"pageid": 3, "title": "File:C.pdf", "imageinfo": [{"mime": "application/pdf", "url": "https://upload.example/c.pdf", "extmetadata": {}}]}}}}


class FetchImagesTests(unittest.TestCase):
    def test_license_normalization_and_filter(self):
        self.assertEqual(fi.normalize_license("CC BY-SA 4.0"), "by-sa")
        self.assertEqual(fi.normalize_license("Public domain"), "pdm")
        self.assertEqual(fi.normalize_license("GFDL"), "")
        self.assertTrue(fi.license_allowed("by"))
        self.assertFalse(fi.license_allowed("by-nc"))
        self.assertTrue(fi.license_allowed("by-nc", allow_nc=True))
        self.assertFalse(fi.license_allowed("by-nd", allow_nc=True))
        self.assertFalse(fi.license_allowed(""))

    def test_commons_parsing_cleans_html_and_skips_non_images(self):
        res = fi.parse_commons(COMMONS)
        self.assertEqual([r["id"] for r in res], ["1", "2"])
        self.assertEqual(res[0]["creator"], "Ana & Bo")
        self.assertEqual(res[1]["license"], "by-nc-nd")

    def test_private_and_non_https_urls_are_refused(self):
        for url in ("http://example.org/a.jpg", "https://127.0.0.1/a.jpg", "https://localhost/a.jpg", "file:///etc/passwd"):
            with self.assertRaises(fi.ImageError, msg=url):
                fi.check_url(url)

    def test_safe_name(self):
        self.assertEqual(fi.safe_name("Ballon d'or / Été!"), "ballon-d-or-ete")
        self.assertEqual(fi.safe_name("***"), "image")

    def test_download_records_credit_and_refuses_overwrite_or_missing_alt(self):
        res = fi.parse_commons(COMMONS)[0]
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(fi, "get", return_value=("image/jpeg", b"\xff\xd8data")):
            dest = Path(tmp) / "images"
            with self.assertRaises(fi.ImageError):
                fi.download(res, dest, alt="")
            fig = fi.download(res, dest, name="ballon", alt="Un ballon")
            self.assertEqual(fig["src"], "images/ballon.jpg")
            self.assertEqual(fig["license"], "BY-SA")
            self.assertEqual(json.loads((dest / "credits.json").read_text())[0]["file"], "ballon.jpg")
            with self.assertRaises(fi.ImageError):
                fi.download(res, dest, name="ballon", alt="Un ballon")
            with self.assertRaises(fi.ImageError):
                fi.download(fi.parse_commons(COMMONS)[1], dest, alt="x")

    def test_svg_with_script_is_refused(self):
        res = dict(fi.parse_commons(COMMONS)[0])
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(fi, "get", return_value=("image/svg+xml", b"<svg><script>1</script></svg>")):
            with self.assertRaises(fi.ImageError):
                fi.download(res, tmp, alt="schéma")


if __name__ == "__main__":
    unittest.main()
