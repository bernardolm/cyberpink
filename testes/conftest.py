from pathlib import Path

import pytest

from cyberpink.adaptadores.catalogo_json.fonte import CatalogoJson

pytest_plugins = ["nicegui.testing.user_plugin"]

RAIZ = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def catalogo():
    return CatalogoJson(RAIZ / "cyberpink" / "dados" / "catalogo.json").carregar()
