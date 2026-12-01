# El laberinto de los tres portales
# Alexa Michelle Rodriguez Lara 219428753
# Programacion 1 | CUGDL |

import pgzrun

# Esta es nuestra ventana

WIDTH = 800 #ancho
HEIGHT = 600 #largo

TITLE = "El laberinto de los tres portales"

TAMANO = 40


# Primer mundo

laberinto = [
    list("#######"),
    list("#P.E.##"),
    list("###.#.#"),
    list("#M..#.#"),
    list("#.#...#"),
    list("#.D.#S#"),
    list("#######")
]


# Segundo mundo: La cueva perdida

laberinto2 = [
    list("#########"),
    list("#P.M#E.D#"),
    list("###.#.#.#"),
    list("#E....#.#"),
    list("#.##D##.#"),
    list("#.M.....#"),
    list("###.###.#"),
    list("#D..E..S#"),
    list("#########")
]


# Tercer mundo: El portal del caos

laberinto3 = [
    list("###########"),
    list("#P.E#M.D.E#"),
    list("###.#.###.#"),
    list("#M......#.#"),
    list("#.##D##.#.#"),
    list("#.E#.M#...#"),
    list("##.#.##D#.#"),
    list("#D......#.#"),
    list("#.###.###.#"),
    list("#E.M...D.S#"),
    list("###########")
]


# Mich del futuro: aqui guardamos nuestros mundos

niveles = [laberinto, laberinto2, laberinto3]

puntos_minimos = [15, 35, 60]

nivel = 0
puntos = 0
vidas = 3

fila_jugador = 1
columna_jugador = 1

mapa = []

estado = "inicio"
mensaje = ""


# Aqui ponemos nuestros sonidos

def reproducir_sonido(nombre):
    try:
        getattr(sounds, nombre).play()
    except Exception:
        pass


def iniciar_musica():
    try:
        music.play("fondo")
        music.set_volume(0.3)
    except Exception:
        pass


def detener_musica():
    try:
        music.stop()
    except Exception:
        pass


# Aqui solo es el intro y las instrucciones claras

def mostrar_inicio():

    screen.fill((30, 15, 45))

    screen.draw.text(
        "EL LABERINTO DE LOS TRES PORTALES",
        center=(400, 40),
        fontsize=35,
        color="violet"
    )

    screen.draw.text(
        "Bienvenidx a nuestra aventura :)",
        center=(400, 90),
        fontsize=30
    )

    screen.draw.text(
        "Tendras que superar tres laberintos",
        center=(400, 125),
        fontsize=23
    )

    screen.draw.text(
        "Encuentra objetos y evita las trampas!",
        center=(400, 150),
        fontsize=23
    )

    screen.draw.text(
        "Consigue puntos para llegar al final, suerte.",
        center=(400, 175),
        fontsize=23
    )

    screen.draw.text(
        "CONTROLES:",
        (60, 220),
        fontsize=28,
        color="violet"
    )

    screen.draw.text("W = Arriba", (60, 260), fontsize=23)
    screen.draw.text("S = Abajo", (60, 290), fontsize=23)
    screen.draw.text("A = Izquierda", (60, 320), fontsize=23)
    screen.draw.text("D = Derecha", (60, 350), fontsize=23)

    # Esto explica los simbolos del mapa

    screen.draw.text(
        "SIMBOLOS DEL LABERINTO",
        (330, 220),
        fontsize=28,
        color="violet"
    )

    screen.draw.text(
        "(pa'que no te pierdas)",
        (330, 250),
        fontsize=20
    )

    screen.draw.text("P = Tu personaje", (330, 280), fontsize=23)
    screen.draw.text("# = Pared", (330, 305), fontsize=23)
    screen.draw.text(". = Camino libre", (330, 330), fontsize=23)

    screen.draw.text(
        "E = Estrella (+20 pts)",
        (330, 355),
        fontsize=23,
        color="yellow"
    )

    screen.draw.text(
        "M = Moneda (+10 pts)",
        (330, 380),
        fontsize=23,
        color="orange"
    )

    screen.draw.text(
        "D = Trampa (-15 pts y -1 vida)",
        (330, 405),
        fontsize=23,
        color="red"
    )

    screen.draw.text(
        "S = Portal de salida",
        (330, 430),
        fontsize=23,
        color="cyan"
    )

    screen.draw.text(
        "Estas listx para comenzar?",
        center=(400, 500),
        fontsize=30
    )

    screen.draw.text(
        "Presiona S para comenzar o N para salir",
        center=(400, 545),
        fontsize=25,
        color="violet"
    )


