"""Orquesta el diseño de mezcla ACI 211. Puro: sin print ni input."""
from __future__ import annotations

from concrete_mix.core.interpolation import (
    interpolar_2d,
    interpolar_en_tabla,
)
from concrete_mix.core.strength import resistencia_objetivo
from concrete_mix.data import loader
from concrete_mix.models.mix import DisenoMezcla, EntradasMezcla

_DENSIDAD_AGUA_KG_M3 = 1000.0
_AIRE_POR_DEFECTO_SIN_INCLUIR = 0.02


def disenar_mezcla(entrada: EntradasMezcla) -> DisenoMezcla:
    """Aplica ACI 211. Densidades en kg/m³, f'c en kg/cm²."""
    # 1) f'cr
    fcr = resistencia_objetivo(fc_kgcm2)

    # 2) Relación a/c
    tabla_resistencia = {
        float(k): v for k, v in loader.resistencias().items()
    }
    clave = "con_aire" if aire_incluido else "sin_aire"
    a_c = interpolar_en_tabla(
        {k: v[clave] for k, v in tabla_resistencia.items()}, fcr
    )

    # 3) Contenido de agua
    revenimientos = loader.revenimientos()
    bloque = (
        revenimientos["con_aire"]
        if aire_incluido
        else revenimientos["sin_aire"]
    )
    tabla_agua = {
        float(k): float(v)
        for k, v in bloque[rango_revenimiento].items()
        if v is not None
    }
    agua = interpolar_en_tabla(tabla_agua, tamanio_maximo_nominal_mm)

    # 4) Contenido de aire
    if aire_incluido:
        tabla_aire = {
            float(k): float(v)
            for k, v in revenimientos["aire_por_exposicion"][
                exposicion
            ].items()
        }
        aire = interpolar_en_tabla(tabla_aire, tamanio_maximo_nominal_mm)
    else:
        aire = _AIRE_POR_DEFECTO_SIN_INCLUIR

    # 5) Cemento
    cemento = agua / a_c

    # 6) Agregado grueso (b/bo × MUC)
    tabla_agregados = {
        float(k): {float(m): v for m, v in fila.items()}
        for k, fila in loader.agregados().items()
    }
    b_bo = interpolar_2d(
        tabla_agregados,
        tamanio_maximo_nominal_mm,
        modulo_finura,
    )
    peso_agregado_grueso = b_bo * grueso.masa_unitaria_compactada

    # 7) Agregado fino por volúmenes absolutos
    v_agua = agua / _DENSIDAD_AGUA_KG_M3
    v_cemento = cemento / densidad_cemento
    v_aire = aire
    v_agregado_grueso = peso_agregado_grueso / grueso.densidad_aparente
    v_agregado_fino = 1.0 - v_agua - v_cemento - v_aire - v_agregado_grueso
    if v_agregado_fino <= 0:
        raise ValueError(
            "Volumen de agregado fino negativo: revisar densidades o datos de entrada"
        )
    peso_agregado_fino = v_agregado_fino * fino.densidad_aparente

    return DisenoMezcla(
        fcr=fcr,
        a_c=a_c,
        agua=agua,
        aire=aire,
        cemento=cemento,
        agregado_grueso=peso_agregado_grueso,
        agregado_fino=peso_agregado_fino,
    )