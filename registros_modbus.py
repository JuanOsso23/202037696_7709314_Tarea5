
# ============================================================
# ESCENARIO 3: CONSULTA DE REGISTROS MODBUS
# Caudalimetro TUF-2000M
# ============================================================

MODBUS_TUF = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

MAX_INTENTOS = 3


def consultar_registros_modbus():
    """Consulta los registros disponibles del caudalimetro."""

    intentos = 0

    print("=" * 45)
    print("CONSULTA DE REGISTROS MODBUS - TUF-2000M")
    print("=" * 45)

    while intentos < MAX_INTENTOS:
        direccion = input(
            "\nIngrese la direccion (0x01, 0x03 o 0x09): "
        ).strip().lower()

        registro = MODBUS_TUF.get(direccion)

        if registro is not None:
            print("\n--- REGISTRO ENCONTRADO ---")
            print("Direccion:", direccion)
            print("Unidad:", registro["unit"])
            print("Multiplicador:", registro["multiplier"])
            print("Tipo Modbus:", registro["modbus_type"])
            return

        intentos += 1

        print(
            f"Registro no encontrado. "
            f"Intento {intentos} de {MAX_INTENTOS}."
        )

    print("\nSe alcanzo el numero maximo de intentos.")
    print("El programa ha finalizado.")


if __name__ == "__main__":
    consultar_registros_modbus()
