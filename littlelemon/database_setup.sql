-- Script de configuración de base de datos para Little Lemon
-- Ejecutar este script en MySQL antes de ejecutar las migraciones

-- Crear base de datos
CREATE DATABASE IF NOT EXISTS littlelemon CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Crear usuario (opcional, si no usas root)
-- CREATE USER 'littlelemon'@'localhost' IDENTIFIED BY 'password';
-- GRANT ALL PRIVILEGES ON littlelemon.* TO 'littlelemon'@'localhost';
-- FLUSH PRIVILEGES;

-- Usar la base de datos
USE littlelemon;

-- Mostrar información
SELECT 'Base de datos littlelemon creada exitosamente' as status;
