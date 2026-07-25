"""Vestavěné příkazy jazyka Tondas."""

from __future__ import annotations

import re

from .registry import CommandRegistry
from .utils import format_hodnota, over_typ, parse_hodnota, vyhodnot_podminku

# Parsování z originálního řádku – zachová diakritiku v textech.
RE_POKUD = re.compile(r"^pokud\s+(.+?)\s+tak\s+(.+)$", re.IGNORECASE)
RE_OPAKUJ = re.compile(r"^opakuj\s+(\d+)\s+krat:\s*(.+)$", re.IGNORECASE)
RE_ZEPTEJ = re.compile(r'^zeptej se\s+"([^"]*)"\s+a uloz do\s+(\w+)$', re.IGNORECASE)
RE_OVER = re.compile(r"^over\s+(cislo|text)\s+(\w+)\s*=\s*(.+)$", re.IGNORECASE)
RE_REKNI = re.compile(r"^rekni\s+(.+)$", re.IGNORECASE)


def _parse(original: str, pattern: re.Pattern[str]):
    match = pattern.match(original.strip())
    if not match:
        raise ValueError(f"Nepodařilo se znovu parsovat řádek: {original}")
    return match


def _rekni(original: str, kontext) -> None:
    match = _parse(original, RE_REKNI)
    hodnota = parse_hodnota(match.group(1).strip(), kontext.promenne)
    print(format_hodnota(hodnota))


def _over(original: str, kontext) -> None:
    match = _parse(original, RE_OVER)
    typ = match.group(1).strip().lower()
    jmeno = match.group(2).strip()
    hodnota = parse_hodnota(match.group(3).strip(), kontext.promenne)
    over_typ(hodnota, typ, jmeno)
    kontext.promenne[jmeno] = hodnota


def _pokud(original: str, kontext) -> None:
    match = _parse(original, RE_POKUD)
    podminka = match.group(1).strip()
    akce = match.group(2).strip()
    if vyhodnot_podminku(podminka, kontext.promenne):
        kontext.spust_radek(akce)


def _opakuj(original: str, kontext) -> None:
    match = _parse(original, RE_OPAKUJ)
    pocet = int(match.group(1))
    telo = match.group(2).strip()
    for _ in range(pocet):
        kontext.spust_radek(telo)


def _zeptej_se(original: str, kontext) -> None:
    match = _parse(original, RE_ZEPTEJ)
    otazka = match.group(1)
    jmeno = match.group(2).strip()
    odpoved = input(f"{otazka} ")
    kontext.promenne[jmeno] = odpoved


def vytvor_vychozi_registry() -> CommandRegistry:
    """Vytvoří registry se základní sadou českých příkazů."""
    registry = CommandRegistry()

    # Pořadí je důležité – specifičtější příkazy patří výš.
    # Pattern slouží jen k rozpoznání typu příkazu (normalizovaný řádek).
    registry.register(
        name="pokud",
        pattern=r"^pokud\s+(.+?)\s+tak\s+(.+)$",
        handler=_pokud,
        description="Podmíněné vykonání příkazu.",
        priklad='pokud x je vetsi nez 3 tak rekni "velké"',
    )
    registry.register(
        name="opakuj",
        pattern=r"^opakuj\s+(\d+)\s+krat:\s*(.+)$",
        handler=_opakuj,
        description="Opakuje příkaz zadaný počet krát.",
        priklad='opakuj 5 krat: rekni "ahoj"',
    )
    registry.register(
        name="zeptej_se",
        pattern=r'^zeptej se\s+"([^"]*)"\s+a uloz do\s+(\w+)$',
        handler=_zeptej_se,
        description="Zeptá se uživatele a uloží odpověď do proměnné.",
        priklad='zeptej se "Jak se jmenuješ?" a uloz do jmeno',
    )
    registry.register(
        name="over",
        pattern=r"^over\s+(cislo|text)\s+(\w+)\s*=\s*(.+)$",
        handler=_over,
        description="Deklarace proměnné s typem cislo nebo text.",
        priklad="over cislo x = 5",
    )
    registry.register(
        name="rekni",
        pattern=r"^rekni\s+(.+)$",
        handler=_rekni,
        description="Vypíše text nebo hodnotu proměnné na terminál.",
        priklad='rekni "Ahoj světe"',
    )

    return registry
