from __future__ import annotations

import importlib.metadata

import lime_sites


def test_module_version_matches_distribution_metadata() -> None:
    assert lime_sites.__version__ == importlib.metadata.version("lime-sites-sdk")
