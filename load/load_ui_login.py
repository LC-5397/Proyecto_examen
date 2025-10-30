# 1.- Importar librerías
import sys
from PyQt5 import QtCore, QtGui, QtWidgets, uic
from modelo.logindao import LoginDAO  

# 2.- Clase principal para manejar el login
class Load_ui_login(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ui_login.ui", self)

        # Configuración de ventana
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1.0)

        # Páginas del stackedWidget
        self.page_login = self.findChild(QtWidgets.QWidget, "page_login")
        self.page_error = self.findChild(QtWidgets.QWidget, "page_error")
        self.page_menu = self.findChild(QtWidgets.QWidget, "page_menu")

        # Botones
        self.boton_login.clicked.connect(self.ingresar)
        #Cerrar ventana
        self.boton_salir_login.clicked.connect(lambda: self.close())

        try:
            self.boton_empleados.clicked.connect(self.abrir_empleados)
            self.boton_prodductos.clicked.connect(self.abrir_productos)
            self.boton_cerrar_sesion.clicked.connect(self.cerrar_sesion)
        except Exception as e:
            print("Algunos botones no se encontraron:", e)

        # Botón para volver desde la página de error
        try:
            self.boton_regresar_error.clicked.connect(self.volver_a_login)
        except:
            pass

        self.show()

    # LOGIN

    def ingresar(self):
        usuario = self.usuario_login.text().strip()
        contrasena = self.password_login.text().strip()

        login_dao = LoginDAO()
        valido = login_dao.verificar_usuario(usuario, contrasena)

        if valido:
            print("Login correcto. Abriendo menú...")
            self.stackedWidget.setCurrentWidget(self.page_menu)
        else:
            print("Usuario o contraseña incorrectos.")
            self.stackedWidget.setCurrentWidget(self.page_error)

    # VOLVER AL LOGIN DESDE ERROR

    def volver_a_login(self):
        self.stackedWidget.setCurrentWidget(self.page_login)


    # ABRIR INTERFAZ EMPLEADOS

    def abrir_empleados(self):
        self.close()
        from load.load_ui_empleados import Load_ui_empleados
        self.empleados = Load_ui_empleados()
        self.empleados.show()


    # ABRIR INTERFAZ PRODUCTOS
  
    def abrir_productos(self):
        self.close()
        from load.load_ui_productos import Load_ui_productos
        self.productos = Load_ui_productos()
        self.productos.show()


    # CERRAR SESIÓN
 
    def cerrar_sesion(self):
        print("Cerrando sesión...")
        self.usuario_login.clear()
        self.password_login.clear()
        self.stackedWidget.setCurrentWidget(self.page_login)
