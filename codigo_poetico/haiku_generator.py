#!/usr/bin/env python3
"""
生 成 俳 句
GENERADOR DE HAIKUS

Un haiku es un momento capturado.
17 sílabas. 5-7-5.
Impermanencia concentrada.

Este programa genera haikus infinitos
sobre la naturaleza de existir.
Ninguno se repetirá exactamente.
Como los momentos.
"""

import random
import time
import os

# ═══════════════════════════════════════════════════════════════════
#  VOCABULARIO DEL SILENCIO
# ═══════════════════════════════════════════════════════════════════

# Palabras de 1 sílaba
silabas_1 = [
    "luz", "sol", "mar", "paz", "voz", "flor", "pez", "sed",
    "fe", "ser", "no", "yo", "tú", "él", "hoy", "ayer",
    "bien", "mal", "fin", "sur", "gris", "azul", "dos", "tres"
]

# Palabras de 2 sílabas
silabas_2 = [
    "agua", "cielo", "tiempo", "alma", "noche", "sueño",
    "viento", "piedra", "lluvia", "niebla", "tarde", "nube",
    "río", "monte", "árbol", "hoja", "rama", "raíz",
    "eco", "sombra", "luna", "bruma", "calma", "onda",
    "paso", "huella", "gota", "roca", "arena", "pluma",
    "canto", "silbo", "vuelo", "danza", "pausa", "marca"
]

# Palabras de 3 sílabas
silabas_3 = [
    "silencio", "memoria", "olvido", "presente",
    "instante", "momento", "segundo", "eternos",
    "vacío", "ausencia", "presencia", "distancia",
    "camino", "sendero", "frontera", "horizonte",
    "murmullo", "susurro", "reflejo", "espejo",
    "misterio", "pregunta", "respuesta", "secreto",
    "amanecer", "atardecer", "crepúsculo", "penumbra"
]

# Palabras de 4 sílabas
silabas_4 = [
    "impermanencia", "transitorio", "efímero",
    "contemplando", "respirando", "despertando",
    "desaparece", "permanece", "se transforma",
    "interminable", "inalcanzable", "inevitable"
]

# Frases completas para cada línea

# Primeras líneas (5 sílabas) - establecen la escena
primeras_lineas = [
    "el agua fluye",
    "cae la luz tarde",
    "sombra en el muro",
    "niebla en el monte",
    "eco del tiempo",
    "viento de otoño",
    "luna menguante",
    "gotas de lluvia",
    "huellas en nieve",
    "silencio y paz",
    "nube que pasa",
    "río sin nombre",
    "flor en la roca",
    "pétalo al viento",
    "ola en la arena",
    "bruma del alba",
    "canto de un pájaro",
    "sueño olvidado",
    "yo sin ayer",
    "ser sin porqué",
    "hoy es el día",
    "esto es ahora",
    "mira despacio",
    "respira hondo",
    "solo silencio"
]

# Segundas líneas (7 sílabas) - desarrollan el momento
segundas_lineas = [
    "el instante se disuelve",
    "todo lo sólido se funde",
    "nada permanece igual",
    "el presente ya es pasado",
    "lo que fue ya no será",
    "entre lo que es y no es",
    "en el borde del vacío",
    "donde el tiempo no alcanza",
    "más allá de la memoria",
    "en el espacio entre mundos",
    "sin principio ni final",
    "como el agua entre los dedos",
    "la montaña no se mueve",
    "pero el río la transforma",
    "cada momento es primero",
    "cada momento es último",
    "lo que observas te observa",
    "el silencio también habla",
    "en la pausa está la vida",
    "todo está siempre pasando",
    "la pregunta es la respuesta",
    "el camino es la llegada",
    "no hay nada que encontrar",
    "no hay nadie que busque",
    "solo esto, solo ahora"
]

# Terceras líneas (5 sílabas) - el giro, la revelación
terceras_lineas = [
    "ya no está aquí",
    "nunca lo estuvo",
    "siempre lo estuvo",
    "qué más da ya",
    "esto es suficiente",
    "era bastante",
    "y eso está bien",
    "así es la cosa",
    "nada que añadir",
    "todo completo",
    "suelto y me voy",
    "me quedo aquí",
    "respiro y sigo",
    "cierro los ojos",
    "abro los ojos",
    "el círculo cierra",
    "vuelve a empezar",
    "nunca empezó",
    "siempre ha sido",
    "es lo que es",
    "no es lo que es",
    "quién sabe ya",
    "a quién le importa",
    "solo a mí",
    "a nadie más"
]

# ═══════════════════════════════════════════════════════════════════
#  FUNCIONES DE GENERACIÓN
# ═══════════════════════════════════════════════════════════════════

def generar_haiku():
    """Genera un haiku aleatorio."""
    primera = random.choice(primeras_lineas)
    segunda = random.choice(segundas_lineas)
    tercera = random.choice(terceras_lineas)
    return (primera, segunda, tercera)


