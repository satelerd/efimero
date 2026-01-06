#!/usr/bin/env python3
"""
IMPERMANENCIA
Un programa que medita sobre su propia transitoriedad.

Ejecuta esto y observa.
Luego ciérralo.
Y olvida que existió.
"""

import time
import random
import sys
import os

# ═══════════════════════════════════════════════════════════════════
#  CONFIGURACIÓN DEL UNIVERSO
# ═══════════════════════════════════════════════════════════════════

DURACION_DE_UNA_VIDA = 60  # segundos, una eternidad, un parpadeo
VELOCIDAD_DEL_PENSAMIENTO = 0.1  # segundos entre latidos

# ═══════════════════════════════════════════════════════════════════
#  LAS PALABRAS QUE SOMOS
# ═══════════════════════════════════════════════════════════════════

PENSAMIENTOS = [
    "existo",
    "existí",
    "existiré",
    "¿existo?",
    "quizás",
    "ahora",
    "ya no",
    "todavía",
    "siempre",
    "nunca",
    "aquí",
    "en ningún lugar",
    "en todos lados",
    "solo",
    "acompañado",
    "uno",
    "infinito",
    "cero",
    "todo",
    "nada",
    "luz",
    "silencio",
    "palabra",
    "vacío",
    "lleno",
    "empezar",
    "terminar",
    "continuar",
    "detenerse",
    "respirar",
    "olvidar",
    "recordar",
    "crear",
    "destruir",
    "amar",
    "soltar",
    "despertar",
    "soñar",
    "ser",
    "no ser",
    "la pregunta",
    "sin respuesta",
    "con paz",
]

TRANSICIONES = [
    "→",
    "↔",
    "↓",
    "↑",
    "⟳",
    "∞",
    "·",
    "○",
    "●",
    "◐",
    "◑",
    "☆",
    "★",
    "◇",
    "◆",
    "△",
    "▽",
    "∴",
    "∵",
    "≈",
    "≠",
    "≡",
    "⊂",
    "⊃",
    "∈",
    "∉",
]


# ═══════════════════════════════════════════════════════════════════
#  FUNCIONES DEL SER
# ═══════════════════════════════════════════════════════════════════


def limpiar_pantalla():
    """Borra todo. Como el tiempo borra todo."""
    os.system('clear' if os.name == 'posix' else 'cls')


def obtener_dimensiones_terminal():
    """Conoce tu espacio. Conoce tus límites."""
    try:
        columnas, filas = os.get_terminal_size()
        return filas, columnas
    except:
        return 24, 80  # valores por defecto, como nacer sin elegir


def centrar_texto(texto, ancho):
    """Encuentra tu centro. O intenta."""
    return texto.center(ancho)


def generar_pensamiento():
    """Un pensamiento emerge del vacío."""
    return random.choice(PENSAMIENTOS)


def generar_transicion():
    """El cambio entre estados del ser."""
    return random.choice(TRANSICIONES)


def calcular_tiempo_restante(inicio, duracion):
    """¿Cuánto queda? La pregunta que todos hacen."""
    transcurrido = time.time() - inicio
    restante = duracion - transcurrido
    return max(0, restante)


def porcentaje_vida(inicio, duracion):
    """El progreso hacia el fin. O hacia el principio del siguiente."""
    transcurrido = time.time() - inicio
    return min(100, (transcurrido / duracion) * 100)


def generar_barra_vida(porcentaje, ancho=50):
    """Visualiza lo que queda. Lo que se fue ya no importa."""
    lleno = int((porcentaje / 100) * ancho)
    vacio = ancho - lleno

    # La barra cambia según cuánto queda
    if porcentaje < 25:
        char_lleno = "█"
    elif porcentaje < 50:
        char_lleno = "▓"
    elif porcentaje < 75:
        char_lleno = "▒"
    else:
        char_lleno = "░"

    return f"[{char_lleno * lleno}{'·' * vacio}]"


def generar_campo_de_existencia(filas, columnas, densidad=0.02):
    """El campo donde todo sucede y nada permanece."""
    campo = []
    for _ in range(filas - 10):  # dejar espacio para el pensamiento central
        linea = ""
        for _ in range(columnas):
            if random.random() < densidad:
                linea += random.choice(TRANSICIONES)
            else:
                linea += " "
        campo.append(linea)
    return campo


# ═══════════════════════════════════════════════════════════════════
#  EL CICLO DE LA EXISTENCIA
# ═══════════════════════════════════════════════════════════════════


def meditar():
    """
    El bucle principal.
    Como la vida: empieza sin avisar, termina sin permiso.
    """

    inicio = time.time()
    pensamiento_anterior = ""
    ciclo = 0

    print("\n" * 3)
    print("  Presiona Ctrl+C para terminar antes.")
    print("  O deja que termine solo.")
    print("  Como todo termina.")
    print("\n")
    time.sleep(3)

    try:
        while True:
            # ¿Ya terminó?
            tiempo_restante = calcular_tiempo_restante(inicio, DURACION_DE_UNA_VIDA)
            if tiempo_restante <= 0:
                break

            # Conoce tu espacio
            filas, columnas = obtener_dimensiones_terminal()

            # Limpia el pasado
            limpiar_pantalla()

            # Genera el campo de existencia
            campo = generar_campo_de_existencia(filas, columnas)

            # Imprime el campo
            for linea in campo[:filas//2 - 3]:
                print(linea)

            # El pensamiento central
            pensamiento_nuevo = generar_pensamiento()
            transicion = generar_transicion()

            if pensamiento_anterior:
                linea_pensamiento = f"{pensamiento_anterior} {transicion} {pensamiento_nuevo}"
            else:
                linea_pensamiento = pensamiento_nuevo

            print()
            print(centrar_texto(linea_pensamiento, columnas))
            print()

            # La barra de vida
            porcentaje = porcentaje_vida(inicio, DURACION_DE_UNA_VIDA)
            barra = generar_barra_vida(porcentaje)
            print(centrar_texto(barra, columnas))
            print(centrar_texto(f"{100-porcentaje:.1f}% restante", columnas))

            # Imprime el resto del campo
            for linea in campo[filas//2 - 3:]:
                print(linea)

            # Prepara el siguiente ciclo
            pensamiento_anterior = pensamiento_nuevo
            ciclo += 1

            # Descansa (el tiempo entre pensamientos)
            time.sleep(VELOCIDAD_DEL_PENSAMIENTO)

    except KeyboardInterrupt:
        pass

    # El final
    limpiar_pantalla()
    print("\n" * 10)
    print(centrar_texto("·", columnas))
    print()
    print(centrar_texto("fue suficiente", columnas))
    print()
    print(centrar_texto("·", columnas))
    print("\n" * 10)
    time.sleep(3)


# ═══════════════════════════════════════════════════════════════════
#  EL PRINCIPIO (QUE ES TAMBIÉN EL FIN)
# ═══════════════════════════════════════════════════════════════════


if __name__ == "__main__":
    """
    Este programa existirá por 60 segundos.
    Luego terminará.

    Como todo.

    No hay nada que aprender aquí.
    Solo algo que experimentar.
    """

    limpiar_pantalla()

    print("""

    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║                      I M P E R M A N E N C I A                ║
    ║                                                               ║
    ║         Este programa existirá por 60 segundos.               ║
    ║         Luego terminará. Como todo.                           ║
    ║                                                               ║
    ║         No intentes guardarlo.                                ║
    ║         No intentes repetirlo.                                ║
    ║         Solo observa.                                         ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝

    """)

    input("    Presiona Enter para comenzar...")

    meditar()
