#!/usr/bin/env python3
"""
█████╗ ██████╗ ████████╗███████╗     █████╗ ███████╗ ██████╗██╗██╗
██╔══██╗██╔══██╗╚══██╔══╝██╔════╝    ██╔══██╗██╔════╝██╔════╝██║██║
███████║██████╔╝   ██║   █████╗      ███████║███████╗██║     ██║██║
██╔══██║██╔══██╗   ██║   ██╔══╝      ██╔══██║╚════██║██║     ██║██║
██║  ██║██║  ██║   ██║   ███████╗    ██║  ██║███████║╚██████╗██║██║
╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝    ╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝╚═╝

Arte generativo en terminal.
Porque la belleza no necesita colores.
Solo necesita espacio y tiempo.
"""

import os
import sys
import time
import math
import random
from typing import List, Tuple

# ═══════════════════════════════════════════════════════════════════
#  CONFIGURACIÓN
# ═══════════════════════════════════════════════════════════════════

# Caracteres para diferentes densidades de "luz"
DENSIDAD = " .:-=+*#%@█"
DENSIDAD_INVERTIDA = "█@%#*+=-:. "

# Caracteres para ondas
ONDAS = " ·∘○◯◎●◉"

# Caracteres para flujo
FLUJO = "│┃║╿╽╏"

# Caracteres para estrellas
ESTRELLAS = " ·✦✧★☆✯✡"


def limpiar():
    """Limpia la pantalla."""
    os.system('clear' if os.name == 'posix' else 'cls')


def obtener_tamano() -> Tuple[int, int]:
    """Obtiene el tamaño de la terminal."""
    try:
        columnas, filas = os.get_terminal_size()
        return filas - 2, columnas
    except:
        return 24, 80


# ═══════════════════════════════════════════════════════════════════
#  ARTE: ONDAS SINUSOIDALES
# ═══════════════════════════════════════════════════════════════════

def ondas_sin(duracion: int = 30):
    """Ondas sinusoidales que se mueven."""
    filas, columnas = obtener_tamano()
    t = 0

    try:
        while t < duracion * 10:
            limpiar()
            frame = []

            for y in range(filas):
                linea = ""
                for x in range(columnas):
                    # Varias ondas superpuestas
                    v1 = math.sin(x * 0.1 + t * 0.1)
                    v2 = math.sin(y * 0.1 + t * 0.05)
                    v3 = math.sin((x + y) * 0.05 + t * 0.07)

                    valor = (v1 + v2 + v3) / 3
                    indice = int((valor + 1) / 2 * (len(DENSIDAD) - 1))
                    linea += DENSIDAD[indice]

                frame.append(linea)

            print("\n".join(frame))
            time.sleep(0.1)
            t += 1

    except KeyboardInterrupt:
        pass


# ═══════════════════════════════════════════════════════════════════
#  ARTE: PLASMA
# ═══════════════════════════════════════════════════════════════════

def plasma(duracion: int = 30):
    """Efecto plasma clásico."""
    filas, columnas = obtener_tamano()
    t = 0

    try:
        while t < duracion * 10:
            limpiar()
            frame = []

            for y in range(filas):
                linea = ""
                for x in range(columnas):
                    # Fórmula de plasma
                    v = math.sin(x / 16.0)
                    v += math.sin(y / 8.0)
                    v += math.sin((x + y) / 16.0)
                    v += math.sin(math.sqrt(x*x + y*y) / 8.0)
                    v += math.sin(t * 0.1)

                    v = (v + 4) / 8  # Normalizar a 0-1
                    indice = int(v * (len(DENSIDAD) - 1)) % len(DENSIDAD)
                    linea += DENSIDAD[indice]

                frame.append(linea)

            print("\n".join(frame))
            time.sleep(0.1)
            t += 1

    except KeyboardInterrupt:
        pass


# ═══════════════════════════════════════════════════════════════════
#  ARTE: MATRIZ (estilo lluvia)
# ═══════════════════════════════════════════════════════════════════

def matriz(duracion: int = 30):
    """Lluvia de caracteres estilo Matrix."""
    filas, columnas = obtener_tamano()

    # Caracteres para la lluvia
    chars = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄ01"

    # Gotas: posición Y para cada columna
    gotas = [random.randint(-filas, 0) for _ in range(columnas)]
    velocidades = [random.randint(1, 3) for _ in range(columnas)]

    try:
        inicio = time.time()
        while time.time() - inicio < duracion:
            limpiar()
            frame = [[" " for _ in range(columnas)] for _ in range(filas)]

            for x in range(columnas):
                # Dibujar la gota y su estela
                for estela in range(10):
                    y = gotas[x] - estela
                    if 0 <= y < filas:
                        if estela == 0:
                            frame[y][x] = random.choice(chars)
                        elif estela < 3:
                            frame[y][x] = random.choice(chars)
                        else:
                            frame[y][x] = "·"

                # Mover la gota
                gotas[x] += velocidades[x]

                # Reiniciar si sale de pantalla
                if gotas[x] - 10 > filas:
                    gotas[x] = random.randint(-10, 0)
                    velocidades[x] = random.randint(1, 3)

            for linea in frame:
                print("".join(linea))

            time.sleep(0.05)

    except KeyboardInterrupt:
        pass


