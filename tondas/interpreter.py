"""Hlavní interpret jazyka Tondas."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .errors import NeznamyPrikazError, TondasError
from .handlers import vytvor_vychozi_registry
from .registry import CommandRegistry


@dataclass
class Kontext:
    """Stav běžícího programu."""

    promenne: dict[str, object] = field(default_factory=dict)
    registry: CommandRegistry = field(default_factory=vytvor_vychozi_registry)
    _spust_radek_fn: object = field(default=None, repr=False)

    def spust_radek(self, line: str, line_number: int | None = None) -> None:
        """Spustí jeden příkaz (volá se rekurzivně z podmínek a cyklů)."""
        if self._spust_radek_fn is not None:
            self._spust_radek_fn(line, line_number)  # type: ignore[misc]


class TondasInterpreter:
    """Interpret českého jazyka Tondas."""

    def __init__(self, registry: CommandRegistry | None = None) -> None:
        self.registry = registry or vytvor_vychozi_registry()
        self.promenne: dict[str, object] = {}

    def spust_radek(self, line: str, line_number: int | None = None) -> None:
        """Zpracuje a vykoná jeden řádek programu."""
        original = line
        line = line.strip()

        if not line or line.startswith("#"):
            return

        handler = self.registry.match(line)
        if handler is None:
            raise NeznamyPrikazError(
                line_number or 0,
                original,
            )

        kontext = Kontext(
            promenne=self.promenne,
            registry=self.registry,
        )
        kontext._spust_radek_fn = self.spust_radek
        handler.handler(original, kontext)

    def spust_kod(self, kod: str) -> None:
        """Spustí program zadaný jako text."""
        radky = kod.splitlines()
        for cislo, radek in enumerate(radky, start=1):
            try:
                self.spust_radek(radek, line_number=cislo)
            except TondasError:
                raise
            except Exception as exc:
                raise TondasError(
                    f"Neočekávaná chyba: {exc}",
                    line_number=cislo,
                    line=radek,
                ) from exc

    def spust_soubor(self, cesta: str | Path) -> None:
        """Načte a spustí soubor .mj."""
        path = Path(cesta)
        if not path.exists():
            raise FileNotFoundError(f'Soubor "{path}" neexistuje.')

        kod = path.read_text(encoding="utf-8")
        self.spust_kod(kod)


def run(source: str | Path) -> None:
    """
    Spustí program Tondas ze souboru nebo textu.
    Použitelné jako import: from tondas import run
    """
    interpreter = TondasInterpreter()

    if isinstance(source, Path):
        interpreter.spust_soubor(source)
        return

    if "\n" in source:
        interpreter.spust_kod(source)
        return

    path = Path(source)
    if path.is_file():
        interpreter.spust_soubor(path)
        return

    if path.suffix.lower() == ".mj":
        raise FileNotFoundError(f'Soubor "{path}" neexistuje.')

    interpreter.spust_kod(source)
