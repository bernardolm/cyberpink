"""Imagens do jogo hospedadas na Cyberpunk Wiki, guardadas em disco no primeiro uso."""
from __future__ import annotations

import hashlib
import os
import tempfile
from collections.abc import Collection
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

from ...aplicacao.portas import AcervoDeImagens

BASE = "https://static.wikia.nocookie.net/cyberpunk/images"
LARGURA = 720


class ImagensDaWiki(AcervoDeImagens):
    def __init__(self, pasta: Path, permitidas: Collection[str]) -> None:
        self._pasta = pasta
        self._permitidas = frozenset(permitidas)
        pasta.mkdir(parents=True, exist_ok=True)

    def origem(self, arquivo: str) -> str:
        h = hashlib.md5(arquivo.encode()).hexdigest()
        return f"{BASE}/{h[0]}/{h[:2]}/{quote(arquivo)}/revision/latest/scale-to-width-down/{LARGURA}"

    def obter(self, arquivo: str) -> Path | None:
        if arquivo not in self._permitidas:
            raise KeyError(arquivo)
        local = self._pasta / arquivo
        if not local.exists():
            try:
                self._baixar(arquivo, local)
            except OSError:
                return None
        return local

    def _baixar(self, arquivo: str, local: Path) -> None:
        pedido = Request(self.origem(arquivo), headers={"User-Agent": "Cyberpink/1.0 (uso local)"})
        with urlopen(pedido, timeout=15) as resposta:
            if resposta.headers.get_content_maintype() != "image":
                raise OSError("a resposta não é uma imagem")
            conteudo = resposta.read()
        descritor, temporario = tempfile.mkstemp(dir=self._pasta, suffix=".tmp")
        with os.fdopen(descritor, "wb") as saida:
            saida.write(conteudo)
        os.replace(temporario, local)
