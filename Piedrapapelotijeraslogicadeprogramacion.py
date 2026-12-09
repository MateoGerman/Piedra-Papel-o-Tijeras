import random

#Convierte la opcion numerica en la opcion del juego 1=piedra, 2=papel y 3=tijera
def nombre_jugada(n):
    if n == 1:
        return "Piedra"
    elif n == 2:
        return "Papel"
    else:
        return "Tijera"

#Pide al usuario una opcion entre 1 y 3, revisa que la opcion ingresada este entre el grupo
def pedir_jugada():
    
    while True:
        print()
        print("1. Piedra")
        print("2. Papel")
        print("3. Tijera")
        entrada = input("ESCOJE TU OPCION (1-3): ")
        # Si la opcion no es un numero entero entre el 1 y el 3 se solicita ingresar la opcion nuevamente
        if entrada.isdigit() and 1 <= int(entrada) <= 3:
            return int(entrada)

        print("Opción no válida, intenta de nuevo")


def main():
    puntos_j = 0  # puntos del jugador
    puntos_c = 0  # puntos de la computadora

    print("PIEDRA, PAPEL O TIJERA")

    # Ciclo externo: se repite hasta que el usuario escriba 0
    while True:
        jugador = pedir_jugada()

        # Elige un número al azar entre 1 y 3 
        compu = random.randint(1, 3)

        print()
        print("Tú elegiste:", nombre_jugada(jugador))
        print("La computadora eligió:", nombre_jugada(compu))

        # Se decide al jugador dependiendo de los resultados y de la jerarquia Papel>piedra piedra>tijera tijera>papel
        

        if jugador == compu:
            # Si ambos eligen lo mismo es empate
            print("EMPATE")

        elif jugador == 1 and compu == 3:
            # Piedra gana a tijera
            print("GANASTE")
            puntos_j += 1

        elif jugador == 2 and compu == 1:
            # Papel gana a piedra
            print("GANASTE")
            puntos_j += 1

        elif jugador == 3 and compu == 2:
            # Tijera gana a papel
            print("GANASTE")
            puntos_j += 1

        else:
            # Cualquier otro caso significa que gana la computadora
            print("PERDISTE")
            puntos_c += 1

        print("Marcador -> Tú:", puntos_j, "| Computadora:", puntos_c)

        # Pregunta si quiere seguir jugando
        print()
        seguir = input("¿Otra ronda? (1 = Sí, 0 = No): ").strip()
        if seguir == "0":
            break

    # Resultado final comparando el marcador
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