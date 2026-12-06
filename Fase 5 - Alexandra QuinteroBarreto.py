# Fase 5 - Evaluacion Final POA
# Curso: Fundamentos de Programacion - Codigo: 213022
# Estudiante: Alexandra Quintero Barreto
# Grupo: 213022_807
# Problema 5: Horas trabajadas por equipo durante la semana

# Matriz: [Nombre del recurso, Lunes, Martes, Miercoles, Jueves, Viernes]
matriz_horas = [
    ["Ana Garcia", 8, 8, 8, 8, 8],
    ["Carlos Perez", 9, 9, 8, 9, 8],
    ["Laura Torres", 7, 8, 7, 8, 7],
    ["Diego Ramirez", 8, 9, 9, 8, 9],
]

def calcular_total_horas(fila):
    """Suma las horas de Lunes a Viernes."""
    total = 0
    for i in range(1, 6):
        total += fila[i]
    return total

def clasificar_jornada(total_horas):
    """Clasifica segun la logica de negocio."""
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"

def mostrar_informe(matriz):
    print("=" * 55)
    print("INFORME SEMANAL DE HORAS TRABAJADAS")
    print("=" * 55)
    print(f"{'Recurso':<16} {'Total horas':<13} {'Clasificacion'}")
    print("-" * 55)
    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<16} {total:<13} {clasificacion}")
    print("=" * 55)

# Programa principal
if __name__ == "__main__":
    mostrar_informe(matriz_horas)