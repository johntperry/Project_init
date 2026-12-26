# {{ cookiecutter.project_name }}

![AI Usage: None](https://img.shields.io/badge/AI%20Usage-None-brightgreen?style=flat-square)
![AI Usage: Minimal](https://img.shields.io/badge/AI%20Usage-Minimal-yellowgreen?style=flat-square)
![AI Usage: Significant](https://img.shields.io/badge/AI%20Usage-Significant-orange?style=flat-square)

- **Author:** {{ cookiecutter.author_name }} ({{ cookiecutter.author_affiliation }})
- **Profile:** `{{ cookiecutter.project_type }}`

## Getting Started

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
