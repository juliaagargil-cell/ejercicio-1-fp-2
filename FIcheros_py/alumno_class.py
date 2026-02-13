import csv
from datetime import datetime, date
from persona_class import Persona

class Alumno(Persona):
    def __init__(self, apellidos, nombre, dni, fechaNac, grupo):
        super().__init__(apellidos, nombre, dni, fechaNac)
        self.grupo = int(grupo)
        self.asignaturas = []  # Lista de tuplas (Asignatura, nota)

    def set_grupo(self, nuevo_grupo):
        self.grupo = nuevo_grupo

    def getNúmeroCreditosSuperados(self):
        return sum(asig.creditos for asig, nota in self.asignaturas if nota >= 5.0)

    def getNotaMedia(self):
        if not self.asignaturas:
            return 0.0
        total_notas = sum(nota for _, nota in self.asignaturas)
        return total_notas / len(self.asignaturas)
