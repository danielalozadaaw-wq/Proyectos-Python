# ==============================================================================
# Estudiante: Daniela Lozada Ortiz
# Curso: Fundamentos de Programación (213022) - Fase 5: Evaluación Final POA
# Problema 5: Control de horas trabajadas y clasificación de jornada laboral
# Programa: Ingeniería Electrónica
# Código Fuente: Autoría propia
# ==============================================================================

def calcular_horas_semanales(horas_dias):
    """
    Recibe una lista con las horas trabajadas de lunes a viernes

    y retorna la suma total de horas semanales.
    """
    total_horas = 0
    for horas in horas_dias:
        total_horas += horas
    return total_horas


def clasificar_jornada(total_horas):
    """
    Recibe el total de horas semanales y clasifica la jornada:
    - Mayor a 40 horas -> 'Sobretiempo'
    - 40 horas o menos -> 'Horario estándar'
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def generar_informe(matriz_equipo):
    """
    Recorre la matriz de recursos, procesa cada fila usando las funciones
    modulares y muestra el informe final por pantalla.
    """
    print("=" * 62)
    print("       INFORME SEMANAL DE HORAS Y JORNADA LABORAL")

    print("=" * 62)
    print(f"{'Recurso':<20} | {'Total Horas':<15} | {'Clasificación'}")
    print("-" * 62)

    for recurso in matriz_equipo:
        nombre = recurso[0]          # Primera columna: Nombre del recurso
        horas_dias = recurso[1:]     # Columnas restantes: Lunes a Viernes

        total = calcular_horas_semanales(horas_dias)
        clasificacion = clasificar_jornada(total)

        print(f"{nombre:<20} | {total:<15} | {clasificacion}")

    print("=" * 62)


def main():


    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    equipo = [
        ["Laura Gómez", 8, 8, 9, 8, 9],     # Suma: 42 -> Sobretiempo
        ["Carlos Ruiz", 8, 8, 8, 8, 8],     # Suma: 40 -> Horario estándar
        ["Ana Martínez", 7, 8, 7, 8, 6],    # Suma: 36 -> Horario estándar
        ["Diego Torres", 9, 9, 8, 9, 10]    # Suma: 45 -> Sobretiempo
    ]

    # Ejecución del informe
    generar_informe(equipo)


# Punto de entrada del programa
if __name__ == "__main__":
    main()

