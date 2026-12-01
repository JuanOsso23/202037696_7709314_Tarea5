
def consultar_registros():
    """Permite consultar los registros del sensor BME680."""

    mapa_bme680 = {
        "0x60": {"status": True, "calib_val": 12, "limit": 100},
        "0x61": {"status": True, "calib_val": 55, "limit": 200},
        "0x62": {"status": False, "calib_val": 88, "limit": 90}
    }

    intentos = 0

    while intentos < 3:
        registro = input("Ingrese el registro: ")
        datos = mapa_bme680.get(registro)

        if datos:
            print("Registro encontrado")
            print(datos)
            break

        print("Registro no encontrado")
        intentos += 1

        if intentos == 3:
            print("Límite de intentos alcanzado")
