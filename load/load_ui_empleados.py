#1.- Importar librerias
import sys
from PyQt5 import QtCore
from PyQt5.QtCore import QPropertyAnimation
from PyQt5 import QtCore, QtGui, QtWidgets, uic 
from modelo.empleadodao import EmpleadoDAO
#2.- Cargar archivo .ui
class Load_ui_empleados(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        # Cargar archivo .ui
        uic.loadUi("ui/ui_empleados.ui", self)
        self.show()

        self.empleadodao = EmpleadoDAO()

 #3.- Configurar contenedores
        #eliminar barra y de titulo - opacidad
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        #Cerrar ventana
        # Conectar el botón salir (asumiendo que se llama btn_salir)
        self.boton_salir.clicked.connect(self.volver_al_menu)

            
        
        # mover ventana
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        #menu lateral
        self.boton_menu.clicked.connect(self.mover_menu)
        #Fijar ancho columnas
        self.tabla_empleados.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        
        #4.- Conectar botones a funciones
        #Botones para cambiar de página
        self.boton_agregar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_agregar))
        self.boton_buscar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_buscar))
        self.boton_actualizar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_actualizar))
        self.boton_eliminar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_eliminar))
        self.boton_consultar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_consultar))

        
        #Botones para guardar, buscar, actualizar, eliminar y salir
        self.boton_accion_agregar.clicked.connect(self.guardar_empleado)
        self.boton_accion_actualizar.clicked.connect(self.actualizar_empleado)
        self.boton_accion_eliminar.clicked.connect(self.eliminar_empleado)
        self.boton_accion_limpiar.clicked.connect(self.limpiar_formulario)
        self.boton_accion_refrescar.clicked.connect(self.llenar_tabla)
        
        self.boton_buscar_actualizar.clicked.connect(self.buscar_actualizar)
        self.boton_buscar_eliminar.clicked.connect(self.buscar_eliminar)
        self.boton_buscar_buscar.clicked.connect(self.buscar_buscar)
    def volver_al_menu(self):
        self.close()
        # Importar la clase correcta
        from load.load_ui_login import Load_ui_login
        
        # Crear nueva instancia del login
        self.login_dialog = Load_ui_login()
        self.login_dialog.show()
        self.login_dialog.stackedWidget.setCurrentWidget(self.login_dialog.page_menu)
