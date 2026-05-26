import os
import streamlit as st
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Cargar las variables de entorno del archivo .env
load_dotenv()

class Read_registro:
    def __init__(self) -> None:
        pass

    def conectar_mysql(self):
        # Conexión a la base de datos MySQL usando variables de entorno
        try:
            conn = mysql.connector.connect(
                host=os.getenv("MYSQL_HOST"),
                user=os.getenv("MYSQL_USER"),
                password=os.getenv("MYSQL_PASSWORD"),
                database=os.getenv("MYSQL_DB")
            )
            return conn
        except Error as e:
            raise Exception(f"Error al conectar a MySQL: {e}")
    
    def logic(self):
        try:
            # Obtener ID del usuario logueado
            usuario_id = st.session_state.user_id

            # Conexión a MySQL
            connection = self.conectar_mysql()

            if connection.is_connected():
                cursor = connection.cursor()

                # Query para obtener los registros del usuario
                query = "SELECT * FROM juegos WHERE usuario_id = %s"
                cursor.execute(query, (usuario_id,))

                # Mostrar los registros en un dataframe
                resultados = cursor.fetchall()

                if resultados:

                    # Recorre todos los juegos registrados
                    for row in resultados:

                        # Crear contenedor visual tipo card
                        with st.container(border=True):

                            # Mostrar imagen si existe
                            if row[7]:
                                st.image(row[7], width=200)

                            # Nombre del videojuego
                            st.subheader(f"🎮 {row[1]}")

                            # Información general
                            st.write(f"🎮 Plataforma: {row[3]}")
                            st.write(f"⏳ Horas jugadas: {row[2]}")
                            st.write(f"🏆 Estado: {row[5]}")

                            # Barra de progreso
                            st.write("📈 Progreso completado:")
                            st.progress(row[4] / 100)

                            # Mostrar porcentaje exacto
                            st.caption(f"{row[4]}% completado")

                            # ID del juego
                            st.caption(f"ID del juego: {row[0]}")

                else:
                    st.warning("No hay registros disponibles.")

        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()