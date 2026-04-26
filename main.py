import sys
from dataclasses import asdict, field
from src.models.aggregate import AgregadoGrueso, AgregadoFino
from src.models.cement import Cemento,resitence_of_fc
from src.models.services.unit_converter import unidades, unit_converter
from data.units import dict_unit
from src.models.helper import helper

def get_user_input():
    # Solicitar datos al usuario
    tmn_mm = float(input("Ingrese TMN en pulgadas: "))
    d_aparente_ag = float(input("Ingrese Densidad aparente de agregado grueso: "))
    humedad_ag = float(input("% de humedad de agregado grueso: "))
    abosorcion_ag = float(input("% de absorción de agregado grueso: "))
    muc_ag= unit_converter(float(input("Ingrese MUC de agregado grueso: ")),dict_unit,unidades())
    helper.clean_screan()
    helper.sleep()

    mf = float(input("Ingrese Modulo de finura de agregado fino: "))
    d_aprent_ar_af = float(input("Ingrese Densidad aparente de agregado fino: "))
    humedad_af = float(input("% de humedad de agregado fino: "))
    abosorcion_af = float(input("% de absorción de agregado fino: "))
    muc_af= unit_converter(float(input("Ingrese MUC de agregado fino: ")),dict_unit,unidades())
    helper.sleep()
    
    cemento_kg_cm3 = float(input("Ingrese la densidad del cemento en kg/cm³: "))
    cemento_kg_cm3 = unit_converter(cemento_kg_cm3,dict_unit,unidades())
    fc= unit_converter(int(input("Ingrese la resistencia especificada : ")),dict_unit,unidades())

    # Calcular resistencia final de compresión
    fc_final = resitence_of_fc(fc)
    
    inputs = DesignMixtureInputs(
        tmn_mm=tmn_mm,
        d_aprent_ar_ag=d_aprent_ar_ag,
        humedad_ag=humedad_ag,
        abosorcion_ag=abosorcion_ag,
        muc_ag=muc_ag,
        mf=mf,
        d_aprent_ar_af=d_aprent_ar_af,
        humedad_af=humedad_af,
        abosorcion_af=abosorcion_af,
        muc_af=muc_af,
        cemento_kg_cm3=cemento_kg_cm3,
        fc_kg_cm2=fc_final
    )

    return inputs

def main():
    try:
        helper.welcome()
        # Obtener datos del usuario y calcular la resistencia final de compresión
        user_inputs = get_user_input()
        
        # Calcular el diseño de mezcla
        #results = design_concrete_mixture(user_inputs)
        
        # Imprimir los resultados
        print("\nResultados del diseño de mezcla:")
        for key, value in asdict(user_inputs).items():
            print(f"{key}: {value}")
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()

