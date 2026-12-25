import sqlite3

import pytest

from cyberpink.adapters.sqlite.repository import SqliteRepository
from cyberpink.adapters.wiki.images import WikiImages
from cyberpink.application.characters import CharacterService
from cyberpink.application.export import agent_request, roadmap_as_text
from cyberpink.domain.character import Field, Reset
from cyberpink.domain.errors import BelowSpent, CharacterNotFound, DomainError


@pytest.fixture
def service(tmp_path, catalog):
    return CharacterService(SqliteRepository(tmp_path / "test.db", catalog), catalog)


def make_editor(service):
    editor = service.open(service.create("V", "ghost").id)
    editor.set_value(Field.LEVEL, 44)
    editor.set_value(Field.PERK_POINTS, 42)
    editor.set_value(Field.ATTRIBUTE_POINTS, 8)
    editor.set_attribute("Cool", 20)
    return editor


def test_everything_edited_comes_back_from_the_database(service):
    editor = make_editor(service)
    editor.spend_attribute("Intelligence", 9)
    editor.mark_perk("Ninjutsu", True)
    editor.mark_implant("Kerenzikov", True)
    editor.mark_weapon("Overwatch", True)
    editor.mark_pending("attributes", True)
    editor.set_reset(Reset.USED)
    assert service.open(editor.character.id).character == editor.character


def test_game_names_are_stored_in_both_languages(service, tmp_path):
    editor = make_editor(service)
    editor.mark_perk("Ninjutsu", True)
    editor.mark_implant("Kerenzikov", True)
    editor.mark_pending("ranks", True)
    with sqlite3.connect(tmp_path / "test.db") as db:
        attributes = dict(db.execute("SELECT name_en_us, name_pt_br FROM attribute"))
        items = {(kind, en): pt for kind, en, pt in db.execute("SELECT kind, name_en_us, name_pt_br FROM item")}
    assert attributes["Cool"] == "Moral" and attributes["Technical Ability"] == "Habilidade Técnica"
    assert items[("perk", "Ninjutsu")] == service._catalog.perks["Ninjutsu"].title
    assert items[("implant", "Kerenzikov")] and items[("pending", "ranks")] is None


def test_refused_change_is_not_saved(service):
    editor = make_editor(service)
    editor.mark_perk("Ninjutsu", True)
    with pytest.raises(BelowSpent):
        editor.set_value(Field.PERK_POINTS, 0)
    assert service.open(editor.character.id).character.perk_points == 42


def test_characters_are_independent(service):
    original = make_editor(service).character
    clone = service.duplicate(original.id)
    service.rename(clone.id, "Outra V")
    service.open(clone.id).choose_style("ninja")
    assert {(p.name, p.style) for p in service.list_all()} == {("V", "ghost"), ("Outra V", "ninja")}
    service.delete(original.id)
    assert [p.name for p in service.list_all()] == ["Outra V"]
    with pytest.raises(CharacterNotFound):
        service.open(original.id)


def test_name_is_required(service):
    with pytest.raises(DomainError):
        service.create("  ")


def test_export_marks_what_is_already_owned(service, catalog):
    editor = make_editor(service)
    editor.mark_perk("Ninjutsu", True)
    assert "Ninjutsu 3/3 (Moral) [já tenho]" in roadmap_as_text(editor.character, editor.plan, catalog)
    assert '"Ninjutsu"' in agent_request(editor.character, catalog)


def test_images_only_from_the_list_and_stored_on_disk(tmp_path, monkeypatch):
    store = WikiImages(tmp_path, {"Painkiller.png"})
    assert "/4/42/Painkiller.png/" in store.origin("Painkiller.png")
    with pytest.raises(KeyError):
        store.get("../secret")
    monkeypatch.setattr("cyberpink.adapters.wiki.images.urlopen", lambda *a, **k: (_ for _ in ()).throw(OSError()))
    assert store.get("Painkiller.png") is None
    (tmp_path / "Painkiller.png").write_bytes(b"x")
    assert store.get("Painkiller.png") == tmp_path / "Painkiller.png"


def test_every_item_has_an_image(catalog):
    groups = {"perks": catalog.perks, "cyberware": catalog.implants, "weapons": catalog.weapons, "hacks": catalog.hacks,
              "vehicles": [v.name for v in (*catalog.cars, *catalog.motorcycles)]}
    for group, names in groups.items():
        assert not set(names) - set(catalog.images[group])
