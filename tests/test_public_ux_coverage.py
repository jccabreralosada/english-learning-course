"""Guard the browser audit against silently omitting registered course pages."""
import importlib.util
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("public_ux_audit", ROOT / "scripts/public_ux_audit.py")
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)


class TestPublicUxCoverage(unittest.TestCase):
    def test_every_navigable_page_is_audited(self):
        nav = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))["nav"]
        audit.validate_audit_coverage(nav, audit.PAGES, audit.CAPTURE)

    def test_capture_without_route_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unaudited_captures"):
            audit.validate_audit_coverage(["index.md"], [""], {"new/"})

    def test_missing_and_duplicate_routes_are_rejected(self):
        nav = [{"Home": "index.md"}, {"Level": [{"Lesson": "level/lesson.md"}]}]
        self.assertEqual(list(audit.navigation_routes(nav)), ["", "level/lesson/"])
        with self.assertRaisesRegex(ValueError, "missing"):
            audit.validate_audit_coverage(nav, [""], set())
        with self.assertRaisesRegex(ValueError, "duplicate_routes=1"):
            audit.validate_audit_coverage(nav, ["", "level/lesson/", ""], set())


if __name__ == "__main__":
    unittest.main()
