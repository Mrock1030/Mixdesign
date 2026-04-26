from src.models.cement import Cemento
from src.models.aggregate import AgregadoGrueso, AgregadoFino
from src.services.unit_converter import unit_converter, menu_unidades
from src.models.cement import calcular_fc_diseno
from data.units import dict_unit, dict_unit_presion

# 1. Le preguntas al usuario
densidad = float(input("Ingrese la densidad del cemento: "))
densidad = unit_converter(densidad, dict_unit, menu_unidades())

fc = int(input("Ingrese la resistencia especificada: "))
fc = unit_converter(fc, dict_unit_presion, menu_unidades())

# 2. Llenas la ficha con los datos que escribió
mi_cemento = Cemento(
    densidad=densidad,
    fc_especificado=fc
)

# 3. Calculas lo que necesitas
fc_diseno = calcular_fc_diseno(mi_cemento.fc_especificado)
print(f"Resistencia de diseño: {fc_diseno} kg/cm²")