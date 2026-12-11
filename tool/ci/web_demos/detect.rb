# frozen_string_literal: true
require "json"
require "open3"
require "tmpdir"
require_relative "manifest"

module WebDemoDetection
  module_function

  def git!(*args)
    stdout, stderr, status = Open3.capture3("git", *args)
    raise "git #{args.join(' ')} failed: #{stderr.strip}" unless status.success?
    stdout
  end

  def git_success?(*args)
    _stdout, _stderr, status = Open3.capture3("git", *args)
    status.success?
  end

  def output!(values)
    File.open(ENV.fetch("GITHUB_OUTPUT"), "a") do |file|
      values.each { |key, value| file.puts("#{key}=#{value}") }
    end
  end

  def run
    event_name = ENV.fetch("EVENT_NAME")
    source_sha = ENV.fetch("SOURCE_SHA")
    git_ref = ENV.fetch("GIT_REF")
    raise "This workflow must run from main (got #{git_ref})" unless git_ref == "refs/heads/main"

    previous_pages_commit = ""
    previous_manifest = nil
    manifest_path = File.join(Dir.tmpdir, "last-workspace-deployment-#{Process.pid}.json")

    # A failed ls-remote is fatal; only a successful empty response means no branch.
    remote_line = git!("ls-remote", "--heads", "origin", "refs/heads/gh-pages")
    unless remote_line.empty?
      remote_sha = remote_line.split("\t", 2).first
      git!("fetch", "--no-tags", "--depth=1", "--update-shallow", "origin",
           "+refs/heads/gh-pages:refs/remotes/origin/gh-pages")
      fetched_sha = git!("rev-parse", "refs/remotes/origin/gh-pages").strip
      raise "gh-pages changed while deployment state was fetched; retry this run" unless fetched_sha == remote_sha
      previous_pages_commit = fetched_sha
      if git_success?("cat-file", "-e", "#{fetched_sha}:#{WebDemoManifest::FILENAME}")
        File.write(manifest_path, git!("show", "#{fetched_sha}:#{WebDemoManifest::FILENAME}"))
        previous_manifest = WebDemoManifest.load(manifest_path)
      end
    end

    puts "No deployment manifest found; treating this as a bootstrap deployment." unless previous_manifest
    workspaces = WebDemoManifest.discover
    current_demos = workspaces.map { |item| item.fetch(:name) }.sort
    old_demos = previous_manifest ? previous_manifest.fetch("demos") : []

    force_all = event_name == "workflow_dispatch" || previous_manifest.nil?
    base_sha = nil
    unless force_all
      last_source_sha = previous_manifest.fetch("source_sha")
      commit_exists = git_success?("cat-file", "-e", "#{last_source_sha}^{commit}")
      is_ancestor = commit_exists && git_success?("merge-base", "--is-ancestor", last_source_sha, source_sha)
      if is_ancestor
        base_sha = last_source_sha
      else
        force_all = true
        puts "::notice::Previous deployment SHA is unavailable or not an ancestor; rebuilding all web demos."
      end
    end

    changed = []
    unless force_all
      changed = git!("diff", "--no-renames", "--name-only", "-z", base_sha, source_sha).split("\0").reject(&:empty?)
    end

    root_resolution_changed = changed.any? { |path| %w[pubspec.yaml pubspec.lock].include?(path) }
    root = YAML.safe_load_file("pubspec.yaml", aliases: false) || {}
    workspace_patterns = root.fetch("workspace", [])
    workspace_area_changed = workspace_patterns.any? do |pattern|
      prefix = pattern.split(/[?*\[{]/, 2).first.to_s.sub(%r{/+\z}, "")
      prefix = "." if prefix.empty?
      changed.any? { |path| prefix == "." || path == prefix || path.start_with?("#{prefix}/") }
    end

    builds = if force_all || root_resolution_changed || workspace_area_changed
      workspaces
    else
      []
    end
    has_builds = !builds.empty?
    should_deploy = has_builds || (!!previous_manifest && old_demos.sort != current_demos)

    output!(
      "matrix" => JSON.generate(include: builds),
      "has_builds" => has_builds,
      "should_deploy" => should_deploy,
      "current_demos" => JSON.generate(current_demos),
      "source_sha" => source_sha,
      "previous_pages_commit" => previous_pages_commit
    )
    puts "Diff base: #{base_sha || '(full rebuild)'}"
    puts "Current demos: #{current_demos.join(', ')}"
    puts "Selected builds: #{builds.map { |item| item.fetch(:name) }.join(', ')}"
    puts "Deployment required: #{should_deploy}"
  ensure
    File.delete(manifest_path) if manifest_path && File.file?(manifest_path)
  end
end

WebDemoDetection.run
