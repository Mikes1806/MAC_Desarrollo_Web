import os
import streamlit as st
from dotenv import load_dotenv
import psycopg2
from psycopg2 import sql

# Cargar las variables de entorno del archivo .env
load_dotenv()

class Read_registro:
    def __init__(self) -> None:
        pass

    def conectar_postgres(self):
        # Conexión a PostgreSQL usando variables de entorno
        try:

            conn = psycopg2.connect(
                dbname=os.getenv("POSTGRES_DB"),
                user=os.getenv("POSTGRES_USER"),
                password=os.getenv("POSTGRES_PASSWORD"),
                host=os.getenv("POSTGRES_HOST"),
                port=os.getenv("POSTGRES_PORT")
            )

            return conn

        except Exception as e:

            raise Exception(f"Error al conectar a PostgreSQL: {e}")
    
    def logic(self):

        try:

            # Obtener ID del usuario logueado
            usuario_id = st.session_state.user_id

            # Conexión a PostgreSQL
            connection = self.conectar_postgres()

            cursor = connection.cursor()

            # Query para obtener los registros del usuario
            query = sql.SQL(
                """
                SELECT *
                FROM juegos
                WHERE usuario_id = %s
                ORDER BY id DESC
                """
            )

            cursor.execute(query, (usuario_id,))

            # Obtener resultados
            resultados = cursor.fetchall()

            if resultados:

                # Recorre todos los juegos registrados
                for row in resultados:

                    # Crear contenedor visual tipo card
                    with st.container(border=True):

                        # Mostrar imagen si existe
                        if row[7]:

                            st.image(row[7], width=400)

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

        except Exception as e:

            st.error(f"Error al recuperar registros: {e}")

        finally:

            cursor.close()
            connection.close()