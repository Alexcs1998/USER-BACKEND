class EstacionModel:
    def __init__(self, id = None, clave_iata = None, clave_oaci = None, denominacion = None, zona_especifica = None, adcripcion_dos = None, adcripcion_uno = None, tipo = None):

        self.id = id
        self.clave_iata = clave_iata
        self.clave_oaci = clave_oaci
        self.denominacion = denominacion
        self.zona_especifica = zona_especifica
        self.adcripcion_dos = adcripcion_dos
        self.adcripcion_uno = adcripcion_uno
        self.tipo = tipo

    def __repr__(self) -> str:
        return f"[id:             { self.id }, \n" \
               f"clave_iata:      { self.clave_iata }, \n" \
               f"clave_oaci:      { self.clave_oaci }, \n" \
               f"denominacion:    { self.denominacion }, \n" \
               f"zona_especifica: { self.zona_especifica }, \n" \
               f"adcripcion_dos:  { self.adcripcion_dos }, \n" \
               f"adcripcion_uno:  { self.adcripcion_uno }. \n" \
               f"tipo:            { self.tipo }] \n \n"