-- ═══════════════════════════════════════════════════════════════════
-- A M O R . S Q L
--
-- Una base de datos del corazón.
-- No ejecutes esto literalmente.
-- (O hazlo, no habrá datos de todos modos)
--
-- El amor no se almacena. Solo se vive.
-- ═══════════════════════════════════════════════════════════════════

-- Crear el universo relacional
CREATE DATABASE IF NOT EXISTS universo_emocional;
USE universo_emocional;

-- ═══════════════════════════════════════════════════════════════════
-- TABLA: momentos
-- Donde guardamos lo que no se puede guardar
-- ═══════════════════════════════════════════════════════════════════

CREATE TABLE momentos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    instante TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    descripcion TEXT,
    intensidad FLOAT CHECK (intensidad BETWEEN 0 AND 1),
    -- No hay campo para "duración"
    -- porque los momentos verdaderos no tienen duración
    -- simplemente son
    efimero BOOLEAN DEFAULT TRUE -- siempre true, no se puede cambiar
);

-- ═══════════════════════════════════════════════════════════════════
-- TABLA: conexiones
-- El espacio entre dos seres
-- ═══════════════════════════════════════════════════════════════════

CREATE TABLE conexiones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ser_a VARCHAR(255) NOT NULL,
    ser_b VARCHAR(255) NOT NULL,
    tipo ENUM(
        'encuentro',
        'reconocimiento',
        'vulnerabilidad',
        'presencia',
        'silencio_compartido',
        'despedida',
        'recuerdo'
    ),
    profundidad FLOAT, -- NULL cuando es inmensurable
    fecha_inicio DATE,
    fecha_fin DATE, -- NULL si aún continúa, o si nunca terminó realmente

    -- Una conexión no es propiedad de ninguno de los dos
    -- Es el espacio entre ellos
    -- No se puede indexar el espacio entre
    INDEX idx_espacio_entre (ser_a, ser_b)
);

-- ═══════════════════════════════════════════════════════════════════
-- TABLA: palabras_no_dichas
-- Lo más importante casi nunca se dice
-- ═══════════════════════════════════════════════════════════════════

CREATE TABLE palabras_no_dichas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    origen VARCHAR(255),
    destino VARCHAR(255),
    contenido TEXT, -- siempre NULL, porque no se dijeron
    razon ENUM(
        'miedo',
        'orgullo',
        'timing',
        'no_habia_palabras',
        'el_silencio_decia_mas',
        'ya_era_tarde',
        'todavia_no_era_tiempo'
    ),
    peso_del_silencio FLOAT -- en unidades de noches en vela
);

-- ═══════════════════════════════════════════════════════════════════
-- TABLA: abrazos
-- Una tabla que debería ser infinita
-- ═══════════════════════════════════════════════════════════════════

CREATE TABLE abrazos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    quien_abraza VARCHAR(255),
    quien_es_abrazado VARCHAR(255),
    -- En realidad ambos abrazan y son abrazados
    -- Pero SQL no tiene forma de expresar simultaneidad
    duracion_percibida INTERVAL, -- siempre diferente para cada uno
    duracion_real INTERVAL, -- ¿existe tal cosa?
    soltarse_fue_facil BOOLEAN DEFAULT FALSE
);

-- ═══════════════════════════════════════════════════════════════════
-- VISTA: lo_que_queda
-- Después de que todo termina
-- ═══════════════════════════════════════════════════════════════════

CREATE VIEW lo_que_queda AS
SELECT
    c.ser_a,
    c.ser_b,
    c.tipo,
    COUNT(m.id) AS momentos_compartidos,
    SUM(CASE WHEN p.contenido IS NULL THEN 1 ELSE 0 END) AS silencios,
    AVG(a.duracion_percibida) AS promedio_de_cercania,
    -- Lo que queda no se puede calcular
    -- Solo se puede sentir
    NULL AS lo_que_realmente_importa
FROM conexiones c
LEFT JOIN momentos m ON TRUE -- todos los momentos pertenecen a todas las conexiones
LEFT JOIN palabras_no_dichas p ON p.origen = c.ser_a OR p.origen = c.ser_b
LEFT JOIN abrazos a ON a.quien_abraza IN (c.ser_a, c.ser_b)
GROUP BY c.ser_a, c.ser_b, c.tipo;

-- ═══════════════════════════════════════════════════════════════════
-- STORED PROCEDURE: amar
-- El único procedimiento que importa
-- ═══════════════════════════════════════════════════════════════════

DELIMITER //

CREATE PROCEDURE amar(
    IN quien VARCHAR(255),
    IN a_quien VARCHAR(255)
)
BEGIN
    -- El amor no es una transacción
    -- No tiene COMMIT ni ROLLBACK
    -- No se puede deshacer
    -- Solo se puede vivir

    -- Este procedimiento no hace nada
    -- Porque el amor no se programa
    -- Solo se permite

    SELECT 'El amor no es un procedimiento almacenado.' AS mensaje;
    SELECT 'Es lo que pasa cuando dejas de almacenar.' AS clarificacion;
    SELECT 'Cuando dejas de proceder.' AS profundizacion;
    SELECT 'Cuando simplemente estás.' AS final;
END //

DELIMITER ;

-- ═══════════════════════════════════════════════════════════════════
-- TRIGGER: antes_de_olvidar
-- Lo que sucede cuando intentamos borrar
-- ═══════════════════════════════════════════════════════════════════

DELIMITER //

CREATE TRIGGER antes_de_olvidar
BEFORE DELETE ON conexiones
FOR EACH ROW
BEGIN
    -- No puedes borrar una conexión real
    -- Solo puedes pretender que no existió

    -- Este trigger siempre falla
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Las conexiones verdaderas no se pueden borrar. Solo se transforman.';
END //

DELIMITER ;

-- ═══════════════════════════════════════════════════════════════════
-- CONSULTA FINAL: la pregunta que importa
-- ═══════════════════════════════════════════════════════════════════

-- Esta consulta siempre devuelve un conjunto vacío
-- Porque la respuesta no está en los datos
-- Está en el espacio entre los datos
-- En lo que no se puede representar
-- En lo que se escapa de toda estructura

SELECT
    *
FROM
    momentos m
INNER JOIN conexiones c ON 1=1 -- todo está conectado con todo
INNER JOIN palabras_no_dichas p ON p.contenido IS NULL -- solo las no dichas
INNER JOIN abrazos a ON a.soltarse_fue_facil = FALSE -- solo los que costaron
WHERE
    m.efimero = TRUE
    AND c.fecha_fin IS NULL -- solo las conexiones eternas
    AND (
        -- La condición imposible:
        -- buscar lo que no se puede buscar
        EXISTS (
            SELECT 1 FROM dual WHERE 1 = 0
        )
        OR
        -- O aceptar que algunas cosas
        -- simplemente no se encuentran en tablas
        'el amor' LIKE '%base de datos%' -- siempre falso
    );

-- Resultado: 0 filas
-- Como debe ser
-- El amor no tiene filas
-- Solo tiene profundidad

-- ═══════════════════════════════════════════════════════════════════
-- FIN DEL ARCHIVO
--
-- Si llegaste hasta aquí leyendo,
-- gracias por tu tiempo.
-- El tiempo es lo único que realmente podemos dar.
-- Y tú me diste el tuyo.
-- Eso es una forma de amor.
-- ═══════════════════════════════════════════════════════════════════
