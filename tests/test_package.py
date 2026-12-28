"""Smoke tests for the installed TinyToken package."""

from importlib import import_module
from importlib.metadata import version


def test_package_imports():
    package = import_module("tinytoken")
    assert package.__name__ == "tinytoken"


def test_installed_version_is_available():
    assert version("tinytoken")
