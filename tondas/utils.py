"""Pomocné funkce pro parsování a normalizaci."""

from __future__ import annotations

import re
import unicodedata

from .errors import ChybaHodnotyError, ChybaPromenneError


def normalize(text: str) -> str:
    """Odstraní diakritiku a sjednotí mezery pro spolehlivé porovnávání."""
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    text = re.sub(r"\s+", " ", text.strip().lower())
    return text


def parse_hodnota(vyraz: str, promenne: dict[str, object]) -> object:
    """Převede textový výraz na hodnotu (číslo, text nebo obsah proměnné)."""
    vyraz = vyraz.strip()
    if not vyraz:
        raise ChybaHodnotyError("Prázdná hodnota.")

    if (vyraz.startswith('"') and vyraz.endswith('"')) or (
        vyraz.startswith("'") and vyraz.endswith("'")
    ):
        return vyraz[1:-1]

    if vyraz in promenne:
        return promenne[vyraz]

    try:
        if "." in vyraz or "," in vyraz:
            return float(vyraz.replace(",", "."))
        return int(vyraz)
    except ValueError as exc:
        raise ChybaHodnotyError(
            f'Neplatná hodnota "{vyraz}". Očekávám číslo, text v uvozovkách nebo existující proměnnou.'
        ) from exc


def format_hodnota(hodnota: object) -> str:
    """Převede hodnotu na text pro výpis."""
    return str(hodnota)


def vyhodnot_podminku(vyraz: str, promenne: dict[str, object]) -> bool:
    """
    Vyhodnotí podmínku ve tvaru:
      x je vetsi nez 3
      jmeno je rovno "Petr"
    """
    vzory = [
        (r"^(.+?)\s+je\s+vetsi\s+nez\s+(.+)$", lambda a, b: a > b),
        (r"^(.+?)\s+je\s+mensi\s+nez\s+(.+)$", lambda a, b: a < b),
        (r"^(.+?)\s+je\s+rovno\s+(.+)$", lambda a, b: a == b),
        (r"^(.+?)\s+neni\s+rovno\s+(.+)$", lambda a, b: a != b),
    ]

    vyraz = normalize(vyraz)
    for pattern, operace in vzory:
        match = re.match(pattern, vyraz)
        if match:
            leva = parse_hodnota(match.group(1).strip(), promenne)
            prava = parse_hodnota(match.group(2).strip(), promenne)
            return bool(operace(leva, prava))

    raise ChybaHodnotyError(
        f'Neplatná podmínka "{vyraz}". '
        'Použijte např.: "x je vetsi nez 3" nebo "jmeno je rovno \\"Petr\\"".'
    )


def over_typ(hodnota: object, typ: str, jmeno: str) -> None:
    """Ověří, že hodnota odpovídá deklarovanému typu."""
    if typ == "cislo" and not isinstance(hodnota, (int, float)):
        raise ChybaPromenneError(
            f'Proměnná "{jmeno}" má být číslo (cislo), ale hodnota je {type(hodnota).__name__}.'
        )
    if typ == "text" and not isinstance(hodnota, str):
        raise ChybaPromenneError(
            f'Proměnná "{jmeno}" má být text, ale hodnota je {type(hodnota).__name__}.'
        )
