import csv
from datetime import datetime, date

class Persona:
    def __init__(self, apellidos, nombre, dni, fechaNac):
        self.apellidos = apellidos
        self.nombre = nombre
        self.dni = dni
        # Convertimos string a objeto date si es necesario
        if isinstance(fechaNac, str):
            self.fechaNac = datetime.strptime(fechaNac, '%Y-%m-%d').date()
        else:
            self.fechaNac = fechaNac

    def getEdad(self):
        hoy = date.today()
        return hoy.year - self.fechaNac.year - ((hoy.month, hoy.day) < (self.fechaNac.month, self.fechaNac.day))
