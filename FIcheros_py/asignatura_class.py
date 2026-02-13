# --- DEFINICIÓN DE CLASES ---
import csv
from datetime import datetime, date


class Asignatura:
    def __init__(self, nombre, creditos, curso, cuatrimestre):
        self.nombre = str(nombre)
        self.creditos = float(creditos)
        self.curso = int(curso)  # Entre 1 y 4
        self.cuatrimestre = int(cuatrimestre)  # 1 o 2

    def set_curso(self, nuevo_curso):
        if 1 <= nuevo_curso <= 4:
            self.curso = nuevo_curso
        else:print("Curso no válido. Debe estar entre 1 y 4.")  

    def set_cuatrimestre(self, nuevo_cuatri):
        if nuevo_cuatri in [1, 2]:
            self.cuatrimestre = nuevo_cuatri
        else:print("Cuatrimestre no válido. Debe ser 1 o 2.")
        

       