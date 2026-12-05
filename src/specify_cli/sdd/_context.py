"""Project and active-feature discovery shared by SDD entry points."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

from .._project import _resolve_init_dir_override_unrendered, preflight_project_policy
from ..file_helper import FileHelper


def read_state(path: Path) -> dict:
    if not path.exists():
        return {}
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return value


def project_root(directory: Path | None = None) -> Path:
    """Find the nearest project boundary or use the invocation directory."""
    override = _resolve_init_dir_override_unrendered()
    if override is not None:
        return override
    cwd = (directory if directory is not None else Path.cwd()).resolve()
    for root in (cwd, *cwd.parents):
        if (root / ".specify").exists() or (root / ".specify").is_symlink():
            # Global integration manifests live under the home directory.
            if root != cwd and root == safe_path(Path.home(), "."):
                break
            preflight_project_policy(root)
            return root
    preflight_project_policy(cwd)
    return cwd


def safe_path(root: Path, value: str) -> Path:
    path = root / value
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Feature path must stay inside the project: {value}")
    for parent in (path, *path.parents):
        if parent == root:
            break
        if parent.is_symlink():
            raise ValueError(f"Refusing symlinked feature path: {parent}")
    return path.resolve()


def specs_base(root: Path) -> Path:
    """Resolve the default specs location, honoring the legacy root directory."""
    with FileHelper(root) as files:
        try:
            legacy = files.directory_exists("specs")
        except NotADirectoryError:
            legacy = False
    return safe_path(root, "specs" if legacy else "docs/specs")


def discover_feature(root: Path) -> Path | None:
    """Find the latest timestamped spec, falling back to sequential numbering."""
    base = specs_base(root)
    if not base.is_dir():
        return None
    candidates: list[tuple[bool, int, Path]] = []
    for feature in base.iterdir():
        match = re.fullmatch(r"([0-9]{8}-[0-9]{6}|[0-9]{3,})-.+", feature.name)
        if not match or feature.is_symlink() or not feature.is_dir():
            continue
        spec = feature / "spec.md"
        if spec.is_symlink() or not spec.is_file():
            continue
        prefix = match[1]
        candidates.append(("-" in prefix, int(prefix.replace("-", "")), feature))
    return max(candidates)[2] if candidates else None


def active_feature(root: Path) -> tuple[Path, str]:
    """Resolve explicit selection, saved state, or the default numbered spec."""
    state_path = safe_path(root, ".specify/feature.json")
    override = os.environ.get("SPECIFY_FEATURE_DIRECTORY")
    state = read_state(state_path)
    value = override or state.get("feature_directory")
    if value is None and not state_path.parent.is_dir():
        feature = discover_feature(root)
        if feature is not None:
            return feature, feature.relative_to(root).as_posix()
        raise ValueError(
            "No active feature found. Run 'specify feature init' or set SPECIFY_FEATURE_DIRECTORY."
        )
    if not isinstance(value, str) or not value.strip():
        raise ValueError(
            "No active feature found in .specify/feature.json. Run 'specify feature init' first."
        )
    path = safe_path(root, value)
    relative = path.relative_to(root).as_posix()
    if override and state_path.parent.is_dir() and os.environ.get(
        "SPECIFY_FEATURE_NO_PERSIST", ""
    ) not in {"1", "true"}:
        if state.get("feature_directory") != relative:
            state["feature_directory"] = relative
            state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    return path, relative


def branch(feature: Path) -> str:
    return os.environ.get("SPECIFY_FEATURE") or feature.name
