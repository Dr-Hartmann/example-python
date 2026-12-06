# Python examples

A collection of independent Python examples and small projects. Existing examples remain in the repository root; the three standalone repositories have been consolidated under `projects/`.

## Projects

| Directory | Description | Python |
| --- | --- | --- |
| `projects/pytorch-cv/` | Computer-vision training and inference pipeline based on PyTorch and YOLO. See its README for configuration and Docker notes. | `>=3.14` |
| `projects/pyside6/` | Desktop UI example using PySide6 and Qt Quick/QML. | `>=3.13` |
| `projects/random-forest/` | Random Forest example with the associated train/test CSV datasets. | `>=3.13` |

## Running a project

Each project keeps its own `pyproject.toml` and dependency set. Run commands from the corresponding directory to keep environments isolated:

```sh
cd projects/pyside6
uv sync
uv run main.py
```

For the Random Forest example:

```sh
cd projects/random-forest
uv sync
uv run main.py
```

For the computer-vision pipeline:

```sh
cd projects/pytorch-cv
uv sync --dev
uv run train-model
# or
uv run inference-model
```

The computer-vision project targets Python 3.14 or newer and configures the PyTorch CUDA 12.8 package index in its own project manifest. The other projects target Python 3.13 or newer. Do not treat the repository root as a shared environment for all projects.

## Repository layout

- Root-level Python files: existing examples already in `example-python`.
- `projects/pytorch-cv/`: computer-vision project.
- `projects/pyside6/`: PySide6/QML project.
- `projects/random-forest/`: Random Forest project and data.

The pre-trained `bestModel.7z` artifact from the PyTorch CV repository is documented in `projects/pytorch-cv/MODEL_ARTIFACT.md`; it remains in the original repository and is not included in this tree.