#5.- Operaciones con el modelo de datos 
    def guardar_empleado(self):
        self.empleadodao.empleado.id_empleado= self.id_agregar.text()
        self.empleadodao.empleado.nombre= self.nombre_agregar.text()
        self.empleadodao.empleado.apellido = self.apellido_agregar.text()
        self.empleadodao.empleado.telefono = self.telefono_agregar.text()
        self.empleadodao.empleado.correo= self.correo_agregar.text()
        self.empleadodao.empleado.puesto = self.puesto_agregar.text()
        self.empleadodao.empleado.salario = float(self.salario_agregar.text())

        self.empleadodao.guardarEmpleado()
    
    def actualizar_empleado(self):
        id = self.id_actualizar.text()
        nombre = self.nombre_actualizar.text()
        apellido = self.apellido_actualizar.text()
        telefono = self.telefono_actualizar.text()
        correo = self.correo_actualizar.text()
        puesto = self.puesto_actualizar.text()
        salario = self.salario_actualizar.text()

        # Validaciones básicas
        if not id or not nombre or not apellido or not puesto or not salario:
            print("Todos los campos son obligatorios.")
            return

        try:
            salariof = float(salario)
        except ValueError:
            print("El campo 'salario' debe ser un número válido.")
            return

        # Asignar los valores al objeto empleado
        self.empleadodao.empleado.id_empleado = id
        self.empleadodao.empleado.nombre = nombre
        self.empleadodao.empleado.apellido = apellido
        self.empleadodao.empleado.telefono = telefono
        self.empleadodao.empleado.correo = correo
        self.empleadodao.empleado.puesto = puesto
        self.empleadodao.empleado.salario = salariof

        # Llamar al método de actualización en el DAO
        self.empleadodao.actualizarEmpleado()
        print("Empleado actualizado correctamente.")


    def eliminar_empleado(self):
        id_empleado = self.id_eliminar.text()
        if not id_empleado:
            print("Debe ingresar un ID de empleado para eliminar.")
            return

        self.empleadodao.eliminarEmpleado(id_empleado)
        print("Empleado eliminado correctamente.")

    def limpiar_formulario(self):
        self.id_buscar.clear()
        self.nombre_buscar.clear()
        self.apellido_buscar.clear()
        self.telefono_buscar.clear()
        self.correo_buscar.clear()
        self.puesto_buscar.clear()
        self.salario_buscar.clear()

    def llenar_tabla(self):
        datos = self.empleadodao.listarEmpleados() or []
        self.tabla_empleados.setRowCount(len(datos))

        for fila, item in enumerate(datos):
            for col in range(1, 7):
                self.tabla_empleados.setItem(fila, col-1, QtWidgets.QTableWidgetItem(str(item[col])))



    def buscar_actualizar(self):
        id_empleado = self.id_actualizar.text().strip()
        if not id_empleado:
            print("Debes ingresar el ID del empleado a buscar.")
            return

        try:
            id_empleado_int = int(id_empleado)
        except ValueError:
            print("El ID del empleado debe ser un número entero.")
            return

        empleado = self.empleadodao.buscarEmpleadoPorID(id_empleado_int)

        if empleado:
            self.nombre_actualizar.setText(str(empleado["nombre"]))
            self.apellido_actualizar.setText(str(empleado["apellido"]))
            self.telefono_actualizar.setText(str(empleado["telefono"]))
            self.correo_actualizar.setText(str(empleado["correo"]))
            self.puesto_actualizar.setText(str(empleado["puesto"]))
            self.salario_actualizar.setText(str(empleado["salario"]))
            print("Empleado encontrado correctamente.")
        else:
            print("No se encontró ningún empleado con ese ID.")


    def buscar_eliminar(self):
        id_empleado = self.id_eliminar.text().strip()
        if not id_empleado:
            print("Debes ingresar el ID del empleado a buscar.")
            return

        try:
            id_empleado_int = int(id_empleado)
        except ValueError:
            print("El ID del empleado debe ser un número entero.")
            return

        empleado = self.empleadodao.buscarEmpleadoPorID(id_empleado_int)

        if empleado:
            self.nombre_eliminar.setText(str(empleado["nombre"]))
            self.apellido_eliminar.setText(str(empleado["apellido"]))
            self.telefono_eliminar.setText(str(empleado["telefono"]))
            self.correo_eliminar.setText(str(empleado["correo"]))
            self.puesto_eliminar.setText(str(empleado["puesto"]))
            self.salario_eliminar.setText(str(empleado["salario"]))
            print("Empleado encontrado correctamente.")
        else:
            print("No se encontró ningún empleado con ese ID.")


    def buscar_buscar(self):
        id_empleado = self.id_buscar.text().strip()
        if not id_empleado:
            print("Debes ingresar el ID del empleado a buscar.")
            return

        try:
            id_empleado_int = int(id_empleado)
        except ValueError:
            print("El ID del empleado debe ser un número entero.")
            return

        empleado = self.empleadodao.buscarEmpleadoPorID(id_empleado_int)

        if empleado:
            self.nombre_buscar.setText(str(empleado["nombre"]))
            self.apellido_buscar.setText(str(empleado["apellido"]))
            self.telefono_buscar.setText(str(empleado["telefono"]))
            self.correo_buscar.setText(str(empleado["correo"]))
            self.puesto_buscar.setText(str(empleado["puesto"]))
            self.salario_buscar.setText(str(empleado["salario"]))
            print("Empleado encontrado correctamente.")
        else:
            print("No se encontró ningún empleado con ese ID.")

    def mousePressEvent(self, event):
            self.clickPosition = event.globalPos()
    def mover_ventana(self, event):
        if self.isMaximized() == False:			
            if event.buttons() == QtCore.Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.clickPosition)
                self.clickPosition = event.globalPos()
                event.accept()

        if event.globalPos().y() <=20:
            self.showMaximized()
        else:
            self.showNormal()
           

    #7.- Mover menú
    def mover_menu(self):
        if True:			
            width = self.frame_lateral.width()
            widthb = self.boton_menu.width()
            normal = 0
            if width==0:
                extender = 200
                self.boton_menu.setText("Menú")
            else:
                extender = normal
                self.boton_menu.setText("")
                
            self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacion.start()
            
            self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
        
            self.animacionb.setStartValue(width)
            self.animacionb.setEndValue(extender)
            self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacionb.start()