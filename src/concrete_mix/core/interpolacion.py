
from __future__ import annotations
from typing import Mapping, Sequence

def linear_interpolate(x: float, xs: Sequence[float], ys: Sequence[float]) -> float:
    """Interpolación lineal entre puntos ordenados. Recorta en los extremos."""
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("Se requieren al menos 2 puntos con longitudes iguales")
    pairs = sorted(zip(xs, ys))
    xs_s = [p[0] for p in pairs]
    ys_s = [p[1] for p in pairs]
    if x <= xs_s[0]:
        return ys_s[0]
    if x >= xs_s[-1]:
        return ys_s[-1]
    for (x1, y1), (x2, y2) in zip(pairs, pairs[1:]):
        if x1 <= x <= x2:
            return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
    raise RuntimeError("ramo inalcanzable")

def interpolate_in_table(table: Mapping[float, float], x: float) -> float:
    """Interpola 1D sobre una tabla {x: y}."""
    keys = sorted(table)
    return linear_interpolate(x, keys, [table[k] for k in keys])

def interpolate_2d(
    table: Mapping[float, Mapping[float, float]], x: float, y: float
) -> float:
    """Interpola 2D: filas por `x`, columnas por `y`."""
    xs = sorted(table)
    row_values = [interpolate_in_table(table[xi], y) for xi in xs]
    return linear_interpolate(x, xs, row_values)