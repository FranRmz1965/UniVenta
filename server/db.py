import MySQLdb
from MySQLdb.cursors import DictCursor

# --- CONFIGURACIÓN DE CONEXIÓN ---
def obtener_conexion():
    return MySQLdb.connect(
        host='localhost',
        user='root',              # ← cambia si tu usuario es diferente
        passwd='Cricet18',   # ← pon tu contraseña de MySQL
        db='usuarios_db',         # ← pon el nombre de tu base de datos
        cursorclass=DictCursor
    )

# --- CREAR TABLA SI NO EXISTE ---
def crear_tabla_usuarios():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            apellido VARCHAR(100),
            email VARCHAR(100) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL
        );
    ''')
    conexion.commit()
    cursor.close()
    conexion.close()

# --- AGREGAR USUARIO ---
def agregar_usuario(nombre, apellido, email, password_hash):
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute('INSERT INTO usuarios (nombre, apellido, email, password) VALUES (%s, %s, %s, %s)',
                       (nombre, apellido, email, password_hash))
        conexion.commit()
        user_id = cursor.lastrowid
        cursor.close()
        conexion.close()
        return user_id
    except MySQLdb.IntegrityError:
        # El email ya existe
        return None

# --- OBTENER USUARIO POR EMAIL ---
def obtener_usuario_por_email(email):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM usuarios WHERE email = %s', (email,))
    usuario = cursor.fetchone()
    cursor.close()
    conexion.close()
    return usuario

# --- OBTENER USUARIO POR ID ---
def obtener_usuario_por_id(user_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM usuarios WHERE id = %s', (user_id,))
    usuario = cursor.fetchone()
    cursor.close()
    conexion.close()
    return usuario
