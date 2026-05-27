import os
import streamlit as st
from dotenv import load_dotenv
import psycopg2
from psycopg2 import sql

# Cargar las variables de entorno del archivo .env
load_dotenv()

class Update_registro:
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
        # Obtener ID del usuario logueado
        usuario_id = st.session_state.user_id

        try:
            # Conexión a PostgreSQL
            connection = self.conectar_postgres()

            cursor = connection.cursor()

            # Obtener juegos del usuario
            query_juegos = sql.SQL(
                """
                SELECT id, nombre_juego
                FROM juegos
                WHERE usuario_id = %s
                ORDER BY nombre_juego
                """
            )

            cursor.execute(query_juegos, (usuario_id,))

            juegos = cursor.fetchall()

            if juegos:
                # Crear diccionario visual
                juegos_dict = {
                    f"{juego[1]}": juego[0]
                    for juego in juegos
                }

                # Selectbox
                juego_seleccionado = st.selectbox(
                    "Selecciona un juego para modificar",
                    list(juegos_dict.keys())
                )

                # Obtener ID real
                id_juego = juegos_dict[juego_seleccionado]

                # Query para obtener el registro por ID y usuario
                query = sql.SQL(
                    """
                    SELECT *
                    FROM juegos
                    WHERE id = %s
                    AND usuario_id = %s
                    """
                )

                cursor.execute(query, (id_juego, usuario_id))

                juego = cursor.fetchone()

                if juego:
                    with st.container(border=True):

                        # Imagen del juego
                        if juego[7]:
                            st.image(
                                juego[7],
                                width=300
                            )

                        st.markdown("### Información del videojuego")

                        # Inputs
                        nombre_juego = st.text_input(
                            "Nombre del videojuego",
                            value=juego[1]
                        )

                        col1, col2 = st.columns(2)

                        with col1:
                            horas_jugadas = st.number_input(
                                "Horas jugadas",
                                min_value=0,
                                value=juego[2]
                            )

                            porcentaje_progreso = st.slider(
                                "Porcentaje de progreso",
                                0,
                                100,
                                value=juego[4]
                            )

                        with col2:
                            plataforma = st.selectbox(
                                "Plataforma",
                                [
                                    "PlayStation",
                                    "Xbox",
                                    "Nintendo",
                                    "PC",
                                    "Otro"
                                ],
                                index=[
                                    "PlayStation",
                                    "Xbox",
                                    "Nintendo",
                                    "PC",
                                    "Otro"
                                ].index(juego[3])
                            )

                            status = st.selectbox(
                                "Estado",
                                [
                                    "En pausa",
                                    "En progreso",
                                    "Terminado",
                                    "Platino"
                                ],
                                index=[
                                    "En pausa",
                                    "En progreso",
                                    "Terminado",
                                    "Platino"
                                ].index(juego[5])
                            )

                        st.markdown("<br>", unsafe_allow_html=True)

                        if st.button(
                            "Guardar cambios",
                            use_container_width=True
                        ):

                            # Query de actualización
                            update_query = sql.SQL(
                                """
                                UPDATE juegos
                                SET nombre_juego = %s,
                                    horas_jugadas = %s,
                                    plataforma = %s,
                                    porcentaje_progreso = %s,
                                    status = %s
                                WHERE id = %s
                                AND usuario_id = %s
                                """
                            )

                            cursor.execute(
                                update_query,
                                (
                                    nombre_juego,
                                    horas_jugadas,
                                    plataforma,
                                    porcentaje_progreso,
                                    status,
                                    id_juego,
                                    usuario_id
                                )
                            )

                            connection.commit()

                            st.success("¡Registro modificado exitosamente!")

            else:
                st.warning("No tienes juegos registrados.")

        except Exception as e:
            st.error(f"Error al modificar el registro: {e}")

        finally:
            cursor.close()
            connection.close()