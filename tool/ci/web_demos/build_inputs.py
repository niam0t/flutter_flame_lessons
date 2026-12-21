"""Rules for deciding which workspace web demos need rebuilding."""

WORKSPACE_BUILD_DIRECTORIES = ("lib", "assets", "web", "config")
WORKSPACE_BUILD_FILES = (
    "pubspec.yaml", "pubspec.lock", "pubspec_overrides.yaml",
    "analysis_options.yaml", "build.yaml", "l10n.yaml",
)
ROOT_BUILD_DIRECTORIES = ("config",)
ROOT_BUILD_FILES = (
    "pubspec.yaml", "pubspec.lock", "pubspec_overrides.yaml",
    "analysis_options.yaml", "build.yaml", "l10n.yaml",
    ".fvmrc", ".flutter-version", ".tool-versions",
)
SHARED_BUILD_FILES = ("tool/ci/web_demos/build.sh",)


def workspace_build_input(path: str, workspace_path: str) -> bool:
    prefix = workspace_path.rstrip("/")
    if not prefix or prefix == "." or not path.startswith(f"{prefix}/"):
        return False
    relative_path = path.removeprefix(f"{prefix}/")
    return relative_path in WORKSPACE_BUILD_FILES or any(
        relative_path == directory or relative_path.startswith(f"{directory}/")
        for directory in WORKSPACE_BUILD_DIRECTORIES
    )


def affected_workspaces(changed_paths: list[str], workspaces: list[str]) -> list[str]:
    """Return only web workspaces affected by the changed paths."""
    root_change = any(
        path in ROOT_BUILD_FILES
        or any(path == directory or path.startswith(f"{directory}/")
               for directory in ROOT_BUILD_DIRECTORIES)
        or path in SHARED_BUILD_FILES
        for path in changed_paths
    )
    if root_change:
        return sorted(workspaces)
    return sorted(
        workspace for workspace in workspaces
        if any(workspace_build_input(path, workspace) for path in changed_paths)
    )


def rebuild_required(changed_paths: list[str], workspace_paths: list[str]) -> bool:
    return bool(affected_workspaces(changed_paths, workspace_paths))
