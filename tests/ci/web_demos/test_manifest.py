import json
import tempfile
import unittest
from pathlib import Path

from tool.ci.web_demos import manifest


SHA = "a" * 40


class WebDemoManifestTest(unittest.TestCase):
    def test_manifest_round_trip(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / manifest.FILENAME
            manifest.write(path, source_sha=SHA, demos=["meteor_shower", "hello_game_loop"])
            result = manifest.load(path)
            self.assertEqual(1, result["schema_version"])
            self.assertEqual(SHA, result["source_sha"])
            self.assertEqual(["hello_game_loop", "meteor_shower"], result["demos"])

    def test_rejects_path_traversal_and_duplicate_names(self):
        for names in (["../outside"], ["demo", "demo"]):
            with self.subTest(names=names), self.assertRaises(ValueError):
                manifest.validate_demo_names(names)

    def test_rejects_invalid_manifest_sha(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / manifest.FILENAME
            path.write_text(json.dumps({
                "schema_version": 1, "source_sha": "not-a-sha", "demos": []
            }), encoding="utf-8")
            with self.assertRaises(ValueError):
                manifest.load(path)

    def test_discovers_only_workspaces_with_web_scaffolds(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "pubspec.yaml").write_text(
                "workspace:\n  - demo_one\n  - demo_two\n", encoding="utf-8"
            )
            for name in ("demo_one", "demo_two"):
                workspace = root / name
                (workspace / "web").mkdir(parents=True)
                (workspace / "pubspec.yaml").write_text(f"name: {name}\n", encoding="utf-8")
            (root / "demo_one" / "web" / "index.html").write_text("<html/>", encoding="utf-8")
            self.assertEqual(["demo_one", "demo_two"], manifest.workspace_paths(root))
            self.assertEqual(
                [{"name": "demo_one", "path": "demo_one"}], manifest.discover(root)
            )


if __name__ == "__main__":
    unittest.main()
