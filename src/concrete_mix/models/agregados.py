from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Agregado:
    masa_unitaria_compactada: float   # kg/m³ — MUC
    densidad_aparente: float          # kg/m³ — para volúmenes absolutos
    humedad: float                    # fracción (0.02 = 2 %)
    absorcion: float                  # fracción


@dataclass(frozen=True, slots=True)
class AgregadoFino(Agregado):
    modulo_finura: float


@dataclass(frozen=True, slots=True)
class AgregadoGrueso(Agregado):
    tamanio_maximo_nominal_mm: float