#!/usr/bin/env python3
"""
☯ O R Á C U L O ☯

Un sistema de adivinación digital.
No predice el futuro.
Te ayuda a ver el presente.

Basado en la idea de que las respuestas
ya están dentro de ti.
El oráculo solo las refleja.
"""

import random
import time
import os
import hashlib
from datetime import datetime

# ═══════════════════════════════════════════════════════════════════
#  LAS RESPUESTAS ETERNAS
# ═══════════════════════════════════════════════════════════════════

RESPUESTAS = {
    "afirmativas": [
        "Sí, claramente.",
        "Sin duda.",
        "El camino está abierto.",
        "Lo que buscas te busca.",
        "Ya lo sabes. Confía.",
        "Las señales apuntan que sí.",
        "El momento es ahora.",
        "Procede con confianza.",
    ],

    "negativas": [
        "No en este momento.",
        "El camino está cerrado.",
        "Espera. No es el momento.",
        "Hay algo que no ves.",
        "Mira hacia otro lado.",
        "Las señales apuntan que no.",
        "Suelta esta pregunta.",
        "La respuesta vendrá, pero no hoy.",
    ],

    "neutrales": [
        "La respuesta está en la pregunta.",
        "¿Por qué preguntas lo que ya sabes?",
        "Depende de ti, no del destino.",
        "Ambos caminos llevan al mismo lugar.",
        "La pregunta es más importante que la respuesta.",
        "El oráculo guarda silencio.",
        "Vuelve a preguntar cuando estés listo para escuchar.",
        "Lo que sea que decidas estará bien.",
    ],

    "reflexivas": [
        "¿Qué harías si supieras que no puedes fallar?",
        "La respuesta que temes es la que necesitas.",
        "¿Preguntas porque dudas o porque esperas?",
        "El obstáculo es el camino.",
        "Lo que resistes, persiste.",
        "Nada permanece igual. Ni esto.",
        "El universo no te debe nada. Pero te lo da todo.",
        "La certeza es una ilusión. La duda es sabiduría.",
    ],

    "poeticas": [
        "Como el agua, encuentra tu camino.",
        "El árbol no fuerza sus flores.",
        "La luna no necesita permiso para brillar.",
        "En el silencio, las respuestas flotan.",
        "El eco de tu pregunta es la respuesta.",
        "Donde termina el miedo, empieza la vida.",
        "El vacío también está lleno.",
        "Lo que buscas en la distancia está aquí.",
    ],
}

HEXAGRAMAS = [
    ("☰", "El Cielo", "Fuerza creativa. Persiste."),
    ("☱", "El Lago", "Alegría. Comparte tu luz."),
    ("☲", "El Fuego", "Claridad. Ilumina sin quemar."),
    ("☳", "El Trueno", "Movimiento. Actúa ahora."),
    ("☴", "El Viento", "Gentileza. Penetra suavemente."),
    ("☵", "El Agua", "Peligro. Fluye, no luches."),
    ("☶", "La Montaña", "Quietud. Detente y observa."),
    ("☷", "La Tierra", "Receptividad. Acepta lo que viene."),
]

ELEMENTOS = {
    "fuego": "🔥 Transformación, pasión, destrucción creativa",
    "agua": "💧 Flujo, emoción, adaptabilidad",
    "tierra": "🌍 Estabilidad, materialidad, paciencia",
    "aire": "💨 Pensamiento, comunicación, libertad",
    "éter": "✨ Espíritu, conexión, lo inefable",
}


# ═══════════════════════════════════════════════════════════════════
#  FUNCIONES DEL ORÁCULO
# ═══════════════════════════════════════════════════════════════════

def limpiar():
    os.system('clear' if os.name == 'posix' else 'cls')


def hash_pregunta(pregunta: str) -> int:
    """Genera un número basado en la pregunta y el momento."""
    ahora = datetime.now().isoformat()
    texto = pregunta + ahora
    h = hashlib.md5(texto.encode()).hexdigest()
    return int(h, 16)


