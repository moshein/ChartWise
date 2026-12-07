"""Compatibility shim.

All package metadata and configuration live in pyproject.toml. This file
exists only so the legacy command `python setup.py sdist bdist_wheel` still
works; `python -m build` is the recommended way to build.
"""

from setuptools import setup

setup()
