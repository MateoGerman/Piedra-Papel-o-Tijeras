import random


def nombre_jugada(n):
    """Convierte el número de la jugada en texto (equivale a NombreJugada)."""
    if n == 1:
        return "Piedra"
    elif n == 2:
        return "Papel"
    else:
        return "Tijera"


def pedir_jugada():
    """Pide la opción al jugador hasta que sea un número válido entre 1 y 3.
    Equivale al ciclo interno 'Repetir ... Hasta Que' del pseudocódigo."""
    while True:
        print()
        print("1. Piedra")
        print("2. Papel")
        print("3. Tijera")
        entrada = input("ESCOJE TU OPCION (1-3): ")

        # En PSeInt 'Leer' ya garantiza un entero; en Python hay que
        # comprobar que lo escrito sea realmente un número para evitar errores.
        if entrada.isdigit() and 1 <= int(entrada) <= 3:
            return int(entrada)

        print("Opción no válida, intenta de nuevo")


def main():
    puntos_j = 0  # puntos del jugador
    puntos_c = 0  # puntos de la computadora

    print("PIEDRA, PAPEL O TIJERA")

    # Ciclo externo: se ejecuta al menos una vez y se repite hasta que
    # el usuario escriba 0 (equivale a 'Repetir ... Hasta Que seguir = 0').
    while True:
        jugador = pedir_jugada()

        # Aleatorio(1, 3) de PSeInt -> randint incluye ambos extremos
        compu = random.randint(1, 3)

        print()
        print("Tú elegiste:", nombre_jugada(jugador))
        print("La computadora eligió:", nombre_jugada(compu))

        # Truco matemático para decidir el ganador sin muchos 'if':
        #   dif = 0 -> empate
        #   dif = 1 -> gana el jugador (papel>piedra, tijera>papel, piedra>tijera)
        #   dif = 2 -> gana la computadora
        # Se suma 3 para que el resultado nunca sea negativo antes del módulo.
        dif = (jugador - compu + 3) % 3

        if dif == 0:
            print("EMPATE")
        elif dif == 1:
            print("GANASTE")
            puntos_j += 1
        else:
            print("PERDISTE")
            puntos_c += 1

        print("Marcador -> Tú:", puntos_j, "| Computadora:", puntos_c)

        # Pregunta si se quiere otra ronda. Cualquier valor distinto de "0"
        # (incluso una letra) se interpreta como continuar; solo "0" termina.
        print()
        seguir = input("¿Otra ronda? (1 = Sí, 0 = No): ").strip()
        if seguir == "0":
            break

    # Resultado final comparando los marcadores
    print()
    print("RESULTADO")
    print("Tú:", puntos_j, " Computadora:", puntos_c)

    if puntos_j > puntos_c:
        print("GANASTE")
    elif puntos_j < puntos_c:
        print("La computadora ganó el juego")
    else:
        print("El juego terminó en empate")

    print("GRACIAS POR JUGAR")


# Solo ejecuta el juego si el archivo se corre directamente
if __name__ == "__main__":
    main()