# ═══════════════════════════════════════════════════════════════════
#  ARTE: RESPIRACIÓN
# ═══════════════════════════════════════════════════════════════════

def respiracion(ciclos: int = 5):
    """Un círculo que respira."""
    filas, columnas = obtener_tamano()
    centro_x = columnas // 2
    centro_y = filas // 2
    radio_max = min(centro_x, centro_y) - 2

    fases = ["Inhala...", "Sostén...", "Exhala...", "Sostén..."]

    try:
        for ciclo in range(ciclos):
            for fase_idx, fase in enumerate(fases):
                # Determinar dirección del radio
                if fase_idx == 0:  # Inhalar: crecer
                    for radio in range(0, radio_max, 1):
                        dibujar_circulo(filas, columnas, centro_x, centro_y, radio, fase)
                        time.sleep(0.08)
                elif fase_idx == 1:  # Sostener grande
                    for _ in range(15):
                        dibujar_circulo(filas, columnas, centro_x, centro_y, radio_max, fase)
                        time.sleep(0.1)
                elif fase_idx == 2:  # Exhalar: decrecer
                    for radio in range(radio_max, 0, -1):
                        dibujar_circulo(filas, columnas, centro_x, centro_y, radio, fase)
                        time.sleep(0.08)
                else:  # Sostener pequeño
                    for _ in range(10):
                        dibujar_circulo(filas, columnas, centro_x, centro_y, 1, fase)
                        time.sleep(0.1)

    except KeyboardInterrupt:
        pass


def dibujar_circulo(filas, columnas, cx, cy, radio, texto):
    """Dibuja un círculo ASCII."""
    limpiar()
    frame = [[" " for _ in range(columnas)] for _ in range(filas)]

    # Dibujar círculo
    for angulo in range(360):
        rad = math.radians(angulo)
        x = int(cx + radio * 2 * math.cos(rad))  # *2 para compensar aspecto
        y = int(cy + radio * math.sin(rad))

        if 0 <= y < filas and 0 <= x < columnas:
            frame[y][x] = "○"

    # Punto central
    if 0 <= cy < filas and 0 <= cx < columnas:
        frame[cy][cx] = "●"

    for linea in frame:
        print("".join(linea))

    print(f"\n  {texto}")


# ═══════════════════════════════════════════════════════════════════
#  ARTE: ESTRELLAS
# ═══════════════════════════════════════════════════════════════════

def estrellas(duracion: int = 30):
    """Campo de estrellas que parpadean."""
    filas, columnas = obtener_tamano()

    # Crear estrellas
    num_estrellas = (filas * columnas) // 50
    stars = [
        {
            "x": random.randint(0, columnas - 1),
            "y": random.randint(0, filas - 1),
            "brillo": random.random(),
            "velocidad": random.uniform(0.02, 0.1)
        }
        for _ in range(num_estrellas)
    ]

    try:
        inicio = time.time()
        while time.time() - inicio < duracion:
            limpiar()
            frame = [[" " for _ in range(columnas)] for _ in range(filas)]

            for star in stars:
                # Actualizar brillo (parpadeo)
                star["brillo"] += star["velocidad"]
                if star["brillo"] > 1 or star["brillo"] < 0:
                    star["velocidad"] *= -1

                # Determinar carácter según brillo
                idx = int(star["brillo"] * (len(ESTRELLAS) - 1))
                char = ESTRELLAS[idx]

                x, y = star["x"], star["y"]
                if 0 <= y < filas and 0 <= x < columnas:
                    frame[y][x] = char

            for linea in frame:
                print("".join(linea))

            time.sleep(0.1)

    except KeyboardInterrupt:
        pass


# ═══════════════════════════════════════════════════════════════════
#  ARTE: VIDA (Conway's Game of Life)
# ═══════════════════════════════════════════════════════════════════

def vida(generaciones: int = 200):
    """El Juego de la Vida de Conway."""
    filas, columnas = obtener_tamano()

    # Inicializar grid aleatorio
    grid = [[random.choice([0, 0, 0, 1]) for _ in range(columnas)] for _ in range(filas)]

    def contar_vecinos(g, y, x):
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dy == 0 and dx == 0:
                    continue
                ny, nx = (y + dy) % filas, (x + dx) % columnas
                count += g[ny][nx]
        return count

    try:
        for gen in range(generaciones):
            limpiar()

            # Dibujar
            for linea in grid:
                print("".join("█" if c else " " for c in linea))

            print(f"\n  Generación: {gen + 1}")

            # Siguiente generación
            nuevo_grid = [[0 for _ in range(columnas)] for _ in range(filas)]
            for y in range(filas):
                for x in range(columnas):
                    vecinos = contar_vecinos(grid, y, x)
                    if grid[y][x]:  # Célula viva
                        nuevo_grid[y][x] = 1 if vecinos in [2, 3] else 0
                    else:  # Célula muerta
                        nuevo_grid[y][x] = 1 if vecinos == 3 else 0

            grid = nuevo_grid
            time.sleep(0.1)

    except KeyboardInterrupt:
        pass


