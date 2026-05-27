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

class App:

    def show_page(self):

        obj_navigation = Navigation()
        obj_navigation.render_menu()

    def login_screen(self):

        st.title("MyGames")

        username = st.text_input("Nombre de usuario")
        password = st.text_input("Contraseña", type="password")

        if st.button("Iniciar sesión"):

            # Verifica que el nombre de usuario y la contraseña no estén vacíos
            if username and password:

                # Crear un objeto Login pasando los parámetros de usuario y contraseña
                obj_login = Login(username, password)

                # Llamar al método verificar_login para validar las credenciales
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

        st.markdown("---")

        col1, col2 = st.columns([3,1])

        with col1:

            st.write("¿No tienes una cuenta?")

        # Botón para el registro de usuario
        with col2:

            if st.button("Registrarse"):

                st.session_state.show_register = True
                st.rerun()

    # Pantalla del registro de usuario
    def register_screen(self):

        st.title("Registro")

        new_username = st.text_input("Nuevo usuario")
        new_password = st.text_input("Nueva contraseña", type="password")
        confirm_password = st.text_input("Confirmar contraseña", type="password")

        if st.button("Crear cuenta"):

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

        if st.button("Volver"):

            st.session_state.show_register = False

            st.rerun()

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