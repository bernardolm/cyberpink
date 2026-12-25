"""Liga o domínio aos adaptadores. É o único lugar que conhece todos."""
from __future__ import annotations

from pathlib import Path

from .adaptadores.catalogo_json.fonte import CatalogoJson
from .adaptadores.nicegui.aplicativo import Aplicativo
from .adaptadores.sqlite.repositorio import RepositorioSqlite
from .adaptadores.wiki.imagens import ImagensDaWiki
from .aplicacao.personagens import GestaoDePersonagens

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "data"


def montar(dados: Path = DADOS) -> Aplicativo:
    catalogo = CatalogoJson(RAIZ / "cyberpink" / "dados" / "catalogo.json").carregar()
    gestao = GestaoDePersonagens(RepositorioSqlite(dados / "cyberpink.db"), catalogo)
    imagens = ImagensDaWiki(dados / "imagens", {arquivo for grupo in catalogo.imagens.values() for arquivo in grupo.values()})
    aplicativo = Aplicativo(gestao, catalogo, imagens, RAIZ / "design-system" / "fontes")
    aplicativo.registrar()
    return aplicativo