# Mich del futuro: aqui cargamos cada mundo

def cargar_nivel():

    global mapa, fila_jugador, columna_jugador

    mapa = [fila.copy() for fila in niveles[nivel]]

    fila_jugador = 1
    columna_jugador = 1

    mapa[1][1] = "."


# Esto reinicia las vidas, puntos y laberintos

def reiniciar():

    global nivel, puntos, vidas, estado, mensaje

    nivel = 0
    puntos = 0
    vidas = 3

    mensaje = "Vamos pues!"
    estado = "jugando"

    cargar_nivel()
    iniciar_musica()


# Aqui dibujamos las texturas del juego

def dibujar_casilla(imagen, x, y, color):

    try:
        screen.blit(imagen, (x, y))

    except Exception:

        screen.draw.filled_rect(
            Rect((x, y), (TAMANO - 2, TAMANO - 2)),
            color
        )


# Esta funcion muestra el laberinto

def mostrar_mapa():

    inicio_x = (WIDTH - len(mapa[0]) * TAMANO) // 2
    inicio_y = 115

    for fila in range(len(mapa)):

        for columna in range(len(mapa[fila])):

            x = inicio_x + columna * TAMANO
            y = inicio_y + fila * TAMANO

            casilla = mapa[fila][columna]

            dibujar_casilla(
                "suelo", x, y, (65, 45, 85)
            )

            if casilla == "#":

                dibujar_casilla(
                    "muro", x, y, "purple"
                )

            elif casilla == "E":

                dibujar_casilla(
                    "estrella", x, y, "yellow"
                )

            elif casilla == "M":

                dibujar_casilla(
                    "moneda", x, y, "orange"
                )

            elif casilla == "D":

                dibujar_casilla(
                    "trampa", x, y, "red"
                )

            elif casilla == "S":

                dibujar_casilla(
                    "portal", x, y, "cyan"
                )

    # Aqui colocamos a nuestro personaje

    x = inicio_x + columna_jugador * TAMANO
    y = inicio_y + fila_jugador * TAMANO

    dibujar_casilla("brujita", x, y, "pink")


# Mich del futuro: aqui dibujamos todo

def draw():

    screen.fill((30, 15, 45))

    if estado == "inicio":

        mostrar_inicio()

    elif estado == "jugando":

        screen.draw.text(
            "NIVEL " + str(nivel + 1),
            (20, 15),
            fontsize=30,
            color="violet"
        )

        if nivel == 0:

            screen.draw.text(
                "El primer portal",
                center=(400, 25),
                fontsize=28
            )

        elif nivel == 1:

            screen.draw.text(
                "Bienvenidx a la cueva perdida!",
                center=(400, 25),
                fontsize=28
            )

        elif nivel == 2:

            screen.draw.text(
                "Bienvenidx al portal del caos!",
                center=(400, 25),
                fontsize=28
            )

            screen.draw.text(
                "Es tu ultima oportunidad para escapar!",
                center=(400, 50),
                fontsize=20
            )

        # Aqui mostramos los requisitos del nivel

        screen.draw.text(
            "Puntos: " + str(puntos),
            (20, 80),
            fontsize=25
        )

        screen.draw.text(
            "Vidas: " + str(vidas),
            (650, 80),
            fontsize=25,
            color="red"
        )

        screen.draw.text(
            "Necesitas " + str(puntos_minimos[nivel]) + " pts",
            center=(400, 90),
            fontsize=25,
            color="yellow"
        )

        mostrar_mapa()

        screen.draw.text(
            mensaje,
            center=(400, 580),
            fontsize=23
        )

    # Si pasa los tres niveles, gana el juego

    elif estado == "victoria":

        screen.draw.text(
            "FELICIDADES, GANASTE!",
            center=(400, 100),
            fontsize=50,
            color="yellow"
        )

        screen.draw.text(
            "Superaste los tres portales!",
            center=(400, 180),
            fontsize=35
        )

        screen.draw.text(
            "Puntos finales: " + str(puntos),
            center=(400, 240),
            fontsize=30
        )

        screen.draw.text(
            "Vidas restantes: " + str(vidas),
            center=(400, 290),
            fontsize=30
        )

        screen.draw.text(
            "Gracias por jugar, vuelva pronto :)",
            center=(400, 350),
            fontsize=25
        )

        screen.draw.text(
            "Quieres volver a jugar?",
            center=(400, 450),
            fontsize=30
        )

        screen.draw.text(
            "S = Si     N = No",
            center=(400, 500),
            fontsize=30,
            color="violet"
        )

    # Si se queda sin vidas, pierde

    elif estado == "derrota":

        screen.draw.text(
            "GAME OVER!",
            center=(400, 150),
            fontsize=70,
            color="red"
        )

        screen.draw.text(
            "Te quedaste sin vidas :(",
            center=(400, 250),
            fontsize=35
        )

        screen.draw.text(
            "Quieres volver a jugar?",
            center=(400, 400),
            fontsize=30
        )

        screen.draw.text(
            "S = Si     N = No",
            center=(400, 450),
            fontsize=30,
            color="violet"
        )

    elif estado == "despedida":

        screen.draw.text(
            "Gracias por jugar, baiiii :)",
            center=(400, 280),
            fontsize=45,
            color="violet"
        )


