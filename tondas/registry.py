"""Registr příkazů – snadné přidávání nových českých klíčových slov."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Callable

from .utils import normalize


@dataclass
class CommandHandler:
    """Jeden rozpoznatelný příkaz jazyka Tondas."""

    name: str
    pattern: re.Pattern[str]
    handler: Callable
    description: str = ""
    priklad: str = ""


class CommandRegistry:
    """Seznam handlerů – pořadí určuje prioritu rozpoznání."""

    def __init__(self) -> None:
        self._handlers: list[CommandHandler] = []

    def register(
        self,
        name: str,
        pattern: str,
        handler: Callable,
        description: str = "",
        priklad: str = "",
    ) -> None:
        """Zaregistruje nový příkaz. Pattern se automaticky normalizuje na malá písmena."""
        compiled = re.compile(pattern, re.IGNORECASE)
        self._handlers.append(
            CommandHandler(
                name=name,
                pattern=compiled,
                handler=handler,
                description=description,
                priklad=priklad,
            )
        )

    def match(self, line: str) -> CommandHandler | None:
        """Najde první handler, který odpovídá danému řádku."""
        normalized = normalize(line)
        for handler in self._handlers:
            if handler.pattern.match(normalized):
                return handler
        return None

    def seznam_prikazu(self) -> list[CommandHandler]:
        """Vrátí všechny registrované příkazy (pro nápovědu / ladění)."""
        return list(self._handlers)
