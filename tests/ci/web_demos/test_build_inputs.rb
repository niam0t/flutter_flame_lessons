# frozen_string_literal: true

require "minitest/autorun"
require_relative "../../../tool/ci/web_demos/build_inputs"

class WebDemoBuildInputsTest < Minitest::Test
  # Includes a future app with a web scaffold. Only discovered web demos are passed.
  WEB_DEMO_WORKSPACE_PATHS = %w[
    brick_breaker
    meteor_shower
    future_project
  ].freeze

  def test_rebuilds_for_any_file_under_workspace_build_directories
    %w[
      lib/main.dart
      lib/components/player.dart
      assets/images/player.png
      web/index.html
      web/icons/Icon-192.png
      config/game_options.json
    ].each do |relative_path|
      path = "future_project/#{relative_path}"
      assert WebDemoBuildInputs.rebuild_required?([path], WEB_DEMO_WORKSPACE_PATHS), path
    end
  end

  def test_ignores_changes_in_workspace_packages_without_web_scaffolds
    refute WebDemoBuildInputs.rebuild_required?(
      ["shared_game_logic/lib/game_rules.dart"],
      WEB_DEMO_WORKSPACE_PATHS
    )
    refute WebDemoBuildInputs.rebuild_required?(
      ["shared_game_logic/pubspec.yaml"],
      WEB_DEMO_WORKSPACE_PATHS
    )
  end

  def test_rebuilds_for_workspace_dependency_and_configuration_files
    %w[
      pubspec.yaml
      pubspec.lock
      pubspec_overrides.yaml
      analysis_options.yaml
      build.yaml
      l10n.yaml
    ].each do |filename|
      path = "future_project/#{filename}"
      assert WebDemoBuildInputs.rebuild_required?([path], WEB_DEMO_WORKSPACE_PATHS), path
    end
  end

  def test_rebuilds_for_root_dependencies_and_toolchain_configuration
    %w[
      pubspec.yaml
      pubspec.lock
      pubspec_overrides.yaml
      analysis_options.yaml
      build.yaml
      l10n.yaml
      .fvmrc
      .flutter-version
      .tool-versions
    ].each do |path|
      assert WebDemoBuildInputs.rebuild_required?([path], WEB_DEMO_WORKSPACE_PATHS), path
    end
  end

  def test_rebuilds_when_shared_root_configuration_changes
    assert WebDemoBuildInputs.rebuild_required?(
      ["config/global_theme.json"],
      WEB_DEMO_WORKSPACE_PATHS
    )
  end

  def test_rebuilds_when_the_shared_web_build_script_changes
    assert WebDemoBuildInputs.rebuild_required?(
      ["tool/ci/web_demos/build.sh"],
      WEB_DEMO_WORKSPACE_PATHS
    )
  end

  def test_does_not_rebuild_for_documentation_tests_or_unlisted_files
    %w[
      README.md
      brick_breaker/README.md
      future_project/README.md
      future_project/docs/README.md
      docs/project-42.md
      future_project/test/player_test.dart
      future_project/examples/demo/lib/main.dart
      .github/workflows/workspace-web-demos.yml
      tool/ci/web_demos/detect.rb
      CHANGELOG.md
    ].each do |path|
      refute WebDemoBuildInputs.rebuild_required?([path], WEB_DEMO_WORKSPACE_PATHS), path
    end
  end

  def test_mixed_changes_rebuild_when_at_least_one_is_build_relevant
    refute WebDemoBuildInputs.rebuild_required?(
      %w[README.md docs/project-42.md future_project/README.md],
      WEB_DEMO_WORKSPACE_PATHS
    )
    assert WebDemoBuildInputs.rebuild_required?(
      %w[README.md future_project/lib/main.dart],
      WEB_DEMO_WORKSPACE_PATHS
    )
  end

  def test_empty_change_set_does_not_require_a_rebuild
    refute WebDemoBuildInputs.rebuild_required?([], WEB_DEMO_WORKSPACE_PATHS)
  end
end