# Solo para mover al jugador con las teclas WASD

def mover_jugador(fila, columna, movimiento):

    if movimiento == "w":
        fila = fila - 1

    elif movimiento == "s":
        fila = fila + 1

    elif movimiento == "a":
        columna = columna - 1

    elif movimiento == "d":
        columna = columna + 1

    return fila, columna


# Controla los movimientos y reglas de cada nivel

def jugar_nivel(movimiento):

    global fila_jugador, columna_jugador
    global puntos, vidas, nivel, estado, mensaje

    nueva_fila, nueva_columna = mover_jugador(
        fila_jugador, columna_jugador, movimiento
    )

    if mapa[nueva_fila][nueva_columna] == "#":

        mensaje = "Ups, chocaste con la pared!"
        return

    else:

        objeto = mapa[nueva_fila][nueva_columna]

        if objeto == "E":  # Estrellita

            puntos = puntos + 20

            reproducir_sonido("estrella")

            mensaje = "Estrellita! +20 pts"

        elif objeto == "M":  # Moneda

            puntos = puntos + 10

            reproducir_sonido("moneda")

            mensaje = "Moneda! +10 pts"

        elif objeto == "D":  # Trampita

            puntos = puntos - 15
            vidas = vidas - 1

            reproducir_sonido("trampa")

            mensaje = "Trampita jiji -15 pts y -1 vida :("

            if vidas == 0:

                estado = "derrota"

                detener_musica()
                reproducir_sonido("derrota")

                return

        elif objeto == "S":  # Portal de salida

            if puntos >= puntos_minimos[nivel]:

                reproducir_sonido("portal")

                nivel = nivel + 1

                if nivel == 3:

                    estado = "victoria"

                    detener_musica()
                    reproducir_sonido("victoria")

                else:

                    cargar_nivel()

                    mensaje = "Esoooo, pasaste el nivel!"

                return

            else:

                mensaje = (
                    "Necesitas "
                    + str(puntos_minimos[nivel])
                    + " puntos para pasar"
                )

                return

        # Quitamos la posicion anterior

        mapa[fila_jugador][columna_jugador] = "."

        fila_jugador = nueva_fila
        columna_jugador = nueva_columna

        # Quitamos los objetos que ya recogimos

        mapa[fila_jugador][columna_jugador] = "."


# Mich del futuro: aqui usamos nuestro teclado

def on_key_down(key):

    global estado, mensaje

    if estado == "inicio":

        if key == keys.S:

            reiniciar()

        elif key == keys.N:

            estado = "despedida"

    elif estado == "jugando":

        if key == keys.W:

            jugar_nivel("w")

        elif key == keys.S:

            jugar_nivel("s")

        elif key == keys.A:

            jugar_nivel("a")

        elif key == keys.D:

            jugar_nivel("d")

        else:

            mensaje = "Usa las teclas correctas -_-"

    # Esto sirve para volver a jugar

    elif estado == "victoria" or estado == "derrota":

        if key == keys.S:

            reiniciar()

        elif key == keys.N:

            estado = "despedida"


# Mich del futuro: esto ejecuta todo

pgzrun.go()
