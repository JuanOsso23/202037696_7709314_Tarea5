class Monitoreo:
    """Controlador del nivel del tanque y del estado de la bomba."""

    # Datos de referencia del sensor
    VOLTAJE_MIN = 9.0
    VOLTAJE_MAX = 30.0

    DISTANCIA_MIN = 350      # mm
    DISTANCIA_MAX = 5000     # mm

    FRECUENCIA_ULTRASONICA = 120  # kHz
    FRECUENCIA_CONTROL = 4        # Hz
    TIEMPO_RESPUESTA = 0.172      # segundos

    def __init__(self, nivel: float = 50):
        self.nivel = nivel
        self.activo = True
        self.bomba_encendida = False

    # --------------------------------------------------------
    # VERIFICAR SENSOR
    # --------------------------------------------------------

    def verificar_sensor(self) -> bool:
        """Verifica si el nivel corresponde a una lectura válida."""

        if self.nivel == 0 or self.nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            self.activo = False
            self.bomba_encendida = False
            return False

        return True

    # --------------------------------------------------------
    # CONTROL DEL NIVEL
    # --------------------------------------------------------

    def controlar_nivel(self) -> None:
        """Aplica la acción de control según el nivel del tanque."""

        if self.nivel < 15:
            self.bomba_encendida = True
            print("Control: Bomba encendida - Nivel bajo")
            print("Estado: BOMBA_ON")

        elif self.nivel <= 85:
            self.bomba_encendida = False
            print("Control: Operación hidráulica normal")
            print("Estado: OPERACIÓN NORMAL")

        else:
            self.bomba_encendida = False
            print("Control: Bomba apagada - Tanque lleno")
            print("Estado: BOMBA_OFF")

    # --------------------------------------------------------
    # EJECUTAR MONITOREO
    # --------------------------------------------------------

    def ejecutar(self, niveles: list[float]) -> None:
        """
        Ejecuta un número limitado de ciclos.
        Cada elemento de la lista representa una medición.
        """

        max_ciclos = len(niveles)

        for ciclo, nivel_medido in enumerate(niveles, start=1):

            print("\n" + "=" * 55)
            print(f"CICLO DE MUESTREO {ciclo} DE {max_ciclos}")
            print("=" * 55)

            self.nivel = nivel_medido

            print(f"Nivel medido: {self.nivel:.1f} %")

            # Verificar sensor
            if not self.verificar_sensor():
                print("Monitoreo detenido por falla del sensor.")
                break

            # Controlar bomba
            self.controlar_nivel()

        print("\n" + "=" * 55)
        print("FIN DE LA SIMULACIÓN")
        print("=" * 55)


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================


def ejecutar_modulo():
    """Ejecuta la simulacion del sistema de bombeo."""

    print("=" * 55)
    print("SISTEMA DE BOMBEO HIDROELECTRICO")
    print("Sensor ultrasonico Microsonic")
    print("=" * 55)

    voltaje_sensor = 24.0

    print(f"\nVoltaje del sensor: {voltaje_sensor} V")

    if voltaje_sensor < Monitoreo.VOLTAJE_MIN:
        print("ERROR: Voltaje inferior al permitido.")
        return

    if voltaje_sensor > Monitoreo.VOLTAJE_MAX:
        print("ERROR: Voltaje superior al permitido.")
        return

    print("Alimentacion del sensor: CORRECTA")

    sistema = Monitoreo()

    niveles = [
        10, 12, 25, 50,
        70, 85, 90, 95
    ]

    sistema.ejecutar(niveles)


if __name__ == "__main__":
    ejecutar_modulo()
