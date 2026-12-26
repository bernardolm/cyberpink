from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ...application.characters import CharacterEditor
from ...domain.catalog import ATTRIBUTES, RELIC, Catalog
from ...domain.planner import Plan
from .markup import Images


@dataclass
class Context:
    """What the views of a character share."""
    editor: CharacterEditor
    catalog: Catalog
    images: Images
    change: Callable[[Callable[[], object]], None]
    open_trees: set[str] = field(default_factory=lambda: {*ATTRIBUTES, RELIC})  # every tree starts open

    @property
    def plan(self) -> Plan | None:
        return self.editor.plan
