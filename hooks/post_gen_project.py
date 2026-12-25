'Generates different project profiles based on expected tasks'

import os
import shutil
import subprocess
import urllib.request
from pathlib import Path

PROJECT_TYPE = "{{ cookiecutter.project_type }}"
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

# Remove hardware directories if the project has no physical hardware components
if not INCLUDE_HARDWARE:
    for hw_dir in ("cad", "ecad", "ots"):
        hw_path = Path.cwd() / hw_dir
        if hw_path.exists():
            shutil.rmtree(hw_path)


# Remove robotics files if robotics preset not used
if PROJECT_TYPE != "robotics":
    robot_dir = Path.cwd() / "code/robot"
    if robot_dir.exists():
        shutil.rmtree(robot_dir)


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