"""Smoke tests for the Project_init cookiecutter template."""

import ast
import json
import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

PROFILES = ["minimal", "scientific", "AI", "robotics", "demonstration"]

REQUIRED_DIRS = [
    "cad",
    "cad/drawings",
    "cad/manufacturing",
    "cad/manufacturing/gcode",
    "cad/parts",
    "code",
    "docs",
    "docs_latex",
    "docs_latex/research_documents",
    "ecad",
    "ots",
    "tests",
]


def _cookiecutter_cmd() -> list[str]:
    cli = shutil.which("cookiecutter")
    if cli:
        return [cli]
    return [sys.executable, "-m", "cookiecutter"]


@pytest.fixture(scope="session")
def template_dir(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Copy only template sources into a clean directory so cookiecutter skips .venv/.git."""
    clean_dir = tmp_path_factory.mktemp("template")
    shutil.copy2(REPO_ROOT / "cookiecutter.json", clean_dir / "cookiecutter.json")
    shutil.copytree(REPO_ROOT / "hooks", clean_dir / "hooks")
    shutil.copytree(
        REPO_ROOT / "{{cookiecutter.project_slug}}",
        clean_dir / "{{cookiecutter.project_slug}}",
    )
    return clean_dir


def render_template(template_dir: Path, tmp_path: Path, **extra_context: str) -> Path:
    """Render the cookiecutter template into tmp_path with network/uv skipped."""
    replay_dir = tmp_path / ".cookiecutter_replay"
    replay_dir.mkdir(exist_ok=True)
    config_file = tmp_path / "cookiecutter_config.yaml"
    config_file.write_text(f"replay_dir: {replay_dir}\n", encoding="utf-8")

    output_dir = tmp_path / "out"
    output_dir.mkdir(exist_ok=True)

    cmd = [
        *_cookiecutter_cmd(),
        str(template_dir),
        "--no-input",
        "--config-file",
        str(config_file),
        "--output-dir",
        str(output_dir),
    ]
    for key, value in extra_context.items():
        cmd.append(f"{key}={value}")

    env = os.environ.copy()
    env["PROJECT_INIT_SKIP_UV"] = "1"
    env["PROJECT_INIT_SKIP_NETWORK"] = "1"

    result = subprocess.run(cmd, env=env, capture_output=True, text=True)
    assert result.returncode == 0, (
        f"cookiecutter failed (rc={result.returncode}):\n"
        f"STDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
    )

    project_slug = extra_context.get(
        "project_slug",
        extra_context.get("project_name", "My Personal Project")
        .lower()
        .replace(" ", "_"),
    )
    project_dir = output_dir / project_slug
    assert project_dir.is_dir(), f"Expected generated directory {project_dir}"
    return project_dir


@pytest.mark.parametrize("project_type", PROFILES)
def test_generate_all_profiles(template_dir: Path, tmp_path: Path, project_type: str):
    project_dir = render_template(
        template_dir,
        tmp_path,
        project_type=project_type,
        init_git="no",
    )

    # All generated directories must be strictly lowercase
    for path in project_dir.rglob("*"):
        if path.is_dir():
            assert path.name == path.name.lower(), (
                f"Non-lowercase directory found: {path.relative_to(project_dir)}"
            )

    # Core lowercase directory structure
    for rel_dir in REQUIRED_DIRS:
        assert (project_dir / rel_dir).is_dir(), f"Missing directory: {rel_dir}"

    # Robotics directory present iff robotics profile
    robot_dir = project_dir / "code" / "robot"
    assert robot_dir.is_dir() == (project_type == "robotics")

    # Starter files exist and have no unrendered Jinja delimiters
    for rel_file in ["README.md", "pyproject.toml", "project_defaults.json", ".gitignore", "tests/test_smoke.py"]:
        file_path = project_dir / rel_file
        assert file_path.is_file(), f"Missing file: {rel_file}"
        content = file_path.read_text(encoding="utf-8")
        assert "{{" not in content and "}}" not in content, (
            f"Unrendered Jinja template tag in {rel_file}"
        )

    # Valid TOML and JSON configs
    pyproject = tomllib.loads((project_dir / "pyproject.toml").read_text(encoding="utf-8"))
    assert pyproject["project"]["name"] == "my_personal_project"

    defaults = json.loads((project_dir / "project_defaults.json").read_text(encoding="utf-8"))
    assert defaults["project_slug"] == "my_personal_project"

    # All generated Python files parse cleanly
    for py_file in project_dir.rglob("*.py"):
        ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))

    # Generated project's starter test passes
    test_run = subprocess.run(
        [sys.executable, "-m", "pytest"],
        cwd=project_dir,
        capture_output=True,
        text=True,
    )
    assert test_run.returncode == 0, (
        f"Generated project tests failed:\n{test_run.stdout}\n{test_run.stderr}"
    )


@pytest.mark.parametrize("include_hardware", ["yes", "no"])
def test_include_hardware_option(template_dir: Path, tmp_path: Path, include_hardware: str):
    project_dir = render_template(
        template_dir,
        tmp_path,
        include_hardware=include_hardware,
        init_git="no",
    )
    has_hw = include_hardware == "yes"

    for hw_dir in ("cad", "ecad", "ots"):
        assert (project_dir / hw_dir).is_dir() == has_hw

    readme = (project_dir / "README.md").read_text(encoding="utf-8")
    gitignore = (project_dir / ".gitignore").read_text(encoding="utf-8")

    for token in ("cad/", "ecad/", "ots/"):
        assert (token in readme) == has_hw
    assert ("/ots/*" in gitignore) == has_hw
    assert ("*.step" in gitignore) == has_hw

    if not has_hw:
        readme_lower = readme.lower()
        gitignore_lower = gitignore.lower()
        for term in ("cad", "ecad", "ots"):
            assert term not in readme_lower, f"Unexpected '{term}' in software-only README.md"
            assert term not in gitignore_lower, f"Unexpected '{term}' in software-only .gitignore"


@pytest.mark.parametrize("include_vscode", ["yes", "no"])
def test_vscode_option(template_dir: Path, tmp_path: Path, include_vscode: str):
    project_dir = render_template(
        template_dir,
        tmp_path,
        include_vscode=include_vscode,
        init_git="no",
    )
    settings = project_dir / ".vscode" / "settings.json"
    assert settings.is_file() == (include_vscode == "yes")


@pytest.mark.parametrize("init_git", ["yes", "no"])
def test_init_git_option(template_dir: Path, tmp_path: Path, init_git: str):
    project_dir = render_template(template_dir, tmp_path, init_git=init_git)
    assert (project_dir / ".git").is_dir() == (init_git == "yes")


@pytest.mark.parametrize("include_vscode", ["yes", "no"])
def test_game_dev_profile(template_dir: Path, tmp_path: Path, include_vscode: str):
    project_dir = render_template(
        template_dir,
        tmp_path,
        project_type="game_dev",
        include_hardware="yes",
        include_vscode=include_vscode,
        init_git="no",
    )

    # All generated directories must be strictly lowercase
    for path in project_dir.rglob("*"):
        if path.is_dir():
            assert path.name == path.name.lower(), (
                f"Non-lowercase directory found: {path.relative_to(project_dir)}"
            )

    # Best-practice Godot 4 folder structure
    godot_dirs = [
        "addons",
        "assets",
        "assets/audio",
        "assets/audio/music",
        "assets/audio/sfx",
        "assets/fonts",
        "assets/models",
        "assets/sprites",
        "assets/textures",
        "autoloads",
        "docs",
        "raw_assets",
        "resources",
        "scenes",
        "scenes/entities",
        "scenes/levels",
        "scenes/ui",
        "scripts",
        "scripts/components",
        "scripts/systems",
        "scripts/utils",
        "shaders",
        "tests",
    ]
    for rel_dir in godot_dirs:
        assert (project_dir / rel_dir).is_dir(), f"Missing Godot directory: {rel_dir}"

    # Godot-specific files exist and have no unrendered Jinja delimiters
    for rel_file in [
        "README.md",
        "project.godot",
        ".gitattributes",
        ".gitignore",
        "project_defaults.json",
        "docs/.gdignore",
        "raw_assets/.gdignore",
    ]:
        file_path = project_dir / rel_file
        assert file_path.is_file(), f"Missing file: {rel_file}"
        content = file_path.read_text(encoding="utf-8")
        assert "{{" not in content and "}}" not in content, (
            f"Unrendered Jinja template tag in {rel_file}"
        )

    # Python / engineering directories and files are removed
    for absent_path in ("cad", "ecad", "ots", "code", "docs_latex", "pyproject.toml", "tests/test_smoke.py"):
        assert not (project_dir / absent_path).exists(), f"Unexpected path in game_dev project: {absent_path}"

    # Config sanity checks
    defaults = json.loads((project_dir / "project_defaults.json").read_text(encoding="utf-8"))
    assert defaults["project_slug"] == "my_personal_project"

    gitignore = (project_dir / ".gitignore").read_text(encoding="utf-8")
    assert ".godot/" in gitignore

    readme = (project_dir / "README.md").read_text(encoding="utf-8")
    assert "project.godot" in readme

    project_godot = (project_dir / "project.godot").read_text(encoding="utf-8")
    assert 'config/name="My Personal Project"' in project_godot

    # VS Code option respected
    settings = project_dir / ".vscode" / "settings.json"
    assert settings.is_file() == (include_vscode == "yes")
    if include_vscode == "yes":
        settings_data = json.loads(settings.read_text(encoding="utf-8"))
        assert "**/.godot" in settings_data["files.exclude"]
