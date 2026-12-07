# Publishing chartwise to PyPI

All commands are for Windows PowerShell, run from the project root
(the folder that contains `pyproject.toml`).

## 1. One-time setup

1. Create accounts on **https://test.pypi.org** and **https://pypi.org** (they are separate),
   and turn on two-factor authentication (PyPI requires it).
2. On each site go to *Account settings → API tokens → Add API token*
   (scope: "Entire account" for the very first upload; after that you can scope it to `chartwise`).
3. Create and activate a virtual environment, then install the tools:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## 2. Before every release

1. Run the tests: `pytest`
2. Bump `__version__` in `src/chartwise/__init__.py` (PyPI never accepts the same version twice).
   `pyproject.toml` reads the version from there, so it is the only place to change it.
3. Delete the old build output: `Remove-Item -Recurse -Force dist -ErrorAction SilentlyContinue`

## 3. Build

```powershell
python -m build
python -m twine check dist/*
```

This writes `dist/chartwise-X.Y.Z.tar.gz` (source) and `dist/chartwise-X.Y.Z-py3-none-any.whl` (wheel).

The command in the instructor's guide gives the same two files and also works,
because `setup.py` is a thin shim that reads `pyproject.toml`
(setuptools prints a deprecation warning for it, which is expected):

```powershell
python setup.py sdist bdist_wheel
```

`python -m build` is preferred because it builds in a clean, isolated environment.

## 4. Rehearse on TestPyPI

```powershell
python -m twine upload --repository testpypi dist/*
```

Username: `__token__` · Password: your **TestPyPI** token (starts with `pypi-`).

Check the install from a fresh environment (dependencies come from real PyPI):

```powershell
py -m venv $env:TEMP\cw-test
& $env:TEMP\cw-test\Scripts\python -m pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ chartwise
& $env:TEMP\cw-test\Scripts\python -c "import chartwise; print(chartwise.__version__)"
```

## 5. Publish for real

```powershell
python -m twine upload dist/*
```

Username: `__token__` · Password: your **PyPI** token.
The package is then live at https://pypi.org/project/chartwise/ and installable with `pip install chartwise`.

## 6. Tag the release on GitHub

```powershell
git tag v0.1.0
git push origin v0.1.0
```

## Optional: publish automatically from GitHub

Instead of tokens you can use PyPI "Trusted Publishing": on pypi.org add a trusted
publisher for `moshein/data_visualization_library`, then add a GitHub Actions workflow
that runs `python -m build` and `pypa/gh-action-pypi-publish` whenever you push a tag.
