import json
import shutil
import tempfile
import unittest
from pathlib import Path

from check_plugin import GUIDE, check

REPO = Path(__file__).resolve().parents[2]


class CheckPluginTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        for rel in (".claude-plugin", "plugins"):
            shutil.copytree(REPO / rel, self.root / rel)

    def test_current_repo_passes(self):
        self.assertEqual(check(REPO), [])
        self.assertEqual(check(self.root), [])

    def test_version_in_plugin_manifest_fails(self):
        path = self.root / "plugins/aizapzap/.claude-plugin/plugin.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["version"] = "0.1.0"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("version", " ".join(check(self.root)))

    def test_version_in_marketplace_entry_fails(self):
        path = self.root / ".claude-plugin/marketplace.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["plugins"][0]["version"] = "0.1.0"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("version", " ".join(check(self.root)))

    def test_broken_json_fails(self):
        (self.root / "plugins/aizapzap/.mcp.json").write_text("{", encoding="utf-8")
        self.assertIn("invalid JSON", " ".join(check(self.root)))

    def test_em_dash_in_guide_fails(self):
        page = self.root / GUIDE / "fila.md"
        page.write_text(page.read_text(encoding="utf-8") + "\nfoo — bar\n", encoding="utf-8")
        self.assertIn("dash", " ".join(check(self.root)))

    def test_page_without_english_fails(self):
        page = self.root / GUIDE / "fila.md"
        text = page.read_text(encoding="utf-8").replace("## English", "## Ingles")
        page.write_text(text, encoding="utf-8")
        self.assertIn("## English", " ".join(check(self.root)))

    def test_page_missing_from_index_fails(self):
        (self.root / GUIDE / "nova.md").write_text(
            (self.root / GUIDE / "fila.md").read_text(encoding="utf-8"), encoding="utf-8"
        )
        errors = check(self.root)
        self.assertEqual(errors, [f"{GUIDE}/nova.md: not linked from guia/index.md"])


if __name__ == "__main__":
    unittest.main()
