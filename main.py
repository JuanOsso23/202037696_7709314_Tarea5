"""Sistema integrado de supervision industrial."""

from control_presion import ejecutar_control_presion
from registros_modbus import consultar_registros_modbus
from filtrado_termico import evaluar_rendimiento

from tarea_2.control_temperatura import ejecutar_autoclave
from tarea_2.sistema_bombeo import ejecutar_modulo as ejecutar_bombeo

from tarea_3.mapa_registros import consultar_registros
from tarea_3.diccionario_phocos import menu as ejecutar_diccionario

from tarea_4.busqueda_corriente import main as ejecutar_busqueda_corriente
from tarea_4.escenario1_sobrecorriente import (
    ejecutar_modulo as ejecutar_sobrecorriente
)


def ejecutar_sistema():
    """Ejecuta el menu principal del sistema integrado."""

    while True:
        print("\n" + "=" * 55)
        print(" SISTEMA INTEGRADO DE SUPERVISION INDUSTRIAL")
        print(" UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA")
        print("=" * 55)

        print("\nMODULOS DISPONIBLES")
        print("1. Control de presion")
        print("2. Consulta de registros Modbus")
        print("3. Optimizacion termica")
        print("4. Control de temperatura del autoclave")
        print("5. Consulta de registros BME680")
        print("6. Busqueda de corriente critica")
        print("7. Sistema de bombeo hidroelectrico")
        print("8. Consulta de diccionario Phocos")
        print("9. Procesamiento de alertas por sobrecorriente")
        print("0. Salir")

        opcion = input("\nSeleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_control_presion()

        elif opcion == "2":
            consultar_registros_modbus()

        elif opcion == "3":
            evaluar_rendimiento()

        elif opcion == "4":
            ejecutar_autoclave()

        elif opcion == "5":
            consultar_registros()

        elif opcion == "6":
            ejecutar_busqueda_corriente()

        elif opcion == "7":
            ejecutar_bombeo()

        elif opcion == "8":
            ejecutar_diccionario()

        elif opcion == "9":
            ejecutar_sobrecorriente()

        elif opcion == "0":
            print("\nFinalizando sistema integrado.")
            break

        else:
            print("\nOpcion incorrecta. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_sistema()
