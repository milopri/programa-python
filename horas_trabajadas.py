# ----------------------------------------------------------------------
# Nombre del estudiante: Gabriel Camilo Prieto Orozco
# Grupo: 213022_534
# Programa: Ingeniería de Sistemas
# Fase 5 - Evaluación Final POA - Problema 5
# Cálculo de horas semanales y clasificación de la jornada laboral
# ----------------------------------------------------------------------

# Límite de horas semanales: más de 40 horas es sobretiempo
LIMITE_HORAS = 40

# Matriz de horas trabajadas.
# Formato de cada fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo = [
    ["Ana Gómez",   8, 8, 8, 8, 8],
    ["Carlos Ruiz", 9, 10, 8, 9, 7],
    ["Laura Pérez", 6, 7, 8, 6, 5],
    ["Jorge Díaz",  10, 9, 10, 8, 9.5],
]


def calcular_total_horas(fila):
    """Suma las horas de lunes a viernes de un recurso.

    Recibe una fila de la matriz. La posición 0 es el nombre,
    por eso el ciclo recorre desde la posición 1 hasta la 5.
    """
    total = 0
    for dia in range(1, 6):
        total = total + fila[dia]
    return total


def clasificar_jornada(total_horas):
    """Retorna la clasificación según el total de horas semanales."""
    if total_horas > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def mostrar_informe(matriz):
    """Recorre la matriz y muestra nombre, total y clasificación."""
    print("=" * 58)
    print("      INFORME SEMANAL DE HORAS TRABAJADAS")
    print("=" * 58)
    print(f"{'Recurso':<15}{'Total horas':>12}   {'Clasificación':<20}")
    print("-" * 58)

    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<15}{total:>12}   {clasificacion:<20}")

    print("=" * 58)


# Programa principal
mostrar_informe(equipo)
