import os
import streamlit as st
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Cargar variables de entorno
load_dotenv()

class Welcome:

    def __init__(self) -> None:
        pass

    # Conexión MySQL
    def conectar_mysql(self):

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

    def logic(self) -> None:

        # Obtener usuario logueado
        usuario_id = st.session_state.user_id
        username = st.session_state.username

        # Título principal
        st.title("🎮 MyGames Dashboard")

        # Bienvenida
        st.write(f"Bienvenido, **{username}** 👋")
        st.write("Aquí puedes administrar todos tus videojuegos registrados.")

        st.markdown("---")

        try:

            # Conexión MySQL
            connection = self.conectar_mysql()

            if connection.is_connected():

                cursor = connection.cursor()

                # Total de juegos
                query_total = """
                SELECT COUNT(*)
                FROM juegos
                WHERE usuario_id = %s
                """

                cursor.execute(query_total, (usuario_id,))
                total_juegos = cursor.fetchone()[0]

                # Total de platinos
                query_platinos = """
                SELECT COUNT(*)
                FROM juegos
                WHERE usuario_id = %s
                AND status = 'Platino'
                """

                cursor.execute(query_platinos, (usuario_id,))
                total_platinos = cursor.fetchone()[0]

                # Total horas jugadas
                query_horas = """
                SELECT SUM(horas_jugadas)
                FROM juegos
                WHERE usuario_id = %s
                """

                cursor.execute(query_horas, (usuario_id,))
                total_horas = cursor.fetchone()[0]

                if total_horas is None:
                    total_horas = 0

                # Juegos terminados
                query_terminados = """
                SELECT COUNT(*)
                FROM juegos
                WHERE usuario_id = %s
                AND status = 'Terminado'
                """

                cursor.execute(query_terminados, (usuario_id,))
                total_terminados = cursor.fetchone()[0]

                # Crear columnas para métricas
                col1, col2 = st.columns(2)

                # Primera columna
                with col1:

                    st.metric(
                        label="🎮 Juegos registrados",
                        value=total_juegos
                    )

                    st.metric(
                        label="🏆 Platinos",
                        value=total_platinos
                    )

                # Segunda columna
                with col2:

                    st.metric(
                        label="⏳ Horas jugadas",
                        value=total_horas
                    )

                    st.metric(
                        label="✅ Juegos terminados",
                        value=total_terminados
                    )

                st.markdown("---")

                # Mensaje dinámico
                if total_platinos >= 5:

                    st.success("🔥 Eres un cazador de platinos profesional.")

                elif total_juegos == 0:

                    st.warning("🎮 Aún no has registrado videojuegos.")

                else:

                    st.info("📈 Sigue avanzando en tus videojuegos.")

        except Exception as e:

            st.error(f"Error al cargar dashboard: {e}")

        finally:

            if connection.is_connected():

                cursor.close()
                connection.close()