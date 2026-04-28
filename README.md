# Python Todo App

A simple Python command-line todo application designed for Azure DevOps build pipelines and classic editor build tools.

## Files

- `app.py` - main application entry point.
- `src/todo.py` - todo list business logic.
- `tests/test_todo.py` - unit tests for the todo logic.
- `requirements.txt` - project dependencies.
- `build.ps1` - Windows build script.
- `build.cmd` - Windows build command script.
- `azure-pipelines.yml` - example Azure DevOps pipeline.

## Run locally

```powershell
python app.py
```

## Run tests

```powershell
python -m pytest tests
```

## Build locally

```powershell
.uild.ps1
```

or

```cmd
build.cmd
```

## Azure DevOps classic editor

Use the classic editor to add these build steps:

1. Use Python version `3.11`.
2. Install dependencies with `pip install -r requirements.txt`.
3. Run unit tests with `python -m pytest tests`.
4. Run a syntax/build check with `python -m compileall src app.py`.
