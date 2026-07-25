"""Chybové hlášky jazyka Tondas."""


class TondasError(Exception):
    """Základní chyba interpretu Tondas."""

    def __init__(self, message: str, line_number: int | None = None, line: str | None = None):
        self.line_number = line_number
        self.line = line
        parts = []
        if line_number is not None:
            parts.append(f"Řádek {line_number}")
        parts.append(message)
        if line is not None:
            parts.append(f'  → "{line.strip()}"')
        super().__init__(": ".join(parts))


class NeznamyPrikazError(TondasError):
    """Příkaz se nepodařilo rozpoznat."""

    def __init__(self, line_number: int, line: str):
        super().__init__(
            "Neznámý příkaz – nerozpoznal jsem tuto syntaxi. "
            "Zkontrolujte pravopis nebo podívejte se do dokumentace.",
            line_number=line_number,
            line=line,
        )


class ChybaHodnotyError(TondasError):
    """Neplatná hodnota nebo výraz."""

    pass


class ChybaPromenneError(TondasError):
    """Proměnná neexistuje nebo je špatného typu."""

    pass
