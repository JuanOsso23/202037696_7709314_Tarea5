mppt_phocos = {
    "0x10": {
        "nombre_registro": "Voltaje del Arreglo FV",
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "nombre_registro": "Corriente de Carga de BaterÃ­a",
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "nombre_registro": "Estado del Relevador de Salida",
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}


def mostrar_registro(direccion, datos):
    """Imprime las especificaciones de un registro."""
    print(f"\nRegistro encontrado: {direccion}")
    for clave, valor in datos.items():
        print(f"  {clave}: {valor}")


def consultar_registro(consulta):
    """Busca por direcciÃ³n hexadecimal, nombre de registro u origen."""
    consulta = consulta.strip().lower()

    # Acceso seguro mediante get(); no se crea ni modifica una clave
    # inexistente.
    if consulta in {k.lower() for k in mppt_phocos.keys()}:
        clave = next(k for k in mppt_phocos if k.lower() == consulta)
        mostrar_registro(clave, mppt_phocos.get(clave, {}))
        return True

    # BÃºsqueda controlada dentro de los subdiccionarios.
    for direccion, datos in mppt_phocos.items():
        nombre = str(datos.get("nombre_registro", "")).lower()
        origen = str(datos.get("hardware_source", "")).lower()
        if consulta == nombre or consulta == origen:
            mostrar_registro(direccion, datos)
            return True

    print("\nConsulta no encontrada. Use 0x10, 0x11, 0x15,")
    print(
        "El nombre del registro o el origen "
        "(PV_ARRAY, BATTERY, LOAD_RELAY)."
    )
    return False


def menu():
    """Limita el nÃºmero de consultas para evitar ciclos indefinidos."""
    max_consultas = 5
    contador = 0
    print("=== CONSULTA DE REGISTROS: PHOCOS MPPT ===")
    print("Registros disponibles: 0x10, 0x11 y 0x15")

    while contador < max_consultas:
        consulta = input("\nIngrese direcciÃ³n o nombre (o 'salir'): ").strip()
        if consulta.lower() == "salir":
            break
        if not consulta:
            print("Entrada vacÃ­a: escriba una direcciÃ³n o nombre.")
            continue

        consultar_registro(consulta)
        contador += 1
        print(f"Consultas realizadas: {contador}/{max_consultas}")

    print("\nPrograma finalizado.")


if __name__ == "__main__":
    menu()
