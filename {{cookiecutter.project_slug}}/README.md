# {{ cookiecutter.project_name }}

<!-- Keep only the badge that matches this repository's AI usage level -->
[![AI Usage: None](https://img.shields.io/badge/AI%20Usage-None-brightgreen?style=flat-square)](#ai-usage-disclosure)
[![AI Usage: Minimal](https://img.shields.io/badge/AI%20Usage-Minimal-yellowgreen?style=flat-square)](#ai-usage-disclosure)
[![AI Usage: Moderate](https://img.shields.io/badge/AI%20Usage-Moderate-yellow?style=flat-square)](#ai-usage-disclosure)
[![AI Usage: Significant](https://img.shields.io/badge/AI%20Usage-Significant-orange?style=flat-square)](#ai-usage-disclosure)

- **Author:** {{ cookiecutter.author_name }} ({{ cookiecutter.author_affiliation }})
- **Profile:** `{{ cookiecutter.project_type }}`

## Getting Started

{% if cookiecutter.project_type == "game_dev" -%}
Open the project root (`project.godot`) in **Godot 4**.

## Project Structure

```text
{{ cookiecutter.project_slug }}/
├── addons/               # Third-party and editor plugins
├── assets/               # Imported runtime assets (audio, fonts, models, sprites, textures)
│   ├── audio/
│   │   ├── music/
│   │   └── sfx/
│   ├── fonts/
│   ├── models/
│   ├── sprites/
│   └── textures/
├── autoloads/            # Singleton / autoload scripts and scenes
├── docs/                 # Game design docs & project documentation (.gdignore)
├── raw_assets/           # Source art/audio files (Blender, Aseprite, etc.; .gdignore)
├── resources/            # Custom Resource (.tres/.res) definitions and data
├── scenes/               # Packed scenes (.tscn) organized by domain
│   ├── entities/
│   ├── levels/
│   └── ui/
├── scripts/              # GDScript source files (.gd)
│   ├── components/
│   ├── systems/
│   └── utils/
├── shaders/              # Shader files (.gdshader)
├── tests/                # Automated tests (e.g. GUT / GdUnit4)
├── .gitattributes        # Line-ending normalization
├── project.godot         # Godot 4 project configuration
└── project_defaults.json # Project metadata defaults
```

## Documentation

- **`docs/`**: Markdown documentation and game design documents (ignored by Godot via `.gdignore`).
- **`raw_assets/`**: Source art and audio files kept outside Godot's asset importer (via `.gdignore`).
{%- else -%}
Install or sync dependencies with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Run a Python script:

```bash
uv run python code/<script>.py
```

Run tests:

```bash
uv run pytest
```
## Project Structure

```text
{{ cookiecutter.project_slug }}/{% if cookiecutter.include_hardware == "yes" %}
├── cad/                  # CAD models, drawings, parts, and manufacturing/G-code
│   ├── drawings/
│   ├── manufacturing/
│   │   └── gcode/
│   └── parts/{% endif %}
├── code/                 # Source code{% if cookiecutter.project_type == "robotics" %}
│   └── robot/            # Robot control, simulation, and physical drivers{% endif %}
├── docs/                 # Project documentation (Zensical / Markdown)
├── docs_latex/           # LaTeX reports and non-Markdown documents
│   └── research_documents/{% if cookiecutter.include_hardware == "yes" %}
├── ecad/                 # Electrical CAD schematics and PCB layouts
├── ots/                  # Off-the-shelf component files (gitignored){% endif %}
├── tests/                # Automated pytest test suite
├── project_defaults.json # Project metadata defaults
└── pyproject.toml        # Project and dependency configuration
```

## Documentation

- **`docs/`**: Markdown documentation for this project, built with Zensical.
- **`docs_latex/`**: LaTeX source files, reports, and reference documents (`docs_latex/research_documents/`) that do not fit into Markdown.
{%- endif %}

## AI Usage Disclosure

- **Overall level:** `None` | `Minimal` | `Moderate` | `Significant` <!-- Keep only the applicable level -->
- **Notes:** <!-- Briefly describe how AI was used and verified -->

| Area | Level | Notes |
| --- | --- | --- |
| Core code | `None` | <!-- e.g., hand-written --> |
| Tests & boilerplate | `None` | <!-- e.g., generated and reviewed --> |
| UI & assets | `None` | <!-- e.g., layout or styling assistance --> |
| Docs & prose | `None` | <!-- e.g., drafting or copy-editing --> |

| Level | Definition |
| --- | --- |
| **None** | Zero AI usage in this repository. |
| **Minimal** | AI used for basic boilerplate and tests. |
| **Moderate** | AI used more significantly for advanced features, or heavily for a smaller portion of the project (e.g., UI design). |
| **Significant** | AI used heavily in all aspects of the project (full "vibe coding"), with the developer solely steering the direction. |
