# frozen_string_literal: true
require "fileutils"
require "json"
require_relative "manifest"

publish_dir = ENV.fetch("PUBLISH_DIR")
artifacts_dir = ENV.fetch("ARTIFACTS_DIR")
source_sha = ENV.fetch("SOURCE_SHA")
current_demos = WebDemoManifest.validate_demo_names!(JSON.parse(ENV.fetch("CURRENT_DEMOS_JSON")))
builds = JSON.parse(ENV.fetch("MATRIX_JSON")).fetch("include")

previous_manifest = WebDemoManifest.load(File.join(publish_dir, WebDemoManifest::FILENAME))
if previous_manifest
  (previous_manifest.fetch("demos") - current_demos).each do |obsolete_name|
    FileUtils.rm_rf(File.join(publish_dir, obsolete_name))
    puts "Removed obsolete demo: #{obsolete_name}"
  end
else
  puts "No previous manifest; preserving existing paths during bootstrap."
end

build_names = builds.map { |item| item.fetch("name") }
WebDemoManifest.validate_demo_names!(build_names)
raise "Build matrix includes a demo not present in the current workspace inventory" unless (build_names - current_demos).empty?

builds.each do |item|
  name = item.fetch("name")
  source = File.join(artifacts_dir, "site-#{name}")
  raise "Missing build artifact for #{name}: #{source}" unless File.directory?(source)
  destination = File.join(publish_dir, name)
  FileUtils.rm_rf(destination)
  FileUtils.mkdir_p(destination)
  Dir.children(source).each do |entry|
    FileUtils.cp_r(File.join(source, entry), File.join(destination, entry), preserve: true)
  end
  puts "Staged demo: #{name}"
end

FileUtils.touch(File.join(publish_dir, ".nojekyll"))
WebDemoManifest.write(
  File.join(publish_dir, WebDemoManifest::FILENAME),
  source_sha: source_sha,
  demos: current_demos
)
