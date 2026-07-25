"""
Tondas – jednoduchý český programovací jazyk.

Použití jako modul:
    from tondas import run, TondasInterpreter
    run("program.mj")
"""

from .errors import (
    ChybaHodnotyError,
    ChybaPromenneError,
    NeznamyPrikazError,
    TondasError,
)
from .handlers import vytvor_vychozi_registry
from .interpreter import TondasInterpreter, run
from .registry import CommandRegistry

__all__ = [
    "run",
    "TondasInterpreter",
    "CommandRegistry",
    "vytvor_vychozi_registry",
    "TondasError",
    "NeznamyPrikazError",
    "ChybaHodnotyError",
    "ChybaPromenneError",
]

__version__ = "0.1.0"
