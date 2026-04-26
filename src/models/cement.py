from dataclasses import dataclass

@dataclass
class Cemento:
    densidad: float       # Densidad del cemento en kg/m³
    fc: float  # Resistencia pedida por el diseñador en kg/cm²


#funcion de resistencia a la compresion
def resitence_of_fc(fc):
    if fc < 210:
        fc += 70
    elif fc >=210 and fc <= 350:
        fc += 84
    elif fc > 350:
        fc = (1.1*fc)+50
    return fc