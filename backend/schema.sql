CREATE DATABASE IF NOT EXISTS gestor_semillas CHARACTER SET utf8mb4;
USE gestor_semillas

CREATE TABLE IF NOT EXISTS lotes (
    id INT unsigned Auto_increment Primary key,
    nombre_cultivo VARCHAR(1000) NOT NULL,
    area_cultivo INT NOT NULL,
    descripcion VARCHAR(1000) NOT NULL,
    cantidad_semillas INT NOT NULL
);