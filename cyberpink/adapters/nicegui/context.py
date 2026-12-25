from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ...application.characters import CharacterEditor
from ...domain.catalog import Catalog
from ...domain.planner import Plan
from .markup import Images


@dataclass
class Context:
    """What the views of a character share."""
    editor: CharacterEditor
    catalog: Catalog
    images: Images
    change: Callable[[Callable[[], object]], None]
    open_trees: set[str] = field(default_factory=set)

    @property
    def plan(self) -> Plan | None:
        return self.editor.plan
