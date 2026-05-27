import os
import streamlit as st
from dotenv import load_dotenv
import psycopg2
from psycopg2 import sql

# Cargar variables de entorno
load_dotenv()

class Welcome:
    def __init__(self) -> None:
        pass

    # Conexión PostgreSQL
    def conectar_postgres(self):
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
        # Obtener usuario logueado
        usuario_id = st.session_state.user_id
        username = st.session_state.username

        try:
            # Conexión PostgreSQL
            connection = self.conectar_postgres()

            cursor = connection.cursor()

            # Total de juegos
            query_total = sql.SQL(
                """
                SELECT COUNT(*)
                FROM juegos
                WHERE usuario_id = %s
                """
            )

            cursor.execute(query_total, (usuario_id,))
            total_juegos = cursor.fetchone()[0]

            # Total de platinos
            query_platinos = sql.SQL(
                """
                SELECT COUNT(*)
                FROM juegos
                WHERE usuario_id = %s
                AND status = 'Platino'
                """
            )

            cursor.execute(query_platinos, (usuario_id,))
            total_platinos = cursor.fetchone()[0]

            # Total horas jugadas
            query_horas = sql.SQL(
                """
                SELECT SUM(horas_jugadas)
                FROM juegos
                WHERE usuario_id = %s
                """
            )

            cursor.execute(query_horas, (usuario_id,))
            total_horas = cursor.fetchone()[0]

            if total_horas is None:
                total_horas = 0

            # Juegos terminados
            query_terminados = sql.SQL(
                """
                SELECT COUNT(*)
                FROM juegos
                WHERE usuario_id = %s
                AND status = 'Terminado'
                """
            )

            cursor.execute(query_terminados, (usuario_id,))
            total_terminados = cursor.fetchone()[0]

            # MÉTRICAS VISUALES
            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    label="Juegos registrados",
                    value=total_juegos
                )

                st.metric(
                    label="Platinos",
                    value=total_platinos
                )

            with col2:
                st.metric(
                    label="Horas jugadas",
                    value=total_horas
                )

                st.metric(
                    label="Juegos terminados",
                    value=total_terminados
                )

            # MENSAJE DINÁMICO
            if total_platinos >= 5:
                st.success(
                    "Eres un cazador de platinos profesional."
                )

            elif total_juegos == 0:
                st.warning(
                    "Aún no has registrado videojuegos."
                )

            elif total_horas >= 100:
                st.info(
                    "Ya llevas más de 100 horas jugadas."
                )

            else:
                st.info(
                    "Sigue avanzando en tus videojuegos."
                )

        except Exception as e:
            st.error(f"Error al cargar dashboard: {e}")

        finally:
            cursor.close()
            connection.close()