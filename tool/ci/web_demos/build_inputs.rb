# frozen_string_literal: true

module WebDemoBuildInputs
  # Changes under these workspace directories affect generated web applications.
  WORKSPACE_BUILD_DIRECTORIES = %w[lib assets web config].freeze

  # Workspace-local Flutter dependency, analyzer, and code-generation config.
  WORKSPACE_BUILD_FILES = %w[
    pubspec.yaml
    pubspec.lock
    pubspec_overrides.yaml
    analysis_options.yaml
    build.yaml
    l10n.yaml
  ].freeze

  # Root dependency and Flutter toolchain/build configuration affects every demo.
  ROOT_BUILD_DIRECTORIES = %w[config].freeze
  ROOT_BUILD_FILES = %w[
    pubspec.yaml
    pubspec.lock
    pubspec_overrides.yaml
    analysis_options.yaml
    build.yaml
    l10n.yaml
    .fvmrc
    .flutter-version
    .tool-versions
  ].freeze

  # Shared scripts that directly produce the generated web output.
  SHARED_BUILD_FILES = %w[
    tool/ci/web_demos/build.sh
  ].freeze

  module_function

  def workspace_build_input?(path, workspace_path)
    prefix = workspace_path.to_s.sub(%r{/+\z}, "")
    return false if prefix.empty? || prefix == "."
    return false unless path.start_with?("#{prefix}/")

    relative_path = path.delete_prefix("#{prefix}/")

    WORKSPACE_BUILD_FILES.include?(relative_path) ||
      WORKSPACE_BUILD_DIRECTORIES.any? do |directory|
        relative_path == directory || relative_path.start_with?("#{directory}/")
      end
  end

  def rebuild_required?(changed_paths, workspace_paths)
    changed_paths.any? do |path|
      ROOT_BUILD_FILES.include?(path) ||
        ROOT_BUILD_DIRECTORIES.any? { |directory| path == directory || path.start_with?("#{directory}/") } ||
        SHARED_BUILD_FILES.include?(path) ||
        workspace_paths.any? { |workspace_path| workspace_build_input?(path, workspace_path) }
    end
  end
end
