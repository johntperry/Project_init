# Project_init

[![AI Usage: Minimal](https://img.shields.io/badge/AI%20Usage-Minimal-yellowgreen?style=flat-square)](#ai-usage-disclosure)

A [Cookiecutter](https://cookiecutter.readthedocs.io/) template to quickly scaffold structured engineering, scientific, AI, and robotics projects using `uv`.

## Initialisation

Generate a new project from the command line in your target parent directory:

```bash
python -m cookiecutter https://github.com/johntperry/Project_init.git
```

Follow the prompts to configure the project name, profile, and options.

> **Windows antivirus note:** Because `uv` aggressively caches packages, add exclusions for your `uv` cache and Python directories (adjust paths for your user account):
> - `C:\Users\<user>\AppData\Local\uv\cache\`
> - `C:\Users\<user>\AppData\Roaming\uv\python\`

## Running Code

From the generated project root, run Python files via `uv`:

```bash
uv run python code/<file>.py
```

### Jupyter Video Setup

In Jupyter notebooks, configure `mediapy` to use the `imageio-ffmpeg` binary:

```python
ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
media._config.ffmpeg_name_or_path = ffmpeg_path
```

### MuJoCo Notes

- If updating the pinned MuJoCo / Python versions in the future, check [google-deepmind/mujoco#2275](https://github.com/google-deepmind/mujoco/issues/2275) for cross-version compatibility notes.

## Running Template Tests

Run the template smoke tests from this repository root:

```bash
uv run --with cookiecutter pytest -v
```

---

## Roadmap

### Template Structure & Tooling

- [x] Use all-lowercase directory names in generated projects (`cad/`, `code/`, `docs/`, `docs_latex/`, `ecad/`, `ots/`, `tests/`)
- [x] Separate Zensical Markdown docs (`docs/`) from LaTeX documents (`docs_latex/`)
- [x] Generate a starter `README.md`, `tests/` suite, and optional `git init`
- [x] Add template smoke tests and GitHub Actions CI
- [ ] Move `[tool.pyright]` into the generated `pyproject.toml`, add `[tool.ruff]` defaults, populate `authors`, relax `requires-python`, and install dev tools (`pytest`, `ruff`) via `uv add --dev`
- [ ] Implement `hooks/pre_prompt.py` to inherit defaults from a parent `project_defaults.json` when creating a sub-project
- [ ] Update `latex_init` to stay in sync with these changes

### Documentation

- [ ] Add optional pre-built Zensical documentation scaffolding (e.g., `include_docs` prompt with `zensical.toml`, `docs/index.md`, and SRCF deployment workflow, as in `jp2065_srcf`)

### Starter Libraries & Robotics Template

- [ ] Add reusable Python utilities for common tasks:
  - [ ] `plotting.py` with concise Matplotlib helpers for complex plots
  - [ ] Bundled `.mplstyle` stylesheet (or styling library setup) for consistent figure appearance
- [ ] Modernize `code/robot/sim.py` (`mujoco.viewer.launch_passive`), fix remaining bugs in `control.py`, `lib.py`, `robot.py`, and `analyse.py`, and add `pyarrow` for Parquet export

---

## AI Usage Disclosure

- **Overall level:** `Minimal`
- **Notes:** AI was used minimally for basic boilerplate, template documentation updates, and smoke tests, with changes reviewed manually.

| Area | Level | Notes |
| --- | --- | --- |
| Core code | `None` | Template structure and hooks maintained manually |
| Tests & boilerplate | `Minimal` | Assisted with starter tests and template boilerplate |
| UI & assets | `None` | No custom UI assets |
| Docs & prose | `Minimal` | Assisted with concise README and disclosure updates |
