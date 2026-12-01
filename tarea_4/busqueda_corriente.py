
# Historial de mediciones de corriente
historial_corriente = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000


# Función encargada únicamente de buscar
def buscar_valor_critico(valor):
    existe = valor in historial_corriente
    return existe


# Función encargada de mostrar los resultados
def mostrar_resultado(valor):
    existe = buscar_valor_critico(valor)

    if existe:
        print("Valor encontrado.")

        if valor > 25.0:
            print("Alerta de sobrecorriente detectada.")
    else:
        print("Valor no encontrado.")


# Programa principal
def main():
    valor = 30.2
    mostrar_resultado(valor)


main()
