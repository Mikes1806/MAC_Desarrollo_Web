import os
import streamlit as st
from dotenv import load_dotenv
import psycopg2
from psycopg2 import sql

# Cargar las variables de entorno del archivo .env
load_dotenv()

class Delete_registro:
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

                # Card principal
                with st.container(border=True):

                    # Selectbox
                    juego_seleccionado = st.selectbox(
                        "Selecciona un juego",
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
                        st.markdown("<br>", unsafe_allow_html=True)
                        # Mostrar portada si existe
                        if juego[7]:

                            st.image(
                                juego[7],
                                width=350
                            )

                        # Información del juego
                        st.subheader(f"{juego[1]}")

                        col1, col2 = st.columns(2)

                        with col1:
                            st.write(f"Plataforma: {juego[3]}")
                            st.write(f"Horas jugadas: {juego[2]}")

                        with col2:
                            st.write(f"Estado: {juego[5]}")
                            st.write(f"Progreso: {juego[4]}%")

                        st.markdown("<br>", unsafe_allow_html=True)

                        st.warning(
                            "Esta acción no se puede deshacer."
                        )

                        # Botón eliminar
                        if st.button(
                            "Eliminar videojuego",
                            use_container_width=True
                        ):

                            with st.spinner(
                                "Eliminando videojuego..."
                            ):

                                # Query de eliminación
                                delete_query = sql.SQL(
                                    """
                                    DELETE FROM juegos
                                    WHERE id = %s
                                    AND usuario_id = %s
                                    """
                                )

                                cursor.execute(
                                    delete_query,
                                    (
                                        id_juego,
                                        usuario_id
                                    )
                                )

                                connection.commit()

                            st.success(
                                "¡Videojuego eliminado exitosamente!"
                            )
                            st.rerun()

            else:
                st.warning(
                    "No tienes videojuegos registrados."
                )

        except Exception as e:
            st.error(f"Error al eliminar el registro: {e}")

        finally:
            cursor.close()
            connection.close()