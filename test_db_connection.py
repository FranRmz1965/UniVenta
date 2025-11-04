import MySQLdb

def probar_conexion():
    try:
        conexion = MySQLdb.connect(
            host="localhost",      # ← cambia si tu servidor es distinto
            user="root",           # ← tu usuario MySQL
            passwd="Cricet18",# ← tu contraseña MySQL
            db="usuarios_db"       # ← tu base de datos
        )
        print("✅ Conexión exitosa a MySQL.")
        
        cursor = conexion.cursor()
        cursor.execute("SHOW TABLES;")
        tablas = cursor.fetchall()
        print("📋 Tablas encontradas:", tablas)

        conexion.close()
    except MySQLdb.Error as e:
        print("❌ Error al conectar a MySQL:", e)

if __name__ == "__main__":
    probar_conexion()
