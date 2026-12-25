from pathlib import Path

import pytest

from cyberpink.adapters.json_catalog.source import JsonCatalog

pytest_plugins = ["nicegui.testing.user_plugin"]

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def catalog():
    return JsonCatalog(ROOT / "cyberpink" / "data" / "catalog.json").load()
