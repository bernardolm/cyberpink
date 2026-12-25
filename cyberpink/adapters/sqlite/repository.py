from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from ...application.ports import CharacterRepository
from ...domain.catalog import Catalog
from ...domain.character import AttributeSpend, Character, Reset
from ...domain.errors import CharacterNotFound

SCHEMA = Path(__file__).with_name("schema.sql")
COLUMNS = ("name", "level", "street_cred", "attribute_points", "perk_points", "relic_points", "capacity", "reset", "style",
           "recorded_level", "recorded_street_cred")
KIND_FIELDS = {"perk": "perks", "implant": "implants", "weapon": "weapons", "pending": "pending"}


class SqliteRepository(CharacterRepository):
    def __init__(self, file: Path, catalog: Catalog) -> None:
        self._file = file
        self._catalog = catalog
        file.parent.mkdir(parents=True, exist_ok=True)
        with self._connection() as db:
            db.executescript(SCHEMA.read_text(encoding="utf-8"))

    def list_all(self) -> list[Character]:
        with self._connection() as db:
            return [self._hydrate(db, row) for row in db.execute("SELECT * FROM character ORDER BY updated_at DESC, id DESC").fetchall()]

    def get(self, id: int) -> Character:
        with self._connection() as db:
            row = db.execute("SELECT * FROM character WHERE id = ?", (id,)).fetchone()
            if row is None:
                raise CharacterNotFound("Este personagem não existe mais.")
            return self._hydrate(db, row)

    def save(self, character: Character) -> None:
        values = [self._value(character, column) for column in COLUMNS]
        with self._connection() as db:
            if character.id is None:
                placeholders = ", ".join("?" * len(COLUMNS))
                character.id = db.execute(f"INSERT INTO character ({', '.join(COLUMNS)}) VALUES ({placeholders})", values).lastrowid
            else:
                assignments = ", ".join(f"{column} = ?" for column in COLUMNS)
                changed = db.execute(f"UPDATE character SET {assignments}, updated_at = CURRENT_TIMESTAMP WHERE id = ?", [*values, character.id]).rowcount
                if not changed:
                    raise CharacterNotFound("Este personagem não existe mais.")
            self._write_attributes(db, character)
            self._write_items(db, character)

    def delete(self, id: int) -> None:
        with self._connection() as db:
            db.execute("DELETE FROM character WHERE id = ?", (id,))

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        db = sqlite3.connect(self._file)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        try:
            with db:
                yield db
        finally:
            db.close()

    @staticmethod
    def _value(character: Character, column: str) -> object:
        value = getattr(character, column)
        return value.value if isinstance(value, Reset) else value

    @staticmethod
    def _hydrate(db: sqlite3.Connection, row: sqlite3.Row) -> Character:
        character = Character(id=row["id"], **{column: row[column] for column in COLUMNS})
        character.reset = Reset(character.reset)
        for a in db.execute("SELECT * FROM attribute WHERE character_id = ?", (row["id"],)):
            character.attributes[a["name_en_us"]] = a["value"]
            if a["spent_to"] is not None:
                character.spends[a["name_en_us"]] = AttributeSpend(a["spent_from"], a["spent_to"])
        for item in db.execute("SELECT kind, name_en_us FROM item WHERE character_id = ?", (row["id"],)):
            getattr(character, KIND_FIELDS[item["kind"]]).add(item["name_en_us"])
        return character

    def _write_attributes(self, db: sqlite3.Connection, character: Character) -> None:
        db.execute("DELETE FROM attribute WHERE character_id = ?", (character.id,))
        for name, value in character.attributes.items():
            spend = character.spends.get(name)
            db.execute("INSERT INTO attribute (character_id, name_en_us, name_pt_br, value, spent_from, spent_to) VALUES (?, ?, ?, ?, ?, ?)",
                       (character.id, name, self._catalog.attribute_title(name), value, spend and spend.from_value, spend and spend.to_value))

    def _write_items(self, db: sqlite3.Connection, character: Character) -> None:
        db.execute("DELETE FROM item WHERE character_id = ?", (character.id,))
        db.executemany("INSERT INTO item (character_id, kind, name_en_us, name_pt_br) VALUES (?, ?, ?, ?)",
                       [(character.id, kind, name, self._title(kind, name)) for kind, field in KIND_FIELDS.items() for name in sorted(getattr(character, field))])

    def _title(self, kind: str, name: str) -> str | None:
        """The pt-BR name from the catalog. Pending codes are internal and have none."""
        entries = getattr(self._catalog, KIND_FIELDS[kind], None)
        if kind == "pending" or entries is None:
            return None
        return entries[name].title if name in entries else name
