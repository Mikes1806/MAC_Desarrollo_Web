import streamlit as st
from streamlit_option_menu import option_menu
from ..logics.welcome import Welcome
from ..logics.create_registro import Create_registro
from ..logics.read_registro import Read_registro
from ..logics.update_registro import Update_registro
from ..logics.delete_registro import Delete_registro

class Navigation:
    def __init__(self) -> None:
        self._init_title = "Bienvenido a MyGames"

        self._menu_handlers = {
            "Inicio": self._handle_Inicio,
            "Mis Juegos": self._handle_Leer_registro,
            "Agregar Juego": self._handle_Crear_registro,
            "Modificar Juego": self._handle_Modificar_registro,
            "Eliminar Juego": self._handle_Eliminar_registro,
            "Cerrar sesión": self.logout,
        }

        self._options = list(self._menu_handlers.keys())

    def render_footer(self):
        st.markdown("---")

        st.markdown(
            """
            <div style='text-align: center; color: gray; font-size: 14px;'>
                <b>MyGames © 2026</b><br>
                UNAM | FES Acatlán
            </div>
            """,
            unsafe_allow_html=True
        )

    # Creación del menú lateral de la aplicación
    def render_menu(self) -> None:
        # CSS Sidebar
        st.markdown(
            """
            <style>

            section[data-testid="stSidebar"] {
                background-color: #0f172a;
                border-right: 1px solid #1e293b;
            }

            .sidebar-user {
                background-color: #111827;
                padding: 18px;
                border-radius: 15px;
                border: 1px solid #1e293b;
                margin-bottom: 20px;
                text-align: center;
            }

            .sidebar-user h2 {
                color: white;
                margin-bottom: 5px;
            }

            .sidebar-user p {
                color: #9ca3af;
                font-size: 14px;
                margin: 0;
            }

            </style>
            """,
            unsafe_allow_html=True
        )

        with st.sidebar:
            # Logo/Título
            st.markdown(
                """
                <div style='text-align:center; margin-bottom:25px;'>
                    <h1 style='color:white;'>MyGames</h1>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Usuario logueado
            st.markdown(
                f"""
                <div class='sidebar-user'>
                    <h2>{st.session_state.username}</h2>
                    <p>Jugador activo</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            option = option_menu(
                menu_title="Menú Principal",
                options=self._options,
                icons=[
                    "house-fill",
                    "controller",
                    "file-plus-fill",
                    "pencil-square",
                    "trash-fill",
                    "box-arrow-left",
                ],
                menu_icon="controller",
                default_index=0,
                styles={
                    "container": {
                        "padding": "10px",
                        "background-color": "#0f172a",
                        "border-radius": "12px",
                    },

                    "icon": {
                        "color": "#60a5fa",
                        "font-size": "18px",
                    },

                    "nav-link": {
                        "font-size": "16px",
                        "text-align": "left",
                        "margin": "5px",
                        "padding": "12px",
                        "border-radius": "10px",
                        "--hover-color": "#1e293b",
                        "color": "white",
                    },

                    "nav-link-selected": {
                        "background-color": "#2563eb",
                        "color": "white",
                        "font-weight": "bold",
                    },

                    "menu-title": {
                        "color": "white",
                        "font-size": "20px",
                        "font-weight": "bold",
                    }
                }
            )

        handler = self._menu_handlers.get(option)

        if handler:
            handler()

        # Espaciado
        st.markdown("<br>", unsafe_allow_html=True)

        # Footer
        self.render_footer()

    # Se definen las funciones de cada opción del menú lateral
    def _handle_Inicio(self) -> None:
        st.markdown(
            """
            <h1 style='color:white;'>
                Bienvenido a MyGames
            </h1>
            """,
            unsafe_allow_html=True
        )

        with st.spinner("Cargando inicio..."):
            Welcome().logic()

    def _handle_Leer_registro(self) -> None:
        st.markdown(
            """
            <h1 style='color:white;'>
                Mis Juegos
            </h1>
            """,
            unsafe_allow_html=True
        )

        with st.spinner("Cargando videojuegos..."):
            Read_registro().logic()

    def _handle_Crear_registro(self) -> None:
        st.markdown(
            """
            <h1 style='color:white;'>
                Agregar Juego
            </h1>
            """,
            unsafe_allow_html=True
        )

        with st.spinner("Cargando formulario..."):
            Create_registro().logic()

    def _handle_Modificar_registro(self) -> None:
        st.markdown(
            """
            <h1 style='color:white;'>
                Modificar Juego
            </h1>
            """,
            unsafe_allow_html=True
        )

        with st.spinner("Cargando videojuego..."):
            Update_registro().logic()

    def _handle_Eliminar_registro(self) -> None:
        st.markdown(
            """
            <h1 style='color:white;'>
                Eliminar Juego
            </h1>
            """,
            unsafe_allow_html=True
        )

        with st.spinner("Cargando videojuego..."):
            Delete_registro().logic()

    def logout(self) -> None:

        st.session_state.clear()
        st.rerun()