
from control_presion import ejecutar_control_presion
from registros_modbus import consultar_registros_modbus
from filtrado_termico import evaluar_rendimiento


def ejecutar_sistema():
    """Ejecuta el menu principal del sistema integrado."""

    while True:
        print("\n" + "=" * 55)
        print(" SISTEMA INTEGRADO DE SUPERVISION INDUSTRIAL")
        print(" UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA")
        print("=" * 55)

        print("1. Control de presion - Escenario 2")
        print("2. Consulta de registros Modbus - Escenario 3")
        print("3. Optimizacion termica - Sensor RTD PT100")
        print("4. Salir")

        opcion = input("\nSeleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_control_presion()

        elif opcion == "2":
            consultar_registros_modbus()

        elif opcion == "3":
            evaluar_rendimiento()

        elif opcion == "4":
            print("\nFinalizando sistema integrado.")
            break

        else:
            print("\nOpcion incorrecta. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_sistema()
