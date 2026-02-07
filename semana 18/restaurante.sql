CREATE DATABASE restaurante;
USE restaurante;

CREATE TABLE categoria (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    encargado VARCHAR(100)
);

CREATE TABLE plato (
    id_plato INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    dificultad VARCHAR(50),
    foto VARCHAR(255),
    precio DECIMAL(10,2) NOT NULL,
    id_categoria INT,
    FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria)
);

CREATE TABLE ingrediente (
    id_ingrediente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    cantidad_stock DECIMAL(10,2),
    unidad_medida VARCHAR(50)
);

CREATE TABLE receta (
    id_receta INT AUTO_INCREMENT PRIMARY KEY,
    id_plato INT,
    id_ingrediente INT,
    cantidad_necesaria DECIMAL(10,2),
    unidad_medida VARCHAR(50),
    FOREIGN KEY (id_plato) REFERENCES plato(id_plato),
    FOREIGN KEY (id_ingrediente) REFERENCES ingrediente(id_ingrediente)
);
