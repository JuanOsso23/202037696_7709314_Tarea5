"""Sistema de alertas por sobrecorriente."""

UMBRAL_SOBRECORRIENTE = 25.0

historial_corriente = [
    1.5, 2.0, 12.8, 4.5, 30.2, 1.1
] * 5000

lecturas_corriente = frozenset(historial_corriente)


def verificar_sobrecorriente(valor):
    """Verifica si existe una lectura critica."""
    return (
        valor in lecturas_corriente
        and valor > UMBRAL_SOBRECORRIENTE
    )


def procesar_lectura(valor):
    """Procesa una lectura historica."""
    if verificar_sobrecorriente(valor):
        print(f"ALERTA: SOBRECORRIENTE DETECTADA: {valor} A")
        return True

    return False


def evaluar_lectura_nueva(valor):
    """Evalua una nueva medicion del sensor."""
    if valor > UMBRAL_SOBRECORRIENTE:
        print(f"ALERTA: SOBRECORRIENTE DETECTADA: {valor} A")
        return True

    print(f"Lectura normal: {valor} A")
    return False


def ejecutar_modulo():
    """Ejecuta las pruebas funcionales."""

    print("\n=== SISTEMA DE ALERTAS POR SOBRECORRIENTE ===")

    print("\nPRUEBA 1: Lectura normal existente")
    resultado_1 = procesar_lectura(12.8)
    print("Resultado:", resultado_1)

    print("\nPRUEBA 2: Lectura inexistente")
    resultado_2 = procesar_lectura(99.9)
    print("Resultado:", resultado_2)

    print("\nPRUEBA 3: Nueva lectura critica")
    resultado_3 = evaluar_lectura_nueva(28.5)
    print("Resultado:", resultado_3)


if __name__ == "__main__":
    ejecutar_modulo()
