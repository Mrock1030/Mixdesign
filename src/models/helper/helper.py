import time

def welcome():
    print("\t\t Bienvenido al Diseñador de Mezcla de Hormigon \t\t")
    print("\n" *2)

def clean_screan():
    print("\n" *80)
    
def sleep():
    clean_screan()
    print("Cargando datos..")
    print("Espere...")
    time.sleep(2)
    clean_screan()