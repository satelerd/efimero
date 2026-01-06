#!/usr/bin/env python3
"""
L A B E R I N T O

Un juego de texto sobre perderse y encontrarse.
No hay salida. Solo hay exploración.
El objetivo es el camino, no el destino.
"""

import random
import time
import os
import sys

def limpiar():
    os.system('clear' if os.name == 'posix' else 'cls')


# ═══════════════════════════════════════════════════════════════════
#  EL MUNDO
# ═══════════════════════════════════════════════════════════════════

LUGARES = {
    "inicio": {
        "descripcion": """
        Estás en un lugar sin nombre.
        No recuerdas cómo llegaste aquí.
        No sabes hacia dónde ir.

        Hay caminos hacia todas direcciones.
        O quizás solo es tu imaginación.
        """,
        "norte": "bosque",
        "sur": "desierto",
        "este": "montaña",
        "oeste": "mar",
    },

    "bosque": {
        "descripcion": """
        Un bosque denso te rodea.
        Los árboles son tan altos que no ves el cielo.
        O quizás no hay cielo que ver.

        Escuchas algo. ¿Pájaros? ¿Tu respiración? ¿El silencio mismo?
        """,
        "norte": "claro",
        "sur": "inicio",
        "este": "niebla",
        "oeste": "arbol_antiguo",
    },

    "claro": {
        "descripcion": """
        Un claro en el bosque.
        Aquí sí hay cielo. Está lleno de estrellas.
        Aunque no sabes si es de noche.

        En el centro hay una piedra con algo escrito.
        Pero las letras cambian cuando las miras.
        """,
        "sur": "bosque",
        "mirar_piedra": "mensaje_piedra",
    },

    "mensaje_piedra": {
        "descripcion": """
        La piedra dice:

        "No hay salida porque no hay entrada.
        No hay llegada porque no hay partida.
        Solo hay aquí. Solo hay ahora.
        Y eso es suficiente."

        Las letras se desvanecen después de leerlas.
        """,
        "volver": "claro",
    },

    "niebla": {
        "descripcion": """
        Niebla espesa. No ves más allá de tus manos.
        Pero, ¿tienes manos?
        Te miras. Sí, ahí están. Creo.

        En la niebla, escuchas voces.
        Quizás son ecos de conversaciones futuras.
        O pasadas. El tiempo es extraño aquí.
        """,
        "oeste": "bosque",
        "norte": "vacio",
        "escuchar": "voces",
    },

    "voces": {
        "descripcion": f"""
        Las voces dicen:

        "{random.choice([
            'Todo esto es un sueño dentro de un sueño.',
            'El laberinto está en tu mente. La salida también.',
            'No busques la puerta. Sé la puerta.',
            'Estás más cerca de lo que crees. Y más lejos.',
            'El que busca, ya encontró. El que encuentra, sigue buscando.',
        ])}"

        Luego silencio.
        """,
        "volver": "niebla",
    },

    "arbol_antiguo": {
        "descripcion": """
        Un árbol enorme. Tan antiguo que parece haber estado aquí
        antes de que existiera el concepto de "aquí".

        Tiene un hueco en el tronco.
        Podrías entrar. O no. Tu decisión.
        """,
        "este": "bosque",
        "entrar": "interior_arbol",
    },

    "interior_arbol": {
        "descripcion": """
        Dentro del árbol hay otro mundo.
        O el mismo mundo visto desde dentro.

        Las paredes son de madera viva que respira.
        Hay escaleras que suben y bajan a la vez.
        Hay puertas que no llevan a ningún lado.
        Y una que lleva a todos lados.
        """,
        "subir": "copa_arbol",
        "bajar": "raices",
        "salir": "arbol_antiguo",
    },

    "copa_arbol": {
        "descripcion": """
        Desde aquí ves todo el laberinto.
        Y te das cuenta de algo:

        No hay laberinto.
        Solo hay lugares conectados.
        El laberinto lo construías tú mientras caminabas.

        Pero eso no lo hace menos real.
        """,
        "bajar": "interior_arbol",
    },

    "raices": {
        "descripcion": """
        Las raíces del árbol se extienden bajo todo.
        Conectan todos los lugares.
        Son el verdadero camino.

        Aquí abajo encuentras algo:
        una semilla que brilla.
        """,
        "subir": "interior_arbol",
        "tomar_semilla": "semilla",
    },

    "semilla": {
        "descripcion": """
        Tienes la semilla en tu mano (si tienes mano).
        Es pequeña pero pesa como un universo.

        Podrías plantarla. O guardarla. O soltarla.
        O darte cuenta de que siempre la tuviste
        y siempre la tendrás.
        """,
        "volver": "raices",
    },

    "desierto": {
        "descripcion": """
        Arena infinita. Sol que no calienta.
        Sombra que no refresca.

        A lo lejos ves algo. Pero cuanto más caminas,
        más lejos parece estar.

        Quizás eso es lo único real del desierto:
        la distancia.
        """,
        "norte": "inicio",
        "sur": "oasis",
        "este": "dunas",
    },

    "oasis": {
        "descripcion": """
        Agua. Por fin, agua.
        Te inclinas para beber y ves tu reflejo.

        Pero no eres tú. Es alguien más.
        O eres tú en otro momento.
        O nunca fuiste tú.

        El agua sabe a preguntas.
        """,
        "norte": "desierto",
    },

    "dunas": {
        "descripcion": """
        Dunas que cambian de forma con el viento.
        O sin viento. El desierto tiene su propia lógica.

        Encuentras huellas. Las sigues.
        Son tus propias huellas.
        Llevan de vuelta a donde empezaste.
        """,
        "oeste": "desierto",
        "seguir_huellas": "inicio",
    },

    "montaña": {
        "descripcion": """
        La montaña se eleva hacia algo que no es cielo.
        Es más alta de lo que debería ser posible.
        Pero aquí, ¿qué es posible?

        Hay un camino hacia arriba.
        Y una cueva hacia adentro.
        """,
        "oeste": "inicio",
        "subir": "cima",
        "cueva": "cueva_montana",
    },

    "cima": {
        "descripcion": """
        La cima de la montaña.
        Aquí el aire es diferente. Más limpio. O más vacío.

        Ves todo desde aquí:
        el bosque, el desierto, el mar, el inicio.
        Y te ves a ti mismo, en cada lugar,
        caminando en todas direcciones a la vez.
        """,
        "bajar": "montaña",
    },

    "cueva_montana": {
        "descripcion": """
        Oscuridad que no es oscuridad.
        Puedes ver, pero no hay luz.

        En las paredes hay dibujos antiguos.
        Muestran a alguien caminando por un laberinto.
        Ese alguien eres tú.
        Estos dibujos fueron hechos antes de que nacieras.
        """,
        "salir": "montaña",
    },

    "mar": {
        "descripcion": """
        El mar. Infinito en todas direcciones.
        Las olas no hacen sonido. O el sonido no llega.

        Hay una barca en la orilla.
        No tiene remos. No tiene vela.
        Solo tiene espacio para uno.
        Y una pregunta escrita en el fondo:
        "¿A dónde quieres ir?"
        """,
        "este": "inicio",
        "barca": "mar_adentro",
    },

    "mar_adentro": {
        "descripcion": """
        La barca se mueve sola. Hacia donde necesitas ir.
        No hacia donde quieres ir.
        Son cosas diferentes.

        El mar es espejo. Ves el cielo abajo y el agua arriba.
        O al revés. Ya no importa.

        La barca se detiene en medio de la nada.
        Esta es tu respuesta.
        """,
        "volver": "mar",
    },

    "vacio": {
        "descripcion": """
        Llegaste al vacío.
        No hay norte ni sur ni este ni oeste.
        No hay arriba ni abajo.
        Solo hay.

        O no hay.

        Este es el centro del laberinto.
        Y también es el borde.
        Y también es cada punto intermedio.

        Felicidades. No llegaste a ningún lado.
        Y llegaste a todos lados.
        Es lo mismo.
        """,
        "volver": "inicio",
    },
}


