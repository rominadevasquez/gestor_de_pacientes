# base_de_datos.py
# Este archivo se encarga de manejar la base de datos del sistema
# Utiliza SQLite para almacenar usuarios, pacientes y citas médicas

import sqlite3 #Permite trabajar con bases de datos SQLite
from pathlib import Path ## Maneja rutas de archivos de forma segura

RUTA_DB = Path("data.db")

def obtener_conexion(): #Crea y devuelve una conexión a la base de datos.
                         #Permite acceder a las columnas por nombre y activa claves foráneas.
    
    
    # Se conecta la base de datos SQLite
    conn = sqlite3.connect(str(RUTA_DB))
    conn.row_factory = sqlite3.Row ## Permite acceder a los datos usando el nombre de la columna
    conn.execute("PRAGMA foreign_keys = ON;") ## Activacion de  las claves foráneas para mantener las relaciones entre tablas
    return conn

def iniciar_db(): #crea las tablas necesarias del sistema si no existen
   
    conn = obtener_conexion() #conexion a BD
    cur = conn.cursor()

    # Tabla de usuarios donde se almacenaran los datos de acceso al sistema
    cur.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre_usuario TEXT UNIQUE NOT NULL,
        hash_contraseña TEXT NOT NULL,
        sal TEXT NOT NULL
    );
    """)

    # Tabla de pacientes donde almacenarmos informacion relevante de los pacientes
    cur.execute("""
    CREATE TABLE IF NOT EXISTS pacientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        apellido TEXT NOT NULL,
        telefono TEXT,
        email TEXT,
        notas TEXT
    );
    """)

    # Tabla de citas donde almacenaremos las citas medicas de los pacientes
    cur.execute("""
    CREATE TABLE IF NOT EXISTS citas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        paciente_id INTEGER NOT NULL,
        fecha TEXT NOT NULL,
        hora TEXT NOT NULL,
        motivo TEXT,
        doctor TEXT,
        notas TEXT,
        FOREIGN KEY(paciente_id) REFERENCES pacientes(id) ON DELETE CASCADE
    );
    """)

    conn.commit() #guardamos los cambios realizados en la BD
    conn.close()
