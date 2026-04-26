def unidades():
    
    unidades = int(input("""
    [1] Mpa
    [2] Kpa 
    [3] Dpa
    [4] pa 
    [5] psi
    [6] kg/cm2
    """))
    while unidades <1 or unidades > 6:
        print("¡INGRESASTE UN DATO ERRONEO !")
        unidades = int(input(">>>"))  
        
    #hacemos un print para limpiar pantalla
    print("\n" *80)    
    
    if unidades == 1:
        return "Mpa"
    elif unidades == 2:
        return "Kpa"
    elif unidades == 3:
        return "Dpa"
    elif unidades == 4:
        return "pa"
    elif unidades == 5:
        return "psi"
    elif unidades == 6:
        return "kg/cm2"



#esta funcion revisa que unidad este dentro del dict
#y si esta toma la posicion de esas variables en el dict

def unit_converter(u_convertir,dict_unit,unidad):

    if unidad[0:1].upper() and unidad[1::]in dict_unit:
        unidad1= dict_unit[unidad[0:1]]
        unidad2 = dict_unit[unidad[1::]]
        
    elif unidad in dict_unit:
        unidad1 = 1
        unidad2 = dict_unit[unidad]    
    else:
        print("Revisar unidades ingresadas")
    unidad_convertidad = u_convertir*unidad1*unidad2
    return unidad_convertidad