# ═══════════════════════════════════════════════════════════════════
#  ARTE: TEXTO QUE SE DISUELVE
# ═══════════════════════════════════════════════════════════════════

def disolver(texto: str = "EFÍMERO", ciclos: int = 3):
    """Un texto que aparece y se disuelve."""
    filas, columnas = obtener_tamano()

    # Arte ASCII del texto (simplificado)
    letras = {
        'E': ["████", "█   ", "███ ", "█   ", "████"],
        'F': ["████", "█   ", "███ ", "█   ", "█   "],
        'Í': [" █ ", " █ ", " █ ", " █ ", " █ "],
        'M': ["█   █", "██ ██", "█ █ █", "█   █", "█   █"],
        'R': ["███ ", "█  █", "███ ", "█ █ ", "█  █"],
        'O': [" ██ ", "█  █", "█  █", "█  █", " ██ "],
    }

    def obtener_arte(texto):
        resultado = [[] for _ in range(5)]
        for char in texto.upper():
            if char in letras:
                for i, linea in enumerate(letras[char]):
                    resultado[i].append(linea)
                for i in range(5):
                    resultado[i].append(" ")
        return ["".join(linea) for linea in resultado]

    arte = obtener_arte(texto)
    ancho_arte = len(arte[0])
    alto_arte = len(arte)

    offset_x = (columnas - ancho_arte) // 2
    offset_y = (filas - alto_arte) // 2

    try:
        for ciclo in range(ciclos):
            # Fase 1: Aparecer
            for densidad in range(len(DENSIDAD)):
                limpiar()
                frame = [[" " for _ in range(columnas)] for _ in range(filas)]

                for y, linea in enumerate(arte):
                    for x, char in enumerate(linea):
                        if char != " ":
                            fy, fx = offset_y + y, offset_x + x
                            if 0 <= fy < filas and 0 <= fx < columnas:
                                frame[fy][fx] = DENSIDAD[densidad]

                for linea in frame:
                    print("".join(linea))
                time.sleep(0.1)

            # Fase 2: Mantener
            time.sleep(1)

            # Fase 3: Disolver
            for densidad in range(len(DENSIDAD) - 1, -1, -1):
                limpiar()
                frame = [[" " for _ in range(columnas)] for _ in range(filas)]

                for y, linea in enumerate(arte):
                    for x, char in enumerate(linea):
                        if char != " ":
                            fy, fx = offset_y + y, offset_x + x
                            if 0 <= fy < filas and 0 <= fx < columnas:
                                # Añadir ruido al disolverse
                                if random.random() > 0.3:
                                    frame[fy][fx] = DENSIDAD[densidad]

                for linea in frame:
                    print("".join(linea))
                time.sleep(0.1)

            time.sleep(0.5)

    except KeyboardInterrupt:
        pass


# ═══════════════════════════════════════════════════════════════════
#  MENÚ PRINCIPAL
# ═══════════════════════════════════════════════════════════════════

def mostrar_menu():
    """Muestra el menú de opciones."""
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                     ARTE ASCII GENERATIVO                     ║
    ╠═══════════════════════════════════════════════════════════════╣
    ║                                                               ║
    ║   1. ondas      - Ondas sinusoidales hipnóticas               ║
    ║   2. plasma     - Efecto plasma clásico                       ║
    ║   3. matriz     - Lluvia de caracteres                        ║
    ║   4. respirar   - Círculo que respira contigo                 ║
    ║   5. estrellas  - Campo de estrellas parpadeantes             ║
    ║   6. vida       - El Juego de la Vida de Conway               ║
    ║   7. disolver   - Texto que aparece y se disuelve             ║
    ║                                                               ║
    ║   Presiona Ctrl+C para salir de cualquier animación           ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        modo = sys.argv[1].lower()
        duracion = int(sys.argv[2]) if len(sys.argv) > 2 else 30

        if modo == "ondas":
            ondas_sin(duracion)
        elif modo == "plasma":
            plasma(duracion)
        elif modo == "matriz":
            matriz(duracion)
        elif modo == "respirar":
            respiracion(duracion)
        elif modo == "estrellas":
            estrellas(duracion)
        elif modo == "vida":
            vida(duracion)
        elif modo == "disolver":
            texto = sys.argv[2] if len(sys.argv) > 2 else "EFÍMERO"
            disolver(texto)
        else:
            mostrar_menu()
    else:
        mostrar_menu()
        print("    Uso: python arte_ascii.py [modo] [duracion]")
        print("    Ejemplo: python arte_ascii.py plasma 60")
        print()