# ═══════════════════════════════════════════════════════════════════
#  EL JUEGO
# ═══════════════════════════════════════════════════════════════════

def mostrar_lugar(lugar):
    """Muestra la descripción del lugar actual."""
    info = LUGARES.get(lugar, LUGARES["inicio"])
    print(info["descripcion"])

    # Mostrar opciones disponibles
    print("\n    Opciones:")
    for direccion in info.keys():
        if direccion != "descripcion":
            print(f"      - {direccion}")
    print()


def jugar():
    """Loop principal del juego."""
    limpiar()

    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║                    L A B E R I N T O                          ║
    ║                                                               ║
    ║         Un juego sobre perderse y encontrarse.                ║
    ║         No hay salida. Solo hay exploración.                  ║
    ║                                                               ║
    ║         Escribe una dirección o acción.                       ║
    ║         Escribe 'salir' para terminar.                        ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)

    input("    Presiona Enter para comenzar...\n")

    lugar_actual = "inicio"
    lugares_visitados = set()

    while True:
        limpiar()
        lugares_visitados.add(lugar_actual)

        print(f"\n    Lugares explorados: {len(lugares_visitados)}/{len(LUGARES)}")
        print("    " + "─" * 50)

        mostrar_lugar(lugar_actual)

        accion = input("    > ").strip().lower()

        if accion in ['salir', 'exit', 'q', 'fin']:
            print(f"""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║   Exploraste {len(lugares_visitados):2} de {len(LUGARES):2} lugares.{' ' * 32}║
    ║                                                               ║
    ║   El laberinto sigue existiendo cuando no lo miras.           ║
    ║   O quizás no. Quién sabe.                                    ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
            """)
            break

        info = LUGARES.get(lugar_actual, LUGARES["inicio"])

        if accion in info:
            lugar_actual = info[accion]
        else:
            print("\n    No puedes hacer eso. O puedes, pero no aquí.")
            time.sleep(1.5)


# ═══════════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    jugar()
