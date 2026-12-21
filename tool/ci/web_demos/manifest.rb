# frozen_string_literal: true
require "json"
require "yaml"

module WebDemoManifest
  FILENAME = ".workspace-demos.json"
  SCHEMA_VERSION = 1
  NAME_PATTERN = /\A[a-zA-Z0-9][a-zA-Z0-9._-]*\z/
  SHA_PATTERN = /\A(?:[0-9a-f]{40}|[0-9a-f]{64})\z/
  module_function

  def validate_demo_names!(names)
    unless names.is_a?(Array) && names.all? { |name| name.is_a?(String) && name.match?(NAME_PATTERN) }
      raise ArgumentError, "Demo names must be simple directory names"
    end
    raise ArgumentError, "Duplicate demo names are not allowed" unless names.uniq.length == names.length
    names
  end

  def load(path)
    return nil unless File.file?(path)
    manifest = JSON.parse(File.read(path))
    raise ArgumentError, "Unsupported deployment manifest schema" unless manifest["schema_version"] == SCHEMA_VERSION
    source_sha = manifest["source_sha"]
    raise ArgumentError, "Deployment manifest has an invalid source_sha" unless source_sha.is_a?(String) && source_sha.match?(SHA_PATTERN)
    { "schema_version" => SCHEMA_VERSION, "source_sha" => source_sha,
      "demos" => validate_demo_names!(manifest["demos"]).sort }
  rescue JSON::ParserError => e
    raise ArgumentError, "Invalid deployment manifest JSON: #{e.message}"
  end

  def write(path, source_sha:, demos:)
    raise ArgumentError, "Invalid source SHA" unless source_sha.match?(SHA_PATTERN)
    manifest = { schema_version: SCHEMA_VERSION, source_sha: source_sha,
                 demos: validate_demo_names!(demos).sort }
    File.write(path, JSON.pretty_generate(manifest) + "\n")
  end

  def workspace_paths(root = Dir.pwd)
    config = YAML.safe_load_file(File.join(root, "pubspec.yaml"), aliases: false) || {}
    patterns = config.fetch("workspace", [])
    unless patterns.is_a?(Array) && patterns.all? { |pattern| pattern.is_a?(String) }
      raise ArgumentError, "Root pubspec.yaml workspace must be an array of path patterns"
    end
    paths = Dir.chdir(root) { patterns.flat_map { |pattern| Dir.glob(pattern) } }
    paths.uniq.sort.select do |path|
      File.directory?(File.join(root, path)) && File.file?(File.join(root, path, "pubspec.yaml"))
    end
  end

  def discover(root = Dir.pwd)
    workspaces = workspace_paths(root)
    eligible = workspaces.select { |path| File.file?(File.join(root, path, "web", "index.html")) }
    collisions = eligible.group_by { |path| File.basename(path) }.select { |_name, matches| matches.length > 1 }
    unless collisions.empty?
      details = collisions.map { |name, matches| "#{name}: #{matches.join(', ')}" }.join("; ")
      raise ArgumentError, "Workspace basename collision(s): #{details}"
    end
    validate_demo_names!(eligible.map { |path| File.basename(path) })
    eligible.map { |path| { name: File.basename(path), path: path } }
  end
end
