**English** | [Русский](README.md)

# freeCADelka application template

This Python demonstration normalizes whitespace in a designation: `"  Beam   B-1  "` → `Beam B-1`.
It performs no engineering calculation and has no network, filesystem or subprocess permissions.
The template is experimental; it is not an approved design methodology.

Use this template, replace app.yaml identifiers and project metadata, then ask Codex to read AGENTS.md
and help produce requirements, architecture, tests and documented limits. Other languages are welcome.
Install the hash-locked development dependencies in a Python 3.12 venv, run pytest and Ruff, validate the
passport/workflows and build with `python -m build --no-isolation`. Run `python -m twine check dist/*`.
The wheel can be installed locally and exposes the freecadelka-example command.

The manual release workflow packages a candidate on main and uploads short-lived artifacts. It does not
publish to PyPI or approve engineering behavior. Official preview/release decisions remain with maintainers.
[Contributing](CONTRIBUTING.en.md) · [Security](SECURITY.en.md). License: Apache-2.0.
