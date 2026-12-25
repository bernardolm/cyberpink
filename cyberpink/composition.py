"""Wires the domain to the adapters. It is the only place that knows all of them."""
from __future__ import annotations

from pathlib import Path

from .adapters.json_catalog.source import JsonCatalog
from .adapters.nicegui.web_app import WebApp
from .adapters.sqlite.repository import SqliteRepository
from .adapters.wiki.images import WikiImages
from .application.characters import CharacterService

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def build_app(data: Path = DATA_DIR) -> WebApp:
    catalog = JsonCatalog(ROOT / "cyberpink" / "data" / "catalog.json").load()
    service = CharacterService(SqliteRepository(data / "cyberpink.db", catalog), catalog)
    images = WikiImages(data / "images", {file for group in catalog.images.values() for file in group.values()})
    web_app = WebApp(service, catalog, images, ROOT / "docs" / "design-system" / "fonts")
    web_app.register()
    return web_app
