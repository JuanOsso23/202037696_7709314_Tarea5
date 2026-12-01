
import math
import statistics
import timeit


# ============================================================
# COMPONENTE PRACTICO: SENSOR RTD PT100
# OPTIMIZACION DEL FILTRADO TERMICO
# ============================================================

TEMPERATURAS_CALDERA = [
    110.5, 112.3, 115.8, 111.2, 118.4
] * 2000

TOTAL_LECTURAS = len(TEMPERATURAS_CALDERA)
REPETICIONES = 5


def filtrar_original(temperaturas):
    """Calcula promedios acumulados con ciclos anidados."""

    resultados = []

    for indice in range(len(temperaturas)):
        suma_temporal = 0.0

        for posicion in range(indice + 1):
            suma_temporal += temperaturas[posicion]

        promedio = suma_temporal / (indice + 1)
        resultados.append(promedio)

    return resultados


def filtrar_optimizado(temperaturas):
    """Calcula promedios utilizando una suma acumulada."""

    resultados = []
    suma_acumulada = 0.0

    for cantidad, temperatura in enumerate(
        temperaturas,
        start=1
    ):
        suma_acumulada += temperatura
        promedio = suma_acumulada / cantidad
        resultados.append(promedio)

    return resultados


def verificar_temperatura(
    temperatura,
    limite_minimo=100.0,
    limite_maximo=120.0
):
    """Verifica los limites de temperatura."""

    if temperatura < limite_minimo:
        return "ALERTA: temperatura inferior al limite."

    if temperatura > limite_maximo:
        return "ALERTA: temperatura superior al limite."

    return "Temperatura dentro del rango permitido."


def evaluar_rendimiento():
    """Compara el rendimiento de ambos algoritmos."""

    tiempos_originales = timeit.repeat(
        lambda: filtrar_original(TEMPERATURAS_CALDERA),
        repeat=REPETICIONES,
        number=1
    )

    tiempos_optimizados = timeit.repeat(
        lambda: filtrar_optimizado(TEMPERATURAS_CALDERA),
        repeat=REPETICIONES,
        number=1
    )

    tiempo_original = statistics.median(
        tiempos_originales
    )

    tiempo_optimizado = statistics.median(
        tiempos_optimizados
    )

    reduccion = (
        (tiempo_original - tiempo_optimizado)
        / tiempo_original
    ) * 100

    aceleracion = tiempo_original / tiempo_optimizado

    resultado_original = filtrar_original(
        TEMPERATURAS_CALDERA
    )

    resultado_optimizado = filtrar_optimizado(
        TEMPERATURAS_CALDERA
    )

    equivalentes = all(
        math.isclose(
            original,
            optimizado,
            rel_tol=1e-12,
            abs_tol=1e-12
        )
        for original, optimizado in zip(
            resultado_original,
            resultado_optimizado
        )
    )

    print("\nRESULTADOS DEL SENSOR RTD PT100")
    print("Lecturas procesadas:", TOTAL_LECTURAS)

    print(
        f"Tiempo original: {tiempo_original:.6f} segundos"
    )

    print(
        f"Tiempo optimizado: {tiempo_optimizado:.6f} segundos"
    )

    print(f"Reduccion temporal: {reduccion:.2f}%")
    print(f"Factor de aceleracion: {aceleracion:.2f} veces")

    print("Complejidad original: O(N²)")
    print("Complejidad optimizada: O(N)")
    print("Resultados equivalentes:", equivalentes)

    assert equivalentes

    return {
        "tiempo_original": tiempo_original,
        "tiempo_optimizado": tiempo_optimizado,
        "reduccion": reduccion,
        "aceleracion": aceleracion,
        "equivalentes": equivalentes
    }


if __name__ == "__main__":
    evaluar_rendimiento()
