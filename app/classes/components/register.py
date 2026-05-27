import os
import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

class Register:
    # Constructor
    def __init__(self, username, password):
        self.username = username
        self.password = password

    # Conexión PostgreSQL
    def conectar_postgres(self):
        conn = psycopg2.connect(
            dbname=os.getenv("POSTGRES_DB"),
            user=os.getenv("POSTGRES_USER"),
            password=os.getenv("POSTGRES_PASSWORD"),
            host=os.getenv("POSTGRES_HOST"),
            port=os.getenv("POSTGRES_PORT")
        )
        return conn

    # Verificar si el usuario ya existe
    def usuario_existe(self):

        conn = self.conectar_postgres()
        cursor = conn.cursor()

        query = sql.SQL(
            "SELECT id FROM usuarios WHERE username = %s"
        )

        cursor.execute(query, (self.username,))

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        return user is not None

    # Registrar nuevo usuario
    def register_user(self):

        # Verificar existencia
        if self.usuario_existe():
            return False

        conn = self.conectar_postgres()
        cursor = conn.cursor()

        query = sql.SQL(
            """
            INSERT INTO usuarios (username, password)
            VALUES (%s, %s)
            """
        )

        cursor.execute(query, (self.username, self.password))

        conn.commit()

        cursor.close()
        conn.close()

        return True