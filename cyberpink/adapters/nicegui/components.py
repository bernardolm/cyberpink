"""Interactive pieces of the design system."""
from __future__ import annotations

from collections.abc import Callable

from nicegui import ui

EMIT_CHECKED = "(e) => emit(e.target.checked)"


def html(content: str, classes: str = "loose") -> ui.html:
    """Own markup, already escaped. The default class creates no box in the layout."""
    return ui.html(content, sanitize=False).classes(classes)


def block(classes: str = "", mark: str = "div", style: str = "") -> ui.element:
    return ui.element(mark).classes(classes).style(style)


def button(text: str, on_click: Callable[[], object], classes: str = "button") -> ui.element:
    with ui.element("button").classes(classes).props("type=button").on("click", on_click) as element:
        html(text)
    return element


def checkbox(checked: bool, on_toggle: Callable[[bool], object], ident: str, label: str = "") -> ui.element:
    element = ui.element("input").props("type=checkbox").on("change", lambda e: on_toggle(e.args), js_handler=EMIT_CHECKED)
    element.props["checked"] = checked
    element.props["data-id"] = ident
    if label:
        element.props["aria-label"] = element.props["title"] = label
    return element


def checkbox_with_text(text: str, checked: bool, on_toggle: Callable[[bool], object], ident: str, classes: str = "check note") -> None:
    with block(classes, "label"):
        checkbox(checked, on_toggle, ident)
        html(text)


class NumberField:
    """Only sends the value on blur or Enter, so a half-typed number is not judged."""

    def __init__(self, value: int | None, maximum: int, on_confirm: Callable[[int | None], object], label: str, hint: str = "") -> None:
        self._confirmed = value
        self._on_confirm = on_confirm
        self._field = ui.number(value=value, max=maximum, precision=0, placeholder=hint or None).props("filled dense hide-bottom-space")
        self._field.props["aria-label"] = label
        self._field.on("blur", self._confirm).on("keydown.enter", self._confirm)

    def show(self, value: int | None) -> None:
        self._confirmed = value
        self._field.value = value

    def _confirm(self) -> None:
        value = None if self._field.value is None else int(self._field.value)
        if value != self._confirmed:
            self._on_confirm(value)
