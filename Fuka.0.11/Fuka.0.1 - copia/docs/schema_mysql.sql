-- Esquema equivalente al de SQLite (services/database.py),
-- adaptado a sintaxis MySQL. Se ejecuta automáticamente al
-- crear el contenedor de MySQL (ver docker-compose.yml), o se
-- puede pegar directamente en phpMyAdmin -> pestaña SQL.

CREATE TABLE IF NOT EXISTS contenidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL UNIQUE,
    carpeta VARCHAR(500) NOT NULL,
    poster VARCHAR(500),
    descripcion TEXT,
    tipo VARCHAR(50) DEFAULT 'serie',
    anio INT,
    temporada VARCHAR(100),
    genero VARCHAR(255),
    estado VARCHAR(50) DEFAULT 'Desconocido'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS archivos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    contenido_id INT NOT NULL,
    nombre VARCHAR(255) NOT NULL,
    ruta VARCHAR(500) NOT NULL UNIQUE,
    extension VARCHAR(20),
    tamano BIGINT DEFAULT 0,
    FOREIGN KEY (contenido_id) REFERENCES contenidos(id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
