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

        # Pedir el ID del juego a eliminar
        id_juego = st.number_input("ID del juego a eliminar", min_value=1)
        
        if id_juego:

            try:

                # Conexión a PostgreSQL
                connection = self.conectar_postgres()

                cursor = connection.cursor()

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

                    # Mostrar los detalles del juego antes de eliminarlo
                    st.write(f"**Nombre del juego:** {juego[1]}")
                    st.write(f"**Horas jugadas:** {juego[2]}")
                    st.write(f"**Plataforma:** {juego[3]}")
                    st.write(f"**Progreso:** {juego[4]}%")
                    st.write(f"**Estado:** {juego[5]}")

                    if st.button("Eliminar"):

                        # Query de eliminación
                        delete_query = sql.SQL(
                            """
                            DELETE FROM juegos
                            WHERE id = %s
                            AND usuario_id = %s
                            """
                        )

                        cursor.execute(delete_query, (id_juego, usuario_id))

                        connection.commit()

                        st.success(f"¡Registro con ID {id_juego} eliminado exitosamente!")

                else:

                    st.warning(f"No se encontró un juego con ID {id_juego}")

            except Exception as e:

                st.error(f"Error al eliminar el registro: {e}")

            finally:

                cursor.close()
                connection.close()