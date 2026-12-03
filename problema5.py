# Fundamentos de Programación - Fase 5
# Problema 5: cálculo y clasificación de horas semanales.

UMBRAL_HORAS = 40


def calcular_jornada(horas_diarias):
    """Retorna el total semanal y la clasificación de la jornada."""
    total = 0
    for horas in horas_diarias:
        total += horas

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(recursos):
    """Recorre la matriz y presenta los resultados de cada recurso."""
    print("INFORME DE HORAS SEMANALES")
    print(f"{'Recurso':<15} {'Total (h)':>10}  Clasificación")
    print("-" * 55)
    for recurso in recursos:
        nombre = recurso[0]
        total, clasificacion = calcular_jornada(recurso[1:])
        print(f"{nombre:<15} {total:>10g}  {clasificacion}")

def main():
    recursos = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

    for i in range(4):
        print(f"\nTrabajador {i + 1}")
        nombre = input("Ingrese el nombre: ")
        horas = []

        for dia in dias:
            horas.append(float(input(f"Horas del {dia}: ")))

        recursos.append([nombre] + horas)

    mostrar_informe(recursos)


if __name__ == "__main__":
    main()