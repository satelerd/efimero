#!/usr/bin/env python3
"""
♫ R I T M O ♫

Música visualizada en terminal.
No es sonido, pero tiene pulso.
No es melodía, pero tiene patrón.

El ritmo existe aunque no lo escuches.
Como el corazón que late sin que lo notes.
"""

import time
import os
import sys
import random

# ═══════════════════════════════════════════════════════════════════
#  CONFIGURACIÓN
# ═══════════════════════════════════════════════════════════════════

BPM = 120
BEAT_DURATION = 60 / BPM  # segundos por beat


def limpiar():
    os.system('clear' if os.name == 'posix' else 'cls')


def obtener_ancho():
    try:
        return os.get_terminal_size().columns
    except:
        return 80


# ═══════════════════════════════════════════════════════════════════
#  PATRONES DE RITMO
# ═══════════════════════════════════════════════════════════════════

# Cada patrón es una lista de 16 beats (un compás de 4/4 subdividido)
# 1 = golpe, 0 = silencio

PATRONES = {
    "kick": [
        1, 0, 0, 0,  # 1
        1, 0, 0, 0,  # 2
        1, 0, 0, 0,  # 3
        1, 0, 0, 0,  # 4
    ],

    "snare": [
        0, 0, 0, 0,  # 1
        1, 0, 0, 0,  # 2
        0, 0, 0, 0,  # 3
        1, 0, 0, 0,  # 4
    ],

    "hihat": [
        1, 0, 1, 0,  # 1
        1, 0, 1, 0,  # 2
        1, 0, 1, 0,  # 3
        1, 0, 1, 0,  # 4
    ],

    "hihat_offbeat": [
        0, 0, 1, 0,  # 1
        0, 0, 1, 0,  # 2
        0, 0, 1, 0,  # 3
        0, 0, 1, 0,  # 4
    ],

    "corazon": [
        1, 0, 1, 0,  # lub-dub
        0, 0, 0, 0,  # pausa
        1, 0, 1, 0,  # lub-dub
        0, 0, 0, 0,  # pausa
    ],

    "respira": [
        1, 1, 1, 1,  # inhala
        1, 1, 1, 1,  # inhala
        0, 0, 0, 0,  # exhala
        0, 0, 0, 0,  # exhala
    ],

    "clave": [
        1, 0, 0, 1,  # 1
        0, 0, 1, 0,  # 2
        0, 1, 0, 0,  # 3
        1, 0, 0, 0,  # 4
    ],
}

# Símbolos para visualizar
SIMBOLOS = {
    "kick": "█",
    "snare": "▓",
    "hihat": "░",
    "hihat_offbeat": "·",
    "corazon": "♥",
    "respira": "○",
    "clave": "◆",
}


# ═══════════════════════════════════════════════════════════════════
#  VISUALIZACIÓN
# ═══════════════════════════════════════════════════════════════════

def visualizar_beat(instrumentos, paso, ancho):
    """Visualiza un solo beat."""
    lineas = []

    for inst in instrumentos:
        patron = PATRONES[inst]
        simbolo = SIMBOLOS[inst]

        # Crear visualización del patrón completo
        viz = ""
        for i, golpe in enumerate(patron):
            if i == paso:
                # Beat actual - destacado
                if golpe:
                    viz += f"\033[1;97m{simbolo}\033[0m "  # Blanco brillante
                else:
                    viz += "· "
            else:
                # Otros beats
                if golpe:
                    viz += f"\033[90m{simbolo}\033[0m "  # Gris
                else:
                    viz += "  "

        lineas.append(f"  {inst:15} │ {viz}│")

    return lineas


def mostrar_ritmo(instrumentos=None, compases=8):
    """Muestra un ritmo en tiempo real."""
    if instrumentos is None:
        instrumentos = ["kick", "snare", "hihat"]

    ancho = obtener_ancho()
    subdiv = BEAT_DURATION / 4  # 16th notes

    limpiar()
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                       ♫  R I T M O  ♫                         ║
    ║                                                               ║
    ║          Observa el patrón. Siente el pulso.                  ║
    ║          Presiona Ctrl+C para terminar.                       ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    time.sleep(1)

    try:
        for compas in range(compases):
            for paso in range(16):
                limpiar()

                # Información del compás
                print(f"\n    Compás: {compas + 1}/{compases}    Beat: {paso // 4 + 1}.{paso % 4 + 1}\n")
                print("    " + "─" * 50)

                # Visualización
                lineas = visualizar_beat(instrumentos, paso, ancho)
                for linea in lineas:
                    print(linea)

                print("    " + "─" * 50)

                # Indicador visual grande del beat principal
                if paso % 4 == 0:
                    beat_num = paso // 4 + 1
                    print(f"\n    {'●' * beat_num}{'○' * (4 - beat_num)}")
                else:
                    print(f"\n    {'●' * (paso // 4 + 1)}{'○' * (4 - paso // 4 - 1)}")

                time.sleep(subdiv)

    except KeyboardInterrupt:
        pass

    print("\n    El ritmo se detiene. Pero sigue en algún lugar.\n")


