from flask import Flask
import mysql.connector
import time

app = Flask(__name__)

def conectar_mysql():
    while True:
        try:
            conn = mysql.connector.connect(
                host="mysql",
                user="root",
                password="rootpassword",
                database="prueba"
            )
            return conn
        except Exception as e:
            print(f"MySQL no está listo, reintentando... ({e})")
            time.sleep(3)

@app.route("/")
def hola_mundo():
    try:
        conn = conectar_mysql()
        cursor = conn.cursor()
        cursor.execute("SELECT 'Conexión exitosa a MySQL!'")
        result = cursor.fetchone()
        return f"Hola Mundo! - {result[0]}"
    except Exception as e:
        return f"Error al conectar a MySQL: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