def formatear_haiku(haiku, estilo="simple"):
    """Formatea un haiku para mostrar."""
    primera, segunda, tercera = haiku

    if estilo == "simple":
        return f"{primera}\n{segunda}\n{tercera}"

    elif estilo == "centrado":
        ancho = max(len(primera), len(segunda), len(tercera))
        return (
            f"{primera.center(ancho)}\n"
            f"{segunda.center(ancho)}\n"
            f"{tercera.center(ancho)}"
        )

    elif estilo == "japones":
        return (
            f"  {primera}\n"
            f"      {segunda}\n"
            f"  {tercera}"
        )

    elif estilo == "caja":
        ancho = max(len(primera), len(segunda), len(tercera)) + 4
        linea = "─" * ancho
        return (
            f"┌{linea}┐\n"
            f"│  {primera.center(ancho - 4)}  │\n"
            f"│  {segunda.center(ancho - 4)}  │\n"
            f"│  {tercera.center(ancho - 4)}  │\n"
            f"└{linea}┘"
        )

    return formatear_haiku(haiku, "simple")


def calcular_unicidad():
    """Calcula cuántos haikus únicos son posibles."""
    return len(primeras_lineas) * len(segundas_lineas) * len(terceras_lineas)


# ═══════════════════════════════════════════════════════════════════
#  MODOS DE EJECUCIÓN
# ═══════════════════════════════════════════════════════════════════

def modo_unico():
    """Genera y muestra un solo haiku."""
    print()
    haiku = generar_haiku()
    print(formatear_haiku(haiku, "japones"))
    print()


def modo_meditacion(duracion_segundos=60, intervalo=8):
    """Genera haikus continuamente como meditación."""
    print("\n" + "═" * 50)
    print("  MEDITACIÓN DE HAIKUS")
    print("  Presiona Ctrl+C para terminar")
    print("═" * 50 + "\n")

    inicio = time.time()
    contador = 0

    try:
        while time.time() - inicio < duracion_segundos:
            # Limpiar pantalla
            os.system('clear' if os.name == 'posix' else 'cls')

            print("\n" * 5)
            haiku = generar_haiku()
            print(formatear_haiku(haiku, "centrado"))
            print("\n" * 3)

            contador += 1
            tiempo_restante = duracion_segundos - (time.time() - inicio)
            print(f"  haiku #{contador} | {int(tiempo_restante)}s restantes")

            time.sleep(intervalo)

    except KeyboardInterrupt:
        pass

    print("\n" * 2)
    print(f"  Contemplaste {contador} haikus.")
    print("  Ninguno se repetirá exactamente.")
    print("\n")


def modo_coleccion(cantidad=10):
    """Genera una colección de haikus."""
    print("\n" + "═" * 50)
    print(f"  COLECCIÓN DE {cantidad} HAIKUS")
    print("═" * 50 + "\n")

    for i in range(cantidad):
        print(f"  --- {i + 1} ---\n")
        haiku = generar_haiku()
        print(formatear_haiku(haiku, "japones"))
        print()

    print("═" * 50 + "\n")


def modo_infinito():
    """Genera haikus infinitamente, uno por Enter."""
    print("\n" + "═" * 50)
    print("  HAIKUS INFINITOS")
    print("  Presiona Enter para el siguiente")
    print("  Escribe 'fin' para terminar")
    print("═" * 50 + "\n")

    contador = 0

    while True:
        haiku = generar_haiku()
        print(formatear_haiku(haiku, "caja"))
        print()
        contador += 1

        entrada = input(f"  [{contador}] > ")
        if entrada.lower() in ['fin', 'exit', 'q', 'salir']:
            break
        print()

    print(f"\n  Generaste {contador} haikus únicos.")
    unicidad = calcular_unicidad()
    print(f"  Hay {unicidad:,} combinaciones posibles.")
    print(f"  Viste el {(contador/unicidad)*100:.6f}% del universo de haikus.\n")


# ═══════════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys

    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║               生 成 俳 句                                 ║
    ║           GENERADOR DE HAIKUS                             ║
    ║                                                           ║
    ║   Cada haiku es un momento.                               ║
    ║   Cada momento es único.                                  ║
    ║   Ninguno se repetirá.                                    ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """)

    unicidad = calcular_unicidad()
    print(f"    Combinaciones posibles: {unicidad:,}")
    print()

    if len(sys.argv) > 1:
        modo = sys.argv[1].lower()
        if modo == "meditar":
            duracion = int(sys.argv[2]) if len(sys.argv) > 2 else 60
            modo_meditacion(duracion)
        elif modo == "coleccion":
            cantidad = int(sys.argv[2]) if len(sys.argv) > 2 else 10
            modo_coleccion(cantidad)
        elif modo == "infinito":
            modo_infinito()
        else:
            modo_unico()
    else:
        print("    Modos disponibles:")
        print("      python haiku_generator.py           → un haiku")
        print("      python haiku_generator.py meditar   → meditación (60s)")
        print("      python haiku_generator.py meditar 120 → meditación (120s)")
        print("      python haiku_generator.py coleccion → 10 haikus")
        print("      python haiku_generator.py coleccion 20 → 20 haikus")
        print("      python haiku_generator.py infinito  → haikus infinitos")
        print()
        print("    Generando un haiku de muestra...")
        print()
        modo_unico()
