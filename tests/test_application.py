import json
import sqlite3

import pytest

from cyberpink.adapters.sqlite.repository import SqliteRepository
from cyberpink.adapters.images.images import Images
from cyberpink.adapters.nicegui.markup import Images as MarkupImages
from cyberpink.application.characters import CharacterService
from cyberpink.application.export import agent_request, roadmap_as_text
from cyberpink.domain.character import Field, Reset
from cyberpink.domain.errors import BelowSpent, CharacterNotFound, DomainError


@pytest.fixture
def service(tmp_path, catalog):
    return CharacterService(SqliteRepository(tmp_path / "test.db", catalog), catalog)


def make_editor(service):
    editor = service.open(service.create("V", "stealth", ("precision",)).id)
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
    editor.mark_vehicle(service._catalog.cars[0].name, True)
    editor.set_reset(Reset.USED)
    assert service.open(editor.character.id).character == editor.character


def test_save_now_writes_the_character(service):
    editor = make_editor(service)
    editor.character.name = "Forçado"
    editor.save()
    assert service.open(editor.character.id).character.name == "Forçado"


def test_game_names_are_stored_in_both_languages(service, tmp_path):
    editor = make_editor(service)
    editor.mark_perk("Ninjutsu", True)
    editor.mark_implant("Kerenzikov", True)
    motorcycle = service._catalog.motorcycles[0]
    editor.mark_vehicle(motorcycle.name, True)
    with sqlite3.connect(tmp_path / "test.db") as db:
        attributes = dict(db.execute("SELECT name_en_us, name_pt_br FROM attribute"))
        items = {(kind, en): pt for kind, en, pt in db.execute("SELECT kind, name_en_us, name_pt_br FROM item")}
    assert attributes["Cool"] == "Moral" and attributes["Technical Ability"] == "Habilidade Técnica"
    assert items[("perk", "Ninjutsu")] == service._catalog.perks["Ninjutsu"].title
    assert items[("implant", "Kerenzikov")]
    assert items[("vehicle", motorcycle.name)] == motorcycle.title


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
    service.open(clone.id).choose_archetype("blades")
    assert {(p.name, p.archetype, p.weapon_classes) for p in service.list_all()} == {("V", "stealth", ("precision",)), ("Outra V", "blades", ("precision",))}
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
    editor.mark_vehicle(catalog.cars[0].name, True)
    assert "Ninjutsu 3/3 (Moral) [já tenho]" in roadmap_as_text(editor.character, editor.plan, catalog)
    request = agent_request(editor.character, catalog)
    assert json.loads(request[request.index("{"):])["vehicles"] == [catalog.cars[0].name]
    assert '"Ninjutsu"' in request and '"archetype": "stealth"' in request and '"weaponClasses": [\n    "precision"\n  ]' in request


def test_choosing_an_archetype_preselects_its_first_weapon_class(service, catalog):
    editor = service.open(service.create("V").id)
    assert editor.plan is None
    editor.choose_archetype("gunslinger")
    assert editor.character.weapon_classes == (catalog.archetypes["gunslinger"].weapon_classes[0],) and editor.plan is not None
    editor.toggle_weapon_class("precision")
    editor.choose_archetype("netrunner")
    assert service.open(editor.character.id).character.weapon_classes == ("handguns", "precision")


def test_at_most_two_weapon_classes(service):
    editor = service.open(service.create("V", "tank", ("shotgun_lmg", "blunt")).id)
    with pytest.raises(DomainError, match="no máximo 2"):
        editor.toggle_weapon_class("blades")
    editor.toggle_weapon_class("shotgun_lmg")
    editor.toggle_weapon_class("blades")
    assert service.open(editor.character.id).character.weapon_classes == ("blunt", "blades")
    editor.set_weapon_classes(())
    assert editor.plan is None
    with pytest.raises(DomainError):
        editor.set_weapon_classes(("handguns", "precision", "smart"))


def test_weapon_classes_are_stored_as_codes(service, tmp_path):
    make_editor(service)
    with sqlite3.connect(tmp_path / "test.db") as db:
        assert db.execute("SELECT archetype, weapon_class_1, weapon_class_2 FROM character").fetchone() == ("stealth", "precision", None)


def test_images_only_from_the_list_and_read_from_disk(tmp_path):
    store = Images(tmp_path, {"Painkiller.png"})
    with pytest.raises(KeyError):
        store.get("../secret")
    assert store.get("Painkiller.png") is None
    (tmp_path / "Painkiller.png").write_bytes(b"x")
    assert store.get("Painkiller.png") == tmp_path / "Painkiller.png"


def test_image_without_local_file_renders_nothing(catalog, tmp_path):
    file = catalog.images["vehicles"][catalog.cars[0].name]
    html = MarkupImages(catalog, Images(tmp_path, {file}))
    assert html.image("vehicles", catalog.cars[0].name) == ""
    (tmp_path / file).write_bytes(b"x")
    assert 'src="/img/' in html.image("vehicles", catalog.cars[0].name)


def test_every_item_has_an_image(catalog):
    groups = {"perks": catalog.perks, "cyberware": catalog.implants, "weapons": catalog.weapons, "hacks": catalog.hacks,
              "vehicles": [v.name for v in (*catalog.cars, *catalog.motorcycles)]}
    for group, names in groups.items():
        assert not set(names) - set(catalog.images[group])
