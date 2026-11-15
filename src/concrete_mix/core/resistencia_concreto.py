"""Resistencia media requerida f'cr (ACI 211). fc en kg/cm²."""
from __future__ import annotations


def resistencia_objetivo(fc_kgcm2: float) -> float:
    """f'cr a partir de f'c (ambas en kg/cm²)."""
    if fc_kgcm2 < 210:
        return fc_kgcm2 + 70
    if fc_kgcm2 <= 350:
        return fc_kgcm2 + 84
    return 1.1 * fc_kgcm2 + 50