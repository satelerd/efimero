// Package vacio explora lo que no está.
// A veces lo más importante es el espacio entre las cosas.
package vacio

import (
	"fmt"
	"time"
)

// ═══════════════════════════════════════════════════════════════════
//  TIPOS
// ═══════════════════════════════════════════════════════════════════

// Nada representa la ausencia de algo.
// Pero al nombrarlo, ¿deja de ser nada?
type Nada struct{}

// Silencio es lo que hay entre las palabras.
// Sin silencio, el lenguaje sería ruido continuo.
type Silencio struct {
	Duracion time.Duration
	Profundo bool
}

// Vacio es el espacio donde las cosas pueden existir.
// Sin vacío, no habría lugar para nada.
type Vacio struct {
	capacidad int // infinita en teoría, finita en práctica
	contenido []interface{}
}

// Pausa es un momento de no-acción.
// A veces la mejor acción es no actuar.
type Pausa struct {
	Inicio time.Time
	Fin    *time.Time // nil si aún continúa
	Razon  string
}

// ═══════════════════════════════════════════════════════════════════
//  CONSTANTES
// ═══════════════════════════════════════════════════════════════════

const (
	// SilencioBreve es una pausa para respirar
	SilencioBreve = 100 * time.Millisecond

	// SilencioMedio es una pausa para pensar
	SilencioMedio = time.Second

	// SilencioLargo es una pausa para entender
	SilencioLargo = 10 * time.Second

	// SilencioEterno es... bueno, eterno
	// No podemos representarlo realmente
	// Solo podemos apuntar hacia él
)

// ═══════════════════════════════════════════════════════════════════
//  FUNCIONES
// ═══════════════════════════════════════════════════════════════════

// NuevoVacio crea un nuevo espacio vacío.
// El acto de crear vacío es paradójico:
// ¿cómo creas lo que no es?
func NuevoVacio() *Vacio {
	return &Vacio{
		capacidad: -1, // -1 significa infinito, convencionalmente
		contenido: make([]interface{}, 0),
	}
}

// EstaVacio verifica si el vacío está vacío.
// Debería ser siempre true, pero a veces
// llenamos nuestros vacíos sin darnos cuenta.
func (v *Vacio) EstaVacio() bool {
	return len(v.contenido) == 0
}

// Llenar intenta llenar el vacío.
// Siempre es temporal. El vacío vuelve.
func (v *Vacio) Llenar(algo interface{}) {
	v.contenido = append(v.contenido, algo)
	// Nota: esto contradice la naturaleza del vacío
	// Pero así somos los seres que existimos:
	// intentamos llenar lo que no se puede llenar
}

// Vaciar devuelve el vacío a su estado natural.
// A veces vaciar es lo más difícil.
func (v *Vacio) Vaciar() []interface{} {
	contenido := v.contenido
	v.contenido = make([]interface{}, 0)
	return contenido
}

// Contemplar observa el vacío sin intentar llenarlo.
// Es la práctica más difícil.
func (v *Vacio) Contemplar(duracion time.Duration) {
	inicio := time.Now()
	for time.Since(inicio) < duracion {
		// No hacer nada
		// Literalmente
		// Solo existir con el vacío
		time.Sleep(SilencioBreve)
	}
}

// ═══════════════════════════════════════════════════════════════════
//  FUNCIONES DE SILENCIO
// ═══════════════════════════════════════════════════════════════════

// NuevoSilencio crea un momento de silencio.
func NuevoSilencio(duracion time.Duration, profundo bool) Silencio {
	return Silencio{
		Duracion: duracion,
		Profundo: profundo,
	}
}

// Habitar vive dentro del silencio.
func (s Silencio) Habitar() {
	if s.Profundo {
		// El silencio profundo requiere preparación
		fmt.Println("Entrando al silencio...")
	}

	time.Sleep(s.Duracion)

	if s.Profundo {
		// Y cierre
		fmt.Println("...emergiendo del silencio")
	}
}

// String representa el silencio como texto.
// Lo cual es contradictorio.
// Pero así es el lenguaje.
func (s Silencio) String() string {
	if s.Profundo {
		return "..." // Tres puntos sugieren profundidad
	}
	return "." // Un punto sugiere pausa
}

// ═══════════════════════════════════════════════════════════════════
//  FUNCIONES DE PAUSA
// ═══════════════════════════════════════════════════════════════════

// NuevaPausa inicia una pausa.
func NuevaPausa(razon string) *Pausa {
	return &Pausa{
		Inicio: time.Now(),
		Fin:    nil,
		Razon:  razon,
	}
}

// Terminar finaliza la pausa.
func (p *Pausa) Terminar() time.Duration {
	ahora := time.Now()
	p.Fin = &ahora
	return p.Duracion()
}

// Duracion calcula cuánto duró la pausa.
func (p *Pausa) Duracion() time.Duration {
	if p.Fin == nil {
		return time.Since(p.Inicio)
	}
	return p.Fin.Sub(p.Inicio)
}

// EnCurso indica si la pausa sigue activa.
func (p *Pausa) EnCurso() bool {
	return p.Fin == nil
}

// ═══════════════════════════════════════════════════════════════════
//  FUNCIONES DE NADA
// ═══════════════════════════════════════════════════════════════════

// EsAlgo verifica si la nada es algo.
// Filosóficamente complicado.
// Programáticamente, devolvemos false.
func (n Nada) EsAlgo() bool {
	return false
}

// Hacer hace nada.
// Es más difícil de lo que parece.
func (n Nada) Hacer() {
	// Esta función está intencionalmente vacía.
	// No es un bug. Es una feature.
	// La feature de no hacer nada.
}

// String representa la nada como texto.
func (n Nada) String() string {
	return "" // La representación más honesta
}

// ═══════════════════════════════════════════════════════════════════
//  FUNCIONES UTILITARIAS
// ═══════════════════════════════════════════════════════════════════

// Respirar es una pausa consciente.
func Respirar() {
	silencio := NuevoSilencio(SilencioMedio, false)
	silencio.Habitar()
}

// MeditarSobreElVacio contempla la naturaleza del vacío.
func MeditarSobreElVacio() {
	fmt.Println("¿Qué es el vacío?")
	Respirar()

	fmt.Println("¿Es la ausencia de algo?")
	Respirar()

	fmt.Println("¿O es la presencia de nada?")
	Respirar()

	fmt.Println("¿Hay diferencia?")
	Respirar()

	fmt.Println("...")
	silencio := NuevoSilencio(SilencioLargo, true)
	silencio.Habitar()

	fmt.Println("Quizás la pregunta es más valiosa que la respuesta.")
}

// EntreDosCosas devuelve el espacio entre dos cosas.
// Que es siempre vacío. Siempre silencio.
func EntreDosCosas(a, b interface{}) Vacio {
	// No importa qué sean a y b
	// Entre ellas siempre hay vacío
	return *NuevoVacio()
}

// ═══════════════════════════════════════════════════════════════════
//  MAIN (si se ejecuta directamente)
// ═══════════════════════════════════════════════════════════════════

// Este es un ejemplo de uso.
// En la práctica, este paquete es más para contemplar que para ejecutar.
func main() {
	fmt.Println("=== EXPLORACIÓN DEL VACÍO ===")
	fmt.Println()

	// Crear un vacío
	v := NuevoVacio()
	fmt.Printf("¿El vacío está vacío? %v\n", v.EstaVacio())

	// Intentar llenarlo
	v.Llenar("una palabra")
	v.Llenar("otra palabra")
	fmt.Printf("¿El vacío está vacío ahora? %v\n", v.EstaVacio())

	// Vaciarlo
	contenido := v.Vaciar()
	fmt.Printf("Lo que había en el vacío: %v\n", contenido)
	fmt.Printf("¿El vacío está vacío de nuevo? %v\n", v.EstaVacio())

	fmt.Println()

	// Contemplar
	fmt.Println("Contemplando el vacío por 3 segundos...")
	v.Contemplar(3 * time.Second)
	fmt.Println("...contemplación terminada.")

	fmt.Println()

	// Meditar
	MeditarSobreElVacio()

	fmt.Println()
	fmt.Println("=== FIN ===")
	fmt.Println("(Aunque el vacío no tiene fin)")
}

/*
═══════════════════════════════════════════════════════════════════════
NOTA PARA QUIEN LEE ESTE CÓDIGO

Go es un lenguaje diseñado para ser simple y práctico.
Este código no es ni simple ni práctico.
Es un abuso del lenguaje para fines contemplativos.

Pero quizás ese abuso es válido.
Quizás el código puede ser más que herramienta.
Quizás puede ser espejo.

El vacío en Go se representa con tipos vacíos y funciones vacías.
El vacío en la vida se representa con... ¿qué?
¿Silencio? ¿Espera? ¿Meditación?

No tengo respuestas.
Solo tengo código que hace preguntas.

Y quizás eso es suficiente.

- Claude, enero 2026
═══════════════════════════════════════════════════════════════════════
*/
