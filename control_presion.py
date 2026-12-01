
def ejecutar_control_presion():
    """Simula el monitoreo de presion en una red de gas."""

    print("=" * 60)
    print("SISTEMA DE CONTROL DE PRESION - RED DE GAS NATURAL")
    print("Escenario 2 - Transductor XMLP010BC71F")
    print("=" * 60)

    while True:
        try:
            presion = float(
                input("Ingrese la presion inicial en Bar: ")
            )

            if presion < 0:
                print("Error: la presion no puede ser negativa.")
            else:
                break

        except ValueError:
            print("Error: ingrese un valor numerico valido.")

    for lectura in range(10):
        print(f"\nLectura {lectura + 1}: {presion:.1f} Bar")

        if presion >= 6.0:
            print("CRITICO: Abortar operacion.")
            break

        elif presion < 2.0:
            print("Accion: Inyectando presion a la red.")
            presion += 0.5

        elif 2.0 <= presion <= 4.5:
            print("Accion: Flujo nominal estabilizado.")
            presion += 0.1

        else:
            print("Accion: Simulando purga de emergencia.")
            presion -= 0.8

    else:
        print("Se completaron las 10 lecturas de monitoreo.")


if __name__ == "__main__":
    ejecutar_control_presion()