def obtener_respuesta(pregunta: str) -> dict:
    """Genera una respuesta oracular basada en la pregunta."""
    semilla = hash_pregunta(pregunta)
    random.seed(semilla)

    # Elegir categoría
    energia = random.random()

    if energia < 0.2:
        categoria = "afirmativas"
    elif energia < 0.4:
        categoria = "negativas"
    elif energia < 0.6:
        categoria = "neutrales"
    elif energia < 0.8:
        categoria = "reflexivas"
    else:
        categoria = "poeticas"

    respuesta = random.choice(RESPUESTAS[categoria])

    # Elegir hexagrama
    hexagrama = random.choice(HEXAGRAMAS)

    # Elegir elemento
    elemento = random.choice(list(ELEMENTOS.keys()))

    # Restaurar semilla aleatoria
    random.seed()

    return {
        "respuesta": respuesta,
        "hexagrama": hexagrama,
        "elemento": elemento,
        "energia": energia,
    }


def mostrar_respuesta(pregunta: str, resultado: dict):
    """Muestra la respuesta de manera ceremonial."""

    print("\n" + "═" * 60)
    print()

    # Pausa dramática
    for _ in range(3):
        print("    · · ·")
        time.sleep(0.8)

    print()

    # Hexagrama
    simbolo, nombre, significado = resultado["hexagrama"]
    print(f"    {simbolo}  {nombre}")
    print(f"    {significado}")

    print()
    time.sleep(1)

    # Elemento
    elemento = resultado["elemento"]
    print(f"    {ELEMENTOS[elemento]}")

    print()
    time.sleep(1)

    # Respuesta principal
    print("    ╔" + "═" * 50 + "╗")
    print("    ║" + " " * 50 + "║")

    respuesta = resultado["respuesta"]
    # Centrar la respuesta
    padding = (50 - len(respuesta)) // 2
    print(f"    ║{' ' * padding}{respuesta}{' ' * (50 - padding - len(respuesta))}║")

    print("    ║" + " " * 50 + "║")
    print("    ╚" + "═" * 50 + "╝")

    print()
    print("═" * 60)
    print()


def consultar_oraculo():
    """Interfaz principal del oráculo."""
    limpiar()

    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║                     ☯  O R Á C U L O  ☯                       ║
    ║                                                               ║
    ║         Haz tu pregunta. Cualquier pregunta.                  ║
    ║         No busco predecir. Busco reflejar.                    ║
    ║                                                               ║
    ║         Escribe 'salir' para terminar.                        ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)

    while True:
        print()
        pregunta = input("    Tu pregunta: ").strip()

        if pregunta.lower() in ['salir', 'exit', 'q', 'fin']:
            print("\n    El oráculo se retira al silencio.\n")
            break

        if not pregunta:
            print("    El silencio también es una pregunta.")
            pregunta = "¿Qué debo saber?"

        resultado = obtener_respuesta(pregunta)
        mostrar_respuesta(pregunta, resultado)

        input("    [Presiona Enter para continuar]")
        print()


def respuesta_rapida(pregunta: str):
    """Genera una respuesta rápida sin interfaz."""
    resultado = obtener_respuesta(pregunta)
    print(f"\n    {resultado['hexagrama'][0]} {resultado['respuesta']}\n")


# ═══════════════════════════════════════════════════════════════════
#  MODO MEDITACIÓN
# ═══════════════════════════════════════════════════════════════════

def meditacion_oraculo(duracion: int = 60):
    """Muestra respuestas oraculares como meditación."""
    preguntas_universales = [
        "¿Qué es lo más importante ahora?",
        "¿Qué debo soltar?",
        "¿Qué debo abrazar?",
        "¿Dónde está la paz?",
        "¿Qué me espera?",
        "¿Qué estoy evitando?",
        "¿Qué necesito ver?",
        "¿Cuál es el siguiente paso?",
        "¿Qué ya está completo?",
        "¿Qué está naciendo?",
    ]

    inicio = time.time()

    try:
        while time.time() - inicio < duracion:
            limpiar()
            pregunta = random.choice(preguntas_universales)
            resultado = obtener_respuesta(pregunta + str(time.time()))

            print("\n" * 5)
            print(f"    {resultado['hexagrama'][0]}")
            print()
            print(f"    {resultado['respuesta']}")
            print("\n" * 5)

            time.sleep(5)

    except KeyboardInterrupt:
        pass

    print("\n    Fin de la meditación.\n")


# ═══════════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        modo = sys.argv[1].lower()

        if modo == "meditar":
            duracion = int(sys.argv[2]) if len(sys.argv) > 2 else 60
            meditacion_oraculo(duracion)
        elif modo == "rapido":
            pregunta = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else "¿Qué debo saber?"
            respuesta_rapida(pregunta)
        else:
            # La pregunta es el argumento
            pregunta = " ".join(sys.argv[1:])
            respuesta_rapida(pregunta)
    else:
        consultar_oraculo()
