from __future__ import annotations

from dataclasses import dataclass

from concrete_mix.models.aggregates import AgregadoFino, AgregadoGrueso


@dataclass(frozen=True, slots=True)
class EntradasMezcla:
    fc_kgcm2: float
    unidad_mostrar_fc: str
    tamanio_maximo_nominal_mm: float
    modulo_finura: float
    rango_revenimiento: str
    aire_incluido: bool
    exposicion: str
    grueso: AgregadoGrueso
    fino: AgregadoFino
    densidad_cemento: float


@dataclass(frozen=True, slots=True)
class DisenoMezcla:
    fcr: float              # kg/cm²
    a_c: float              # adimensional
    agua: float             # kg/m³
    aire: float             # fracción (0.02 = 2 %)
    cemento: float          # kg/m³
    agregado_grueso: float  # kg/m³
    agregado_fino: float    # kg/m³