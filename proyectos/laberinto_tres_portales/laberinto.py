
# El laberinto de los tres portales
# Alexa Michelle Rodriguez Lara  219428753
# Alicia Viridiana Ortiz Guzman 220743255
# Programacion 1 |  CUGDL |

import time #esto agrega pausas dramaticas al juego

def mostrar_inicio():
    """Muestra las instrucciones y pregunta si desea jugar."""
    # Aquí solo es el intro, puro print y dar instrucciones claras

    print("===================================")
    print(" EL LABERINTO DE LOS TRES PORTALES")
    print("===================================")

    print("Bienvenidx a nuestra aventura :)")
    print("Tendras que superar tres laberintos")
    print("Encuentra objetos y evita las trampas!")
    print("Consigue puntos para llegar al final, suerte.")

    print("\nCONTROLES:")

    #Esta lista guarda los controles 
    
    controles = [
        "W = Arriba",
        "S = Abajo",
        "A = Izquierda",
        "D = Derecha"
    ]

    for control in controles:
        print(control)

    #Esto explica los simbolos del mapa

    print("\nSIMBOLOS DEL LABERINTO (pa´que no te pierdas):")
    print("P = Tu personaje")
    print("# = Pared")
    print(". = Camino libre")
    print("E = Estrella (+20 pts)")
    print("M = Moneda (+10 pts)")
    print("D = Trampa (-15 pts y -1 vida)")
    print("S = Portal de salida")
    print("\n¿Estas listx para comenzar?")

    while True:   #Mientras pase esto
        #
        #
        respuesta = input("Escribe S para comenzar o N para salir: ")
        respuesta = respuesta.lower().strip()
                                            
                                    
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("Te dije s o n, no otras teclas -_-")

def mostrar_mapa(laberinto): # esta funcion muestra el laberinto
    """Recorre la matriz de nuestro laberinto"""

    for fila in laberinto: #este recorre las filas
        for casilla in fila: #este las casillas
            print(casilla, end=" ")  #espacio

        print()

def mover_jugador(fila, columna, movimiento):
    """Calcula y devuelve la nueva posicion del jugador."""

    if movimiento == "w":
        fila = fila - 1 #arriba

    elif movimiento == "s":
        fila = fila + 1 #abajo

    elif movimiento == "a":
        columna = columna - 1 #izq

    elif movimiento == "d":
        columna = columna + 1 #der

    return fila, columna

def validar_movimiento(movimiento):
    """Comprueba si el movimiento es valido."""
    # Aqui validamos las teclas

    if movimiento in ["w", "a", "s", "d"]:
        return True
    else:
        return False

def jugar_nivel(laberinto, puntos, vidas, puntos_minimos):
    """Controla los movimientos y las reglas de cada nivel."""

    # Aqui llamamos a las funciones pa todos los mundos

    fila_jugador = 1
    columna_jugador = 1

    # Aqui mostramos los requisitos del nivel
    print("\nNecesitas", puntos_minimos, "puntos para escapar!")
    print("Puntos actuales:", puntos)
    print("Vidas disponibles:", vidas)

    mostrar_mapa(laberinto)

    while True: # repetimos el movimiento varias veces

        movimiento = input("\n¿Para donde le damos?: ")
        movimiento = movimiento.lower().strip()

        if not validar_movimiento(movimiento):
            print("Usa las teclas correctas -_-")
            continue

        nueva_fila, nueva_columna = mover_jugador(
            fila_jugador, columna_jugador, movimiento
        )

        if laberinto[nueva_fila][nueva_columna] == "#":
            print("Ups, chocaste con la pared!")

        else:
            objeto = laberinto[nueva_fila][nueva_columna]

            if objeto == "E": # estrellita
                puntos = puntos + 20
                print("Estrellita! +20 pts")

            elif objeto == "M": # moneda
                puntos = puntos + 10
                print("Moneda! +10 pts")

            elif objeto == "D": # trampita
                puntos = puntos - 15
                vidas = vidas - 1
                print("Trampita jiji -15 pts y -1 vida :(")

                if vidas == 0:
                    print("\n¡GAME OVER!")
                    print("Te quedaste sin vidas :(")
                    return puntos, vidas, False

            elif objeto == "S": # portal de salida

                if puntos >= puntos_minimos and vidas > 0:
                    print("\n¡Esoooo, pasaste el nivel!")
                    print("Tus puntos:", puntos)
                    return puntos, vidas, True

                else:
                    print("Necesitas", puntos_minimos, "puntos para pasar")
                    continue

            # Quitamos la posicion anterior
            laberinto[fila_jugador][columna_jugador] = "."

            fila_jugador = nueva_fila
            columna_jugador = nueva_columna

            # Colocamos la nueva posicion
            laberinto[fila_jugador][columna_jugador] = "P"

        mostrar_mapa(laberinto)
        print("Puntos:", puntos)
        print("Vidas:", vidas)


