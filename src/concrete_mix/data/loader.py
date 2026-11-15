"""Carga las tablas JSON del paquete (con cache)."""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

_DIRECTORIO_DATOS = Path(__file__).resolve().parent


@lru_cache(maxsize=None)
def _cargar(nombre: str) -> dict[str, Any]:
    with (_DIRECTORIO_DATOS / nombre).open(encoding="utf-8") as archivo:
        return json.load(archivo)


def unidades() -> dict[str, float]:
    return _cargar("units.json")


def resistencias() -> dict[str, dict[str, float]]:
    return _cargar("strength.json")


def revenimientos() -> dict[str, Any]:
    return _cargar("slumps.json")


def agregados() -> dict[str, dict[str, float]]:
    return _cargar("aggregates.json")


def asentamientos() -> dict[str, dict[str, int]]:
    return _cargar("settlements.json")