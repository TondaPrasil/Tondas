"""Spouštěcí skript jazyka Tondas.

Použití:
    python tondas.py cesta/k/programu.mj
"""

from __future__ import annotations

import sys

from tondas import TondasError, run


def _zajisti_utf8() -> None:
    """Na Windows konzole často nepoužívá UTF-8, takže diakritika je jinak rozbitá."""
    for stream in (sys.stdout, sys.stderr, sys.stdin):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("Použití: python tondas.py cesta/k/programu.mj", file=sys.stderr)
        return 1

    try:
        run(argv[0])
    except TondasError as exc:
        print(f"Chyba: {exc}", file=sys.stderr)
        return 1
    except FileNotFoundError as exc:
        print(f"Chyba: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    _zajisti_utf8()
    raise SystemExit(main(sys.argv[1:]))