def main():
    """Organiza los 3 niveles y el desarrollo del juego."""
    # Mich del futuro: aqui inicia el juego

    comenzar = mostrar_inicio()

    if comenzar == True:
        print("\n¡Vamos pues!")
        time.sleep(1) #agrega una pausa de 1 seg


        # Primer laberinto
        laberinto = [
            ["#", "#", "#", "#", "#", "#", "#"],
            ["#", "P", ".", "E", ".", "#", "#"],
            ["#", "#", "#", ".", "#", ".", "#"],
            ["#", "M", ".", ".", "#", ".", "#"],
            ["#", ".", "#", ".", ".", ".", "#"],
            ["#", ".", "D", ".", "#", "S", "#"],
            ["#", "#", "#", "#", "#", "#", "#"]
        ]

        puntos = 0
        vidas = 3

        print("\nNIVEL 1")

        puntos, vidas, ganado = jugar_nivel(
            laberinto, puntos, vidas, 15
        )

        # Si gana, pasa al segundo nivel
        if ganado == True:
            print("\nNIVEL 2")
            print("Bienvenidx a la cueva perdida!")

            laberinto2 = [
                ["#", "#", "#", "#", "#", "#", "#", "#", "#"],
                ["#", "P", ".", "M", "#", "E", ".", "D", "#"],
                ["#", "#", "#", ".", "#", ".", "#", ".", "#"],
                ["#", "E", ".", ".", ".", ".", "#", ".", "#"],
                ["#", ".", "#", "#", "D", "#", "#", ".", "#"],
                ["#", ".", "M", ".", ".", ".", ".", ".", "#"],
                ["#", "#", "#", ".", "#", "#", "#", ".", "#"],
                ["#", "D", ".", ".", "E", ".", ".", "S", "#"],
                ["#", "#", "#", "#", "#", "#", "#", "#", "#"]
            ]

            puntos, vidas, ganado = jugar_nivel(
                laberinto2, puntos, vidas, 35
            )

        # Si gana otra vez, pasa al tercer nivel
        if ganado == True:
            print("\nNIVEL 3")
            print("Bienvenidx al portal del caos!")
            print("Es tu ultima oportunidad para escapar!")

            laberinto3 = [
                ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
                ["#", "P", ".", "E", "#", "M", ".", "D", ".", "E", "#"],
                ["#", "#", "#", ".", "#", ".", "#", "#", "#", ".", "#"],
                ["#", "M", ".", ".", ".", ".", ".", ".", "#", ".", "#"],
                ["#", ".", "#", "#", "D", "#", "#", ".", "#", ".", "#"],
                ["#", ".", "E", "#", ".", "M", "#", ".", ".", ".", "#"],
                ["#", "#", ".", "#", ".", "#", "#", "D", "#", ".", "#"],
                ["#", "D", ".", ".", ".", ".", ".", ".", "#", ".", "#"],
                ["#", ".", "#", "#", "#", ".", "#", "#", "#", ".", "#"],
                ["#", "E", ".", "M", ".", ".", ".", "D", ".", "S", "#"],
                ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"]
            ]

            puntos, vidas, ganado = jugar_nivel(
                laberinto3, puntos, vidas, 60
            )

        # Si pasa los tres niveles, gana el juego
        if ganado == True:
            print("\n===================================")
            print("       ¡FELICIDADES, GANASTE!")
            print("===================================")
            print("Superaste los tres portales!")
            print("Puntos finales:", puntos)
            print("Vidas restantes:", vidas)
            print("Gracias por jugar, vuelva pronto :)")

    else:
        print("\nHasta pronto :) ")


# Esto sirve para volver a jugar

while True: #esto repiete el juego
    main()  #esto ejecuta todo, reinicia vidas y laberintos

    repetir = input("\n¿Quieres volver a jugar? S/N: ") #guarda la respuesta del jugador
    repetir = repetir.lower().strip()

    #Si la respuesta es S o N ok, sino, vuelve a preguntar
    while not (repetir == "s" or repetir == "n"):
        repetir = input("Te dije S o N -_-: ")
        repetir = repetir.lower().strip()

    if repetir == "n":
        print("Gracias por jugar, baiiii :)")
        break   #termina el ciclo y cierra el juego

