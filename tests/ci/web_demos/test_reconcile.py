import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tool.ci.web_demos import detect, manifest, reconcile


SHA = "b" * 40


class WebDemoReconcileTest(unittest.TestCase):
    def run_reconcile(self, publish: Path, artifacts: Path, demos: list[str], builds: list[dict]):
        environment = {
            "PUBLISH_DIR": str(publish),
            "ARTIFACTS_DIR": str(artifacts),
            "SOURCE_SHA": SHA,
            "CURRENT_DEMOS_JSON": json.dumps(demos),
            "MATRIX_JSON": json.dumps({"include": builds}),
        }
        with patch.dict(os.environ, environment, clear=False):
            reconcile.run()

    def test_deployment_modules_support_package_imports(self):
        self.assertTrue(callable(detect.run))
        self.assertTrue(callable(reconcile.run))

    def test_stages_build_and_writes_manifest(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            publish = root / "publish"
            artifacts = root / "artifacts"
            publish.mkdir()
            source = artifacts / "site-demo"
            source.mkdir(parents=True)
            (source / "index.html").write_text("built site", encoding="utf-8")

            self.run_reconcile(publish, artifacts, ["demo"], [{"name": "demo"}])

            self.assertEqual("built site", (publish / "demo" / "index.html").read_text())
            self.assertTrue((publish / ".nojekyll").is_file())
            result = manifest.load(publish / manifest.FILENAME)
            self.assertEqual(SHA, result["source_sha"])
            self.assertEqual(["demo"], result["demos"])

    def test_removes_obsolete_demos_and_preserves_unbuilt_current_demos(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            publish = root / "publish"
            artifacts = root / "artifacts"
            (publish / "obsolete").mkdir(parents=True)
            (publish / "obsolete" / "index.html").write_text("old", encoding="utf-8")
            (publish / "preserved").mkdir()
            manifest.write(
                publish / manifest.FILENAME, source_sha=SHA, demos=["obsolete", "preserved"]
            )

            self.run_reconcile(publish, artifacts, ["preserved"], [])

            self.assertFalse((publish / "obsolete").exists())
            self.assertTrue((publish / "preserved").is_dir())
            self.assertEqual(["preserved"], manifest.load(publish / manifest.FILENAME)["demos"])

    def test_rejects_builds_not_in_current_inventory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            publish = root / "publish"
            artifacts = root / "artifacts"
            publish.mkdir()
            with self.assertRaises(ValueError):
                self.run_reconcile(publish, artifacts, ["current"], [{"name": "unknown"}])


if __name__ == "__main__":
    unittest.main()
