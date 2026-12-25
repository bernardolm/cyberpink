import pytest

from cyberpink.domain.character import Character, Field, Sheet
from cyberpink.domain.errors import BelowSpent, InvalidSpend


@pytest.fixture
def sheet(catalog):
    p = Character("V", level=44, street_cred=50, attribute_points=8, perk_points=10, relic_points=6)
    p.attributes |= {"Body": 9, "Reflexes": 9, "Cool": 15}
    return Sheet(p, catalog)


def test_without_spends_the_numbers_are_free(sheet):
    sheet.set_value(Field.LEVEL, 20)
    sheet.set_attribute("Body", 3)
    sheet.set_value(Field.PERK_POINTS, 0)
    assert (sheet.character.level, sheet.character.attributes["Body"], sheet.character.perk_points) == (20, 3, 0)


def test_perk_points_do_not_fall_below_what_was_spent(sheet):
    sheet.buy_perk("Painkiller")
    with pytest.raises(BelowSpent, match="abaixo de 1"):
        sheet.set_value(Field.PERK_POINTS, 0)
    sheet.set_value(Field.PERK_POINTS, 12)
    assert sheet.character.perk_points == 12


def test_relic_does_not_fall_below_what_was_spent(sheet):
    sheet.buy_perk("Emergency Cloaking")
    with pytest.raises(BelowSpent):
        sheet.set_value(Field.RELIC_POINTS, 2)


def test_level_and_street_cred_only_grow_after_a_spend(sheet):
    sheet.buy_perk("Painkiller")
    for field in (Field.LEVEL, Field.STREET_CRED):
        with pytest.raises(BelowSpent):
            sheet.set_value(field, 10)
    sheet.set_value(Field.LEVEL, 45)
    sheet.refund_perk("Painkiller")
    sheet.set_value(Field.LEVEL, 40)


def test_level_respects_the_attributes_already_distributed(sheet):
    sheet.character.attributes["Cool"] = 20
    with pytest.raises(BelowSpent, match="atributos"):
        sheet.set_value(Field.LEVEL, 5)


def test_attribute_does_not_fall_below_what_the_perk_requires(sheet):
    sheet.buy_perk("Painkiller")
    sheet.set_attribute("Body", 4)
    with pytest.raises(BelowSpent, match="Analgésico"):
        sheet.set_attribute("Body", 3)


def test_capacity_does_not_fall_below_what_is_installed(sheet):
    sheet.set_value(Field.CAPACITY, 200)
    sheet.mark_implant("Kerenzikov", True)
    with pytest.raises(BelowSpent):
        sheet.set_value(Field.CAPACITY, 5)
    sheet.set_value(Field.CAPACITY, None)


def test_spend_and_undo_attribute(sheet):
    sheet.spend_attribute("Body", 15)
    p = sheet.character
    assert (p.attributes["Body"], p.attribute_points) == (15, 2)
    with pytest.raises(BelowSpent, match="Desfazer"):
        sheet.set_attribute("Body", 14)
    sheet.undo_attribute("Body")
    assert (p.attributes["Body"], p.attribute_points, p.spends) == (9, 8, {})


def test_cannot_spend_an_attribute_it_cannot_afford(sheet):
    with pytest.raises(InvalidSpend):
        sheet.spend_attribute("Body", 20)


def test_buying_brings_prerequisites_and_refunding_takes_dependents(sheet, catalog):
    dependent = next(v for v in catalog.perks.values() if v.requires and v.tree == "Body" and v.attribute <= 9)
    sheet.buy_perk(dependent.name)
    assert set(dependent.requires) <= sheet.character.perks
    sheet.refund_perk(dependent.requires[0])
    assert dependent.name not in sheet.character.perks


def test_refuses_perk_without_attribute_or_points(sheet):
    with pytest.raises(InvalidSpend, match="exige"):
        sheet.buy_perk("Overclock")
    sheet.character.perk_points = 0
    with pytest.raises(InvalidSpend, match="restam 0"):
        sheet.buy_perk("Painkiller")
