import pytest
from nicegui import ui
from nicegui.testing import User

from cyberpink.composition import build_app
from cyberpink.domain.errors import CharacterNotFound


@pytest.fixture
def web_app(user: User, tmp_path):
    return build_app(tmp_path)


def texts(user: User) -> str:
    with user:
        return " ".join(e.content for e in user.client.elements.values() if isinstance(e, ui.html))


async def test_list_opens_empty_and_shows_created(user: User, web_app):
    await user.open("/")
    assert "Nenhum personagem ainda" in texts(user)
    web_app.service.create("<b>Jackie</b>")
    await user.open("/")
    assert "&lt;b&gt;Jackie&lt;/b&gt;" in texts(user) and "<b>Jackie</b>" not in texts(user)


async def test_page_shows_plan_with_images_and_fan_notice(user: User, web_app):
    v = web_app.service.create("V", "stealth", ("precision",))
    await user.open(f"/character/{v.id}")
    page = texts(user)
    assert "Roteiro de compra" in page and page.count('src="/img/') >= 12
    assert "sem aprovação ou endosso da CD PROJEKT RED" in page


async def test_deleted_character_returns_to_the_list(user: User, web_app):
    v = web_app.service.create("V")
    web_app.service.delete(v.id)
    with pytest.raises(CharacterNotFound):
        web_app.service.open(v.id)
    await user.open(f"/character/{v.id}")
    await user.should_see(ui.input)