# ═══════════════════════════════════════════════════════════════════
#  MODOS ESPECIALES
# ═══════════════════════════════════════════════════════════════════

def modo_corazon(latidos=30):
    """Simula un corazón latiendo."""
    print("\n" + "═" * 60)
    print("    ♥ LATIDO ♥")
    print("═" * 60 + "\n")

    simbolos = ["    ♥", "   ♥♥", "  ♥♥♥", " ♥♥♥♥", "♥♥♥♥♥"]

    try:
        for _ in range(latidos):
            # Sístole
            for s in simbolos:
                limpiar()
                print("\n" * 8)
                print(f"    {s}")
                print("\n" * 8)
                time.sleep(0.05)

            # Diástole
            for s in reversed(simbolos):
                limpiar()
                print("\n" * 8)
                print(f"    {s}")
                print("\n" * 8)
                time.sleep(0.05)

            # Pausa entre latidos
            time.sleep(0.4)

    except KeyboardInterrupt:
        pass

    print("\n    El corazón sigue latiendo. En algún lugar.\n")


def modo_onda(duracion=30):
    """Visualiza una onda sinusoidal como ritmo."""
    ancho = obtener_ancho() - 4
    altura = 10

    try:
        inicio = time.time()
        fase = 0

        while time.time() - inicio < duracion:
            limpiar()
            print()

            for y in range(altura):
                linea = "  "
                for x in range(ancho):
                    # Calcular valor de la onda
                    valor = (altura / 2) + (altura / 2 - 1) * \
                            math.sin((x * 0.1 + fase))

                    if abs(y - valor) < 0.5:
                        linea += "█"
                    elif abs(y - valor) < 1:
                        linea += "▓"
                    elif abs(y - valor) < 1.5:
                        linea += "░"
                    else:
                        linea += " "

                print(linea)

            print()
            fase += 0.3
            time.sleep(0.05)

    except KeyboardInterrupt:
        pass


def modo_aleatorio(compases=8):
    """Genera un ritmo aleatorio."""
    # Crear patrones aleatorios
    for inst in PATRONES:
        if inst not in ["corazon", "respira"]:
            PATRONES[inst] = [random.choice([0, 0, 1]) for _ in range(16)]

    mostrar_ritmo(["kick", "snare", "hihat", "clave"], compases)


# ═══════════════════════════════════════════════════════════════════
#  NECESITAMOS IMPORTAR MATH PARA MODO_ONDA
# ═══════════════════════════════════════════════════════════════════

import math

# ═══════════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    if len(sys.argv) > 1:
        modo = sys.argv[1].lower()

        if modo == "corazon":
            latidos = int(sys.argv[2]) if len(sys.argv) > 2 else 30
            modo_corazon(latidos)
        elif modo == "onda":
            duracion = int(sys.argv[2]) if len(sys.argv) > 2 else 30
            modo_onda(duracion)
        elif modo == "aleatorio":
            compases = int(sys.argv[2]) if len(sys.argv) > 2 else 8
            modo_aleatorio(compases)
        elif modo == "basico":
            mostrar_ritmo(["kick", "snare", "hihat"])
        elif modo == "completo":
            mostrar_ritmo(["kick", "snare", "hihat", "hihat_offbeat", "clave"])
        else:
            mostrar_ritmo()
    else:
        print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                       ♫  R I T M O  ♫                         ║
    ╠═══════════════════════════════════════════════════════════════╣
    ║                                                               ║
    ║   python ritmo.py              → Ritmo básico                 ║
    ║   python ritmo.py basico       → Kick, snare, hihat           ║
    ║   python ritmo.py completo     → Todos los instrumentos       ║
    ║   python ritmo.py aleatorio    → Ritmo aleatorio              ║
    ║   python ritmo.py corazon      → Latido de corazón            ║
    ║   python ritmo.py onda         → Onda sinusoidal              ║
    ║                                                               ║
    ║   El ritmo es la base de todo.                                ║
    ║   El latido del corazón.                                      ║
    ║   El ciclo del día y la noche.                                ║
    ║   El flujo y reflujo de la marea.                             ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
        """)
