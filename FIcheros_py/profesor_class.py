from persona_class import Persona

class Profesor(Persona):
    def __init__(self, apellidos, nombre, dni, fechaNac, nombreAsignatura):
        super().__init__(apellidos, nombre, dni, fechaNac)
        self.nombreAsignatura = nombreAsignatura
        self.alumnos = []  # Lista de objetos Alumno

    def set_nota_alumno(self, dni, nueva_nota):
        for alumno in self.alumnos:
            if alumno.dni == dni:
                # Buscamos la asignatura que imparte este profesor en el expediente del alumno
                for i, (asig, nota) in enumerate(alumno.asignaturas):
                    if asig.nombre == self.nombreAsignatura:
                        alumno.asignaturas[i] = (asig, float(nueva_nota))
                        return True
        return False
    
    def obtener_top_n_alumnos(self, n):
        """
        Devuelve los n alumnos con mejor nota media.
        """
        # Ordenamos la lista de alumnos. 
        # key: indicamos qué valor usar para ordenar (la nota media).
        # reverse=True: para que sea de mayor a menor.
        alumnos_ordenados = sorted(
            self.alumnos, 
            key=lambda alumno: alumno.getNotaMedia(), 
            reverse=True
        )
        # Devolvemos los n primeros (slicing)
        return alumnos_ordenados[:n]

    def obtener_medias_por_asignatura(self):
        """
        Devuelve un diccionario {NombreAsignatura: NotaMediaGlobal}.
        """
        acumulador = {} # Estructura: {'Matemáticas': [8.5, 4.5, ...], ...}

        # 1. Recopilamos todas las notas agrupadas por asignatura
        for alumno in self.alumnos:
            for asig, nota in alumno.asignaturas:
                if asig.nombre not in acumulador:
                    acumulador[asig.nombre] = []
                acumulador[asig.nombre].append(nota)

        # 2. Calculamos la media de cada lista
        resultado = {}
        for nombre, notas in acumulador.items():
            if notas: # Evitar división por cero
                resultado[nombre] = sum(notas) / len(notas)
            else:
                resultado[nombre] = 0.0
        
        return resultado

    def obtener_edad_media_curso(self, curso_n):
        """
        Calcula la edad media de los alumnos cuyo grupo corresponde al curso n.
        Asumimos que la centena del grupo indica el curso (101 -> 1, 201 -> 2).
        """
        edades = []
        
        for alumno in self.alumnos:
            # Lógica para determinar el curso basado en el grupo (ej: 101 // 100 = 1)
            curso_alumno = alumno.grupo // 100 
            
            if curso_alumno == curso_n:
                edades.append(alumno.getEdad())

        if not edades:
            return 0.0 # O podrías lanzar una excepción si prefieres
            
        return sum(edades) / len(edades)

    def subir_nota_aprobados(self):
        """
        Suma 1 punto a las notas >= 5, sin pasar de 10.
        """
        for alumno in self.alumnos:
            # Necesitamos el índice (i) para modificar la lista, ya que las tuplas son inmutables
            for i, (asig, nota) in enumerate(alumno.asignaturas):
                if nota >= 5.0:
                    nueva_nota = nota + 1.0
                    # Controlamos que no supere el 10
                    if nueva_nota > 10.0:
                        nueva_nota = 10.0
                    
                    # Actualizamos la tupla en la lista del alumno
                    alumno.asignaturas[i] = (asig, nueva_nota)