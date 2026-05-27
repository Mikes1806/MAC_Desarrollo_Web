import streamlit as st
from classes.components.login import Login
from classes.components.navigation import Navigation
from classes.components.register import Register

# Configuración global
st.set_page_config(
    page_title="MyGames",
    page_icon="🎮",
    layout="centered"
)

# CSS personalizado
st.markdown(
    """
    <style>
    /* Ocultar menú y footer default de Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Fondo principal */
    .stApp {
        background-color: #050816;
    }

    /* Título principal */
    .main-title {
        text-align: center;
        font-size: 60px;
        font-weight: bold;
        margin-bottom: 10px;
        color: white;
    }

    /* Subtítulo */
    .subtitle {
        text-align: center;
        color: #9ca3af;
        font-size: 18px;
        margin-bottom: 40px;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: gray;
        font-size: 14px;
        margin-top: 50px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

class App:
    def render_footer(self):

        st.markdown("---")

        st.markdown(
            """
            <div class='footer'>
                <b>MyGames © 2026</b><br>
                UNAM | FES Acatlán
            </div>
            """,
            unsafe_allow_html=True
        )

    def show_page(self):
        obj_navigation = Navigation()
        obj_navigation.render_menu()

    def login_screen(self):
        # Título principal
        st.markdown(
            "<div class='main-title'>MyGames</div>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<div class='subtitle'>Tu dashboard personal de videojuegos</div>",
            unsafe_allow_html=True
        )

        # Container visual
        with st.container(border=True):
            username = st.text_input(
                "Nombre de usuario",
                placeholder="Ingresa tu usuario"
            )

            password = st.text_input(
                "Contraseña",
                type="password",
                placeholder="Ingresa tu contraseña"
            )

            if st.button("Iniciar sesión", use_container_width=True):
                # Verifica que el nombre de usuario y la contraseña no estén vacíos
                if username and password:
                    # Crear objeto Login
                    obj_login = Login(username, password)

                    # Validar credenciales
                    user = obj_login.verificar_login()

                    if user:
                        st.session_state["logged_in"] = True
                        st.session_state["user_id"] = user[0]
                        st.session_state["username"] = user[1]

                        st.rerun()

                    else:
                        st.error("Nombre de usuario o contraseña incorrectos.")

                else:
                    st.error("Complete todos los campos.")

        st.markdown("<br>", unsafe_allow_html=True)

        # Registro
        col1, col2 = st.columns([3,1])

        with col1:
            st.write("¿No tienes una cuenta?")

        with col2:
            if st.button("Registrarse", use_container_width=True):
                st.session_state.show_register = True
                st.rerun()

        self.render_footer()

    # Pantalla del registro de usuario
    def register_screen(self):

        # Título
        st.markdown(
            "<div class='main-title'>Registro</div>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<div class='subtitle'>Crea tu cuenta para comenzar</div>",
            unsafe_allow_html=True
        )

        # Container visual
        with st.container(border=True):
            new_username = st.text_input(
                "Nuevo usuario",
                placeholder="Crea un nombre de usuario"
            )

            new_password = st.text_input(
                "Nueva contraseña",
                type="password",
                placeholder="Crea una contraseña"
            )

            confirm_password = st.text_input(
                "Confirmar contraseña",
                type="password",
                placeholder="Confirma tu contraseña"
            )

            if st.button("Crear cuenta", use_container_width=True):
                new_username = new_username.strip()

                if new_username and new_password and confirm_password:
                    if new_password != confirm_password:
                        st.error("Las contraseñas no coinciden.")

                    else:
                        obj_register = Register(
                            new_username,
                            new_password
                        )

                        if obj_register.register_user():
                            st.success("Usuario creado correctamente.")
                            st.session_state.show_register = False
                            st.rerun()

                        else:
                            st.error("El usuario ya existe.")

                else:
                    st.error("Complete todos los campos.")

            st.markdown("<br>", unsafe_allow_html=True)

            if st.button("Volver", use_container_width=True):
                st.session_state.show_register = False
                st.rerun()

        self.render_footer()

    def run(self):
        # Session States
        if "logged_in" not in st.session_state:
            st.session_state.logged_in = False

        if "show_register" not in st.session_state:
            st.session_state.show_register = False

        # App
        if st.session_state.logged_in:
            self.show_page()
            st.stop()

        # Pantalla de Registro
        if st.session_state.show_register:
            self.register_screen()
            st.stop()

        # Pantalla de Login
        self.login_screen()

# RUN APP
app = App()
app.run()