import unittest

from tool.ci.web_demos.build_inputs import affected_workspaces, rebuild_required

WEB_DEMO_WORKSPACE_PATHS = ["brick_breaker", "meteor_shower", "future_project"]


class WebDemoBuildInputsTest(unittest.TestCase):
    def test_rebuilds_for_workspace_build_directories(self):
        for relative in (
            "lib/main.dart", "lib/components/player.dart", "assets/images/player.png",
            "web/index.html", "web/icons/Icon-192.png", "config/game_options.json",
        ):
            with self.subTest(path=relative):
                self.assertTrue(rebuild_required(
                    [f"future_project/{relative}"], WEB_DEMO_WORKSPACE_PATHS
                ))

    def test_ignores_workspace_packages_without_web_scaffolds(self):
        for path in ("shared_game_logic/lib/game_rules.dart", "shared_game_logic/pubspec.yaml"):
            with self.subTest(path=path):
                self.assertFalse(rebuild_required([path], WEB_DEMO_WORKSPACE_PATHS))

    def test_rebuilds_for_workspace_dependency_and_configuration_files(self):
        for filename in (
            "pubspec.yaml", "pubspec.lock", "pubspec_overrides.yaml",
            "analysis_options.yaml", "build.yaml", "l10n.yaml",
        ):
            with self.subTest(path=filename):
                self.assertTrue(rebuild_required(
                    [f"future_project/{filename}"], WEB_DEMO_WORKSPACE_PATHS
                ))

    def test_rebuilds_for_root_dependencies_and_toolchain_configuration(self):
        for path in (
            "pubspec.yaml", "pubspec.lock", "pubspec_overrides.yaml",
            "analysis_options.yaml", "build.yaml", "l10n.yaml",
            ".fvmrc", ".flutter-version", ".tool-versions",
        ):
            with self.subTest(path=path):
                self.assertTrue(rebuild_required([path], WEB_DEMO_WORKSPACE_PATHS))

    def test_rebuilds_for_root_config_and_shared_build_script(self):
        self.assertTrue(rebuild_required(["config/global_theme.json"], WEB_DEMO_WORKSPACE_PATHS))
        self.assertTrue(rebuild_required(["tool/ci/web_demos/build.sh"], WEB_DEMO_WORKSPACE_PATHS))

    def test_ignores_documentation_tests_and_unlisted_files(self):
        for path in (
            "README.md", "brick_breaker/README.md", "future_project/README.md",
            "future_project/docs/README.md", "docs/project-42.md",
            "future_project/test/player_test.dart", "future_project/examples/demo/lib/main.dart",
            ".github/workflows/workspace-web-demos.yml", "tool/ci/web_demos/detect.py",
            "CHANGELOG.md",
        ):
            with self.subTest(path=path):
                self.assertFalse(rebuild_required([path], WEB_DEMO_WORKSPACE_PATHS))

    def test_selects_only_the_affected_workspace(self):
        self.assertEqual(
            ["future_project"],
            affected_workspaces(["future_project/lib/main.dart"], WEB_DEMO_WORKSPACE_PATHS),
        )

    def test_root_build_inputs_select_all_web_workspaces(self):
        self.assertEqual(
            sorted(WEB_DEMO_WORKSPACE_PATHS),
            affected_workspaces(["config/global_theme.json"], WEB_DEMO_WORKSPACE_PATHS),
        )

    def test_non_build_changes_select_no_workspaces(self):
        self.assertEqual(
            [],
            affected_workspaces(["README.md", "docs/project-42.md"], WEB_DEMO_WORKSPACE_PATHS),
        )

    def test_mixed_changes(self):
        self.assertFalse(rebuild_required(
            ["README.md", "docs/project-42.md", "future_project/README.md"],
            WEB_DEMO_WORKSPACE_PATHS,
        ))
        self.assertTrue(rebuild_required(
            ["README.md", "future_project/lib/main.dart"], WEB_DEMO_WORKSPACE_PATHS
        ))

    def test_empty_change_set(self):
        self.assertFalse(rebuild_required([], WEB_DEMO_WORKSPACE_PATHS))


if __name__ == "__main__":
    unittest.main()
