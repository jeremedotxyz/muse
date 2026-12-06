"""Tests for the muse guide repo. No api credits needed — nothing here calls api.meta.ai."""
import ast
import os
import py_compile
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src", "muse_guide")


class TestRecipes(unittest.TestCase):
    def test_all_recipe_files_compile(self):
        for name in sorted(os.listdir(SRC)):
            if name.endswith(".py"):
                py_compile.compile(os.path.join(SRC, name), doraise=True)

    def test_recipe_entry_points_exist(self):
        expected = {
            "ask.py": ["ask"],
            "factcheck.py": ["factcheck"],
            "pricecheck.py": ["check", "find_prices"],
            "morning.py": ["build_briefing"],
            "spacetracker.py": ["add", "show"],
            "sitecheck.py": ["sitecheck", "check"],
        }
        for fname, names in expected.items():
            with open(os.path.join(SRC, fname)) as f:
                tree = ast.parse(f.read())
            defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
            for name in names:
                self.assertIn(name, defined, f"{fname} should define {name}")

    def test_sitecheck_targets_muse_pages(self):
        # sitecheck only fetches when called, so check it by reading, never running.
        with open(os.path.join(SRC, "sitecheck.py")) as f:
            src = f.read()
        for url in [
            "https://muse.ai/",
            "https://ai.meta.com/muse/download/",
            "https://www.meta.com/muse-charm/",
            "https://dev.meta.ai/docs/pricing-rate-limits",
        ]:
            self.assertIn(url, src, f"sitecheck should cover {url}")

    def test_recipe_modules_import_with_a_dummy_key(self):
        # api modules read the key at call time; a dummy string must be enough to import.
        os.environ["META_API_KEY"] = "test-dummy-key"
        from muse_guide import ask, factcheck, pricecheck, morning, spacetracker, sitecheck
        self.assertTrue(callable(ask.ask))
        self.assertTrue(callable(factcheck.factcheck))
        self.assertTrue(callable(pricecheck.check))
        self.assertTrue(callable(morning.build_briefing))
        self.assertTrue(callable(spacetracker.add))
        self.assertTrue(callable(sitecheck.sitecheck))


class TestGuideIntegrity(unittest.TestCase):
    def test_readme_docs_table_links_all_exist(self):
        readme = open(os.path.join(ROOT, "README.md")).read()
        for target in sorted(set(re.findall(r"\((docs/[a-z0-9-]+\.md)\)", readme))):
            self.assertTrue(
                os.path.exists(os.path.join(ROOT, target)),
                f"README links to {target}, which does not exist",
            )

    def test_changelog_and_citation_match_version(self):
        changelog = open(os.path.join(ROOT, "CHANGELOG.md")).read()
        self.assertIn("## 0.1.0", changelog)
        citation = open(os.path.join(ROOT, "CITATION.cff")).read()
        self.assertIn("version: 0.1.0", citation)
        self.assertIn("date-released: 2026-12-06", citation)

    def test_social_preview_assets_exist(self):
        self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "assets", "social-preview.png")))
        self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "assets", "social-preview.svg")))


if __name__ == "__main__":
    unittest.main()
