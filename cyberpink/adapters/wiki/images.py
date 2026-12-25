"""Game images hosted on the Cyberpunk Wiki, stored on disk on first use."""
from __future__ import annotations

import hashlib
import os
import tempfile
from collections.abc import Collection
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

from ...application.ports import ImageStore

BASE = "https://static.wikia.nocookie.net/cyberpunk/images"
WIDTH = 720


class WikiImages(ImageStore):
    def __init__(self, folder: Path, allowed: Collection[str]) -> None:
        self._folder = folder
        self._allowed = frozenset(allowed)
        folder.mkdir(parents=True, exist_ok=True)

    def origin(self, file: str) -> str:
        h = hashlib.md5(file.encode()).hexdigest()
        return f"{BASE}/{h[0]}/{h[:2]}/{quote(file)}/revision/latest/scale-to-width-down/{WIDTH}"

    def get(self, file: str) -> Path | None:
        if file not in self._allowed:
            raise KeyError(file)
        local = self._folder / file
        if not local.exists():
            try:
                self._download(file, local)
            except OSError:
                return None
        return local

    def _download(self, file: str, local: Path) -> None:
        request = Request(self.origin(file), headers={"User-Agent": "Cyberpink/1.0 (local use)"})
        with urlopen(request, timeout=15) as response:
            if response.headers.get_content_maintype() != "image":
                raise OSError("the response is not an image")
            content = response.read()
        descriptor, temp = tempfile.mkstemp(dir=self._folder, suffix=".tmp")
        with os.fdopen(descriptor, "wb") as output:
            output.write(content)
        os.replace(temp, local)
