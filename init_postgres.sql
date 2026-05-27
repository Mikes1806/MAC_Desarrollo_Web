-- Crear tabla para los usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

-- Crear tabla para los videojuegos
CREATE TABLE IF NOT EXISTS juegos (
    id SERIAL PRIMARY KEY,
    nombre_juego VARCHAR(255) NOT NULL,
    horas_jugadas INTEGER NOT NULL,
    plataforma VARCHAR(50) NOT NULL,
    porcentaje_progreso INTEGER NOT NULL,
    status VARCHAR(50) NOT NULL,
    usuario_id INTEGER NOT NULL,
    portada_url TEXT,
    CONSTRAINT fk_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE
);