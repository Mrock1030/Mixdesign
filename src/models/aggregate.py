from dataclasses import dataclass


@dataclass
class AgregadoGrueso:
    tmn: float         
    d_aparente: float   
    humedad: float      
    absorcion: float    
    muc: float          
    mus: float          

@dataclass
class AgregadoFino:
    modulo_finura: float  # Módulo de finura
    d_aparente: float
    humedad: float
    absorcion: float
    muc: float
    mus: float