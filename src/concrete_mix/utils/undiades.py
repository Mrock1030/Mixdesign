"""Conversión de unidades. Base interna fija: kg/cm²."""
from __future__ import annotations

from concrete_mix.data import loader

UNIDAD_BASE = "kg/cm2"


def a_kgcm2(valor: float, unidad: str) -> float:
    """Convierte `valor` desde `unidad` a kg/cm²."""
    factores = loader.unidades()
    if unidad not in factores:
        raise ValueError(
            f"Unidad no soportada: {unidad!r}. Válidas: {list(factores)}"
        )
    return valor * factores[unidad]


def desde_kgcm2(valor: float, unidad: str) -> float:
    """Inversa de a_kgcm2()."""
    factores = loader.unidades()
    if unidad not in factores:
        raise ValueError(
            f"Unidad no soportada: {unidad!r}. Válidas: {list(factores)}"
        )
    return valor / factores[unidad]