# Property based testing workshop

Exercises taken from [PBT workshop at FCUP](https://github.com/pbv/pbt-workshop), with solutions provided.

Aside from the solutions, this also contains the following changes:
- Add `pyproject.toml` to each exercise folder by using `uv init --bare`.
- Add `.gitignore` to each exercise folder.
- Add `hypothesis` as dependency, `pytest`, `ruff` and `pyrefly` as development dependencies.
- Add multiple linters to `ruff` (see `pyproject.toml`)
- Provide type hints for every function

The following actions are available and were used:
- Format source code: `uv run ruff format`
- Lint source code: `uv run ruff lint --fix`
- Type hint check: `uv run pyrefly check`
- Run tests: `uv run pytest`

## Tools

Required:
- [uv](https://docs.astral.sh/uv/)

Recommended:
- Editor: [vscode](https://code.visualstudio.com/) or [helix](https://helix-editor.com/)
