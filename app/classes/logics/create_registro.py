import os
import streamlit as st
from dotenv import load_dotenv
import psycopg2
from psycopg2 import sql
from classes.logics.game_api import GameAPI

# Cargar las variables de entorno del archivo .env
load_dotenv()

class Create_registro:
    def __init__(self) -> None:
        pass

    def conectar_postgres(self):
        # Conexión a la base de datos PostgreSQL usando variables de entorno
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

    def logic(self) -> None:
        # Pedir datos al usuario
        nombre_juego = st.text_input("Nombre del videojuego")
        horas_jugadas = st.number_input("Horas jugadas", min_value=0)
        plataforma = st.selectbox("Plataforma", ["PlayStation", "Xbox", "Nintendo", "PC", "Otro"])
        porcentaje_progreso = st.slider("Porcentaje de progreso", 0, 100, 0)
        status = st.selectbox("Estado", ["En pausa", "En progreso", "Terminado", "Platino"])

        if st.button("Guardar"):

            # Validación de los datos
            if nombre_juego and horas_jugadas >= 0:

                try:

                    # Obtener ID del usuario logueado
                    usuario_id = st.session_state.user_id

                    # Obtener portada desde API
                    game_api = GameAPI()
                    portada_url = game_api.buscar_portada(nombre_juego)

                    # Conexión a PostgreSQL
                    connection = self.conectar_postgres()

                    cursor = connection.cursor()

                    # Query de inserción en la tabla
                    query = sql.SQL(
                        """
                        INSERT INTO juegos (
                            nombre_juego,
                            horas_jugadas,
                            plataforma,
                            porcentaje_progreso,
                            status,
                            usuario_id,
                            portada_url
                        )
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                        """
                    )

                    # Ejecución de la query con los datos del formulario
                    cursor.execute(
                        query,
                        (
                            nombre_juego,
                            horas_jugadas,
                            plataforma,
                            porcentaje_progreso,
                            status,
                            usuario_id,
                            portada_url
                        )
                    )

                    # Confirmación de la operación
                    connection.commit()

                    st.success("¡Juego registrado exitosamente!")

                except Exception as e:

                    st.error(f"Error al procesar la solicitud: {e}")

                finally:

                    cursor.close()
                    connection.close()

            else:

                st.error("Por favor, completa todos los campos.")