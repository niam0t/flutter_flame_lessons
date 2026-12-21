# frozen_string_literal: true

require "fileutils"
require "minitest/autorun"
require "tmpdir"
require_relative "../../../tool/ci/web_demos/manifest"

class WebDemoManifestTest < Minitest::Test
  SHA = "a" * 40

  def test_round_trip
    Dir.mktmpdir do |dir|
      path = File.join(dir, WebDemoManifest::FILENAME)
      WebDemoManifest.write(path, source_sha: SHA, demos: %w[meteor_shower hello_game_loop])
      manifest = WebDemoManifest.load(path)

      assert_equal 1, manifest.fetch("schema_version")
      assert_equal SHA, manifest.fetch("source_sha")
      assert_equal %w[hello_game_loop meteor_shower], manifest.fetch("demos")
    end
  end

  def test_rejects_path_traversal
    assert_raises(ArgumentError) { WebDemoManifest.validate_demo_names!(["../outside"]) }
  end

  def test_rejects_duplicate_names
    assert_raises(ArgumentError) { WebDemoManifest.validate_demo_names!(%w[demo demo]) }
  end

  def test_rejects_invalid_manifest_sha
    Dir.mktmpdir do |dir|
      path = File.join(dir, WebDemoManifest::FILENAME)
      File.write(path, JSON.generate(schema_version: 1, source_sha: "not-a-sha", demos: []))
      assert_raises(ArgumentError) { WebDemoManifest.load(path) }
    end
  end

  def test_discovers_only_workspaces_with_web_scaffolds
    Dir.mktmpdir do |dir|
      File.write(File.join(dir, "pubspec.yaml"), "workspace:\n  - demo_one\n  - demo_two\n")
      %w[demo_one demo_two].each do |name|
        workspace = File.join(dir, name)
        FileUtils.mkdir_p(File.join(workspace, "web"))
        File.write(File.join(workspace, "pubspec.yaml"), "name: #{name}\n")
      end
      File.write(File.join(dir, "demo_one", "web", "index.html"), "<html/>")

      assert_equal %w[demo_one demo_two], WebDemoManifest.workspace_paths(dir)
      assert_equal [{ name: "demo_one", path: "demo_one" }], WebDemoManifest.discover(dir)
    end
  end
end
