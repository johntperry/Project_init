'Generates different project profiles based on expected tasks'

import os
import shutil
import subprocess
import urllib.request
from pathlib import Path

PROJECT_NAME = "{{ cookiecutter.project_name }}"
PROJECT_TYPE = "{{ cookiecutter.project_type }}"
IS_GAME_DEV = PROJECT_TYPE == "game_dev"
INCLUDE_HARDWARE = "{{ cookiecutter.include_hardware }}".lower() == "yes"
USE_JUPYTER = "{{ cookiecutter.use_jupyter }}" == "yes"
INCLUDE_VSCODE = "{{ cookiecutter.include_vscode }}".lower() == "yes"
INIT_GIT = "{{ cookiecutter.init_git }}".lower() == "yes"
SKIP_UV = os.environ.get("PROJECT_INIT_SKIP_UV") == "1"
SKIP_NETWORK = os.environ.get("PROJECT_INIT_SKIP_NETWORK") == "1"


# Common tools
base = [
    "numpy",
]


# Scientific computing
scientific = [
    "scipy",
    "matplotlib",
    "PySide6", # Required to display the pop-ups that appear in matplotlib
    "pandas",
]


# Robotics / simulation
robotics = [
    "mujoco",
    "mediapy",
    "imageio-ffmpeg",
]

# Teaching / demonstration tools
teaching = [
    "manim",
]

# Development tools
dev = [
    "pytest",
]

ai = [
    "torch",    # https://pytorch.org/
]

# Construct profiles
profiles = {
    "minimal": [
        *base,
        *dev,
    ],
    "scientific": [
        *base,
        *scientific,
        *dev,
    ],
    "AI": [
        *base,
        *scientific,
        *dev,
        *ai,
    ],
    "robotics": [
        *base,
        *scientific,
        *robotics,
        *dev,
    ],
    "demonstration": [
        *base,
        *scientific,
        *teaching,
        *dev,
    ]
}

if IS_GAME_DEV:
    packages = []
else:
    packages = profiles[PROJECT_TYPE]

    if USE_JUPYTER:
        packages += [
            "jupyterlab",
            "ipykernel",
        ]

    if not SKIP_UV:
        try:
            subprocess.run(["uv", "venv"], check=True)
            if packages:
                subprocess.run(
                    ["uv", "add", *packages],
                    check=True,
                )
        except (FileNotFoundError, subprocess.CalledProcessError):
            print(
                """
                uv failed while installing dependencies.

                Try running:
                    uv sync

                manually after fixing the issue
                """
            )

# Directory skeletons (all lowercase; populated with .gitkeep placeholders)
STANDARD_DIRS = (
    "code",
    "docs",
    "docs_latex",
    "docs_latex/research_documents",
)

HARDWARE_DIRS = (
    "cad",
    "cad/drawings",
    "cad/manufacturing",
    "cad/manufacturing/gcode",
    "cad/parts",
    "ecad",
    "ots",
)

GODOT_DIRS = (
    "addons",
    "assets/audio/music",
    "assets/audio/sfx",
    "assets/fonts",
    "assets/models",
    "assets/sprites",
    "assets/textures",
    "autoloads",
    "raw_assets",
    "resources",
    "scenes/entities",
    "scenes/levels",
    "scenes/ui",
    "scripts/components",
    "scripts/systems",
    "scripts/utils",
    "shaders",
    "tests",
)


def create_dirs(rel_dirs: tuple[str, ...]) -> None:
    """Create directories (with .gitkeep placeholders) relative to the project root."""
    for rel_dir in rel_dirs:
        dir_path = Path.cwd() / rel_dir
        dir_path.mkdir(parents=True, exist_ok=True)
        gitkeep = dir_path / ".gitkeep"
        if not gitkeep.exists():
            gitkeep.touch()


if IS_GAME_DEV:
    # Remove Python template files/directories
    code_dir = Path.cwd() / "code"
    if code_dir.exists():
        shutil.rmtree(code_dir)

    for rm_file in ("pyproject.toml", "tests/test_smoke.py"):
        rm_path = Path.cwd() / rm_file
        if rm_path.exists():
            rm_path.unlink()

    # Create best-practice Godot 4 folder structure (all lowercase)
    create_dirs(GODOT_DIRS)

    # Tell Godot to ignore non-runtime directories
    for ignore_dir in ("docs", "raw_assets"):
        ignore_path = Path.cwd() / ignore_dir
        ignore_path.mkdir(parents=True, exist_ok=True)
        (ignore_path / ".gdignore").touch()

    # Minimal Godot 4 project file
    project_godot = (
        "; Engine configuration file.\n"
        "; Best edited using the Godot editor.\n\n"
        "config_version=5\n\n"
        "[application]\n\n"
        f'config/name="{PROJECT_NAME}"\n'
        'config/features=PackedStringArray("4.3")\n'
    )
    (Path.cwd() / "project.godot").write_text(project_godot, encoding="utf-8")

    # Normalize line endings for Godot text resources
    gitattributes = (
        "# Normalize EOL for all files that Git considers text files.\n"
        "* text=auto eol=lf\n"
    )
    (Path.cwd() / ".gitattributes").write_text(gitattributes, encoding="utf-8")

    # Minimal Godot-oriented VS Code settings
    if INCLUDE_VSCODE:
        vscode_settings = Path.cwd() / ".vscode" / "settings.json"
        if vscode_settings.parent.is_dir():
            vscode_settings.write_text(
                '{\n'
                '    "files.exclude": {\n'
                '        "**/.godot": true\n'
                '    }\n'
                '}\n',
                encoding="utf-8",
            )
else:
    # Remove robotics files if robotics preset not used
    if PROJECT_TYPE != "robotics":
        robot_dir = Path.cwd() / "code/robot"
        if robot_dir.exists():
            shutil.rmtree(robot_dir)

    create_dirs(STANDARD_DIRS)
    if INCLUDE_HARDWARE:
        create_dirs(HARDWARE_DIRS)


# Check if the user wants to use the vscode preferences
if not INCLUDE_VSCODE:
    vscode_dir = Path.cwd() / ".vscode"
    if vscode_dir.exists():
        shutil.rmtree(vscode_dir)


# ------------ Get most current git cheat-sheet added as a file locally. ------------- #

# Raw URL of the Gist cheat sheet
GIST_URL = "https://gist.github.com/qoomon/5dfcdf8eec66a051ecd85625518cfd13/raw/b9888b4761076c5db987e06d4a532634b7052b75/conventional-commits-cheatsheet.md"

# Target file path inside the generated project
DESTINATION = "CONVENTIONS.md"

if not SKIP_NETWORK:
    try:
        urllib.request.urlretrieve(GIST_URL, DESTINATION)
        print(f"✓ Downloaded latest Git Conventional Commits cheat sheet -> {DESTINATION}")
    except Exception as e:
        print(f"✗ Failed to download cheat sheet: {e}")


# Optionally initialise a git repository
if INIT_GIT:
    try:
        subprocess.run(["git", "init"], check=True)
        print("✓ Initialised git repository")
    except (FileNotFoundError, subprocess.CalledProcessError) as e:
        print(f"✗ Failed to initialise git repository: {e}")

print("Project ready!")