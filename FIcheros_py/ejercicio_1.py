import csv 
from datetime import datetime, date
from asignatura_class import Asignatura
from persona_class import Persona
from alumno_class import Alumno
from profesor_class import Profesor

# --- PROGRAMA PRINCIPAL ---

def cargar_datos():
    # 1. Cargar Asignaturas en un diccionario para búsqueda rápida
    dict_asignaturas = {}
    with open('asignaturas.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            asig = Asignatura(row['nombre'], row['creditos'], row['curso'], row['cuatrimestre'])
            dict_asignaturas[row['nombre']] = asig

    # 2. Cargar Alumnos
    dict_alumnos = {}
    with open('alumnos.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            alum = Alumno(row['apellidos'], row['nombre'], row['dni'], row['fechaNac'], row['grupo'])
            dict_alumnos[row['dni']] = alum

    # 3. Cargar Notas y asociarlas a los Alumnos
    with open('notas.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            dni = row['dni_alumno']
            nom_asig = row['nombre_asignatura']
            nota = float(row['nota'])
            
            if dni in dict_alumnos and nom_asig in dict_asignaturas:
                dict_alumnos[dni].asignaturas.append((dict_asignaturas[nom_asig], nota))

    return list(dict_alumnos.values())

if __name__ == "__main__":
    # Obtener lista de alumnos procesada
    lista_total_alumnos = cargar_datos()

    # Crear un Profesor de ejemplo (como pide el enunciado)
    # Le asignamos una asignatura y la lista completa de alumnos
    profe = Profesor("Molina", "José", "99999999Z", "1975-01-01", "Programación I")
    profe.alumnos = lista_total_alumnos

    # Mostrar resultados
    print(f"{'ALUMNO':<30} | {'NOTA MEDIA':<12} | {'CRÉDITOS APROBADOS':<18}")
    print("-" * 65)
    
    for alumno in profe.alumnos:
        nombre_completo = f"{alumno.apellidos}, {alumno.nombre}"
        media = alumno.getNotaMedia()
        creditos = alumno.getNúmeroCreditosSuperados()
        
        print(f"{nombre_completo:<30} | {media:<12.2f} | {creditos:<18.1f}")
        

# --- PRUEBAS DE LAS NUEVAS FUNCIONES ---
    print("\n" + "="*30)
    print("   NUEVAS FUNCIONALIDADES")
    print("="*30)

    # 1. Top 3 Alumnos
    print("\n--- TOP 3 ALUMNOS ---")
    top_alumnos = profe.obtener_top_n_alumnos(3)
    for i, alum in enumerate(top_alumnos, 1):
        print(f"{i}. {alum.nombre} {alum.apellidos} - Media: {alum.getNotaMedia():.2f}")

    # 2. Medias por Asignatura
    print("\n--- MEDIAS POR ASIGNATURA ---")
    diccionario_medias = profe.obtener_medias_por_asignatura()
    for asig, media in diccionario_medias.items():
        print(f"{asig:<25}: {media:.2f}")

    # 3. Edad media de 2º Curso (Grupos 200)
    print("\n--- EDAD MEDIA 2º CURSO ---")
    edad_media = profe.obtener_edad_media_curso(2)
    print(f"La edad media de los alumnos de 2º es: {edad_media:.1f} años")

    # 4. Subir notas (Bonus)
    print("\n--- APLICANDO SUBIDA DE NOTAS ---")
    # Vamos a buscar a un alumno y ver su nota antes
    alum_ejemplo = profe.alumnos[0] 
    print(f"Antes: {alum_ejemplo.nombre} tiene en {alum_ejemplo.asignaturas[0][0].nombre}: {alum_ejemplo.asignaturas[0][1]}")
    
    profe.subir_nota_aprobados()
    
    print(f"Después: {alum_ejemplo.nombre} tiene en {alum_ejemplo.asignaturas[0][0].nombre}: {alum_ejemplo.asignaturas[0][1]}")
        