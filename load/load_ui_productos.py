#1.- Importar librerias
import sys
from PyQt5 import QtCore
from PyQt5.QtCore import QPropertyAnimation
from PyQt5 import QtCore, QtGui, QtWidgets, uic  
from modelo.productodao import ProductoDAO
#2.- Cargar archivo .ui
class Load_ui_productos(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # Cargar archivo .ui
        uic.loadUi("ui/ui_productos.ui", self)
        self.show()

        self.productodao = ProductoDAO() 
        
        
        #3.- Configurar contenedores
        #eliminar barra y de titulo - opacidad
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        #Cerrar ventana
        self.boton_salir.clicked.connect(self.volver_al_menu)
        
        # mover ventana
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        #menu lateral
        self.boton_menu.clicked.connect(self.mover_menu)
        #Fijar ancho columnas
        self.tabla_productos.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        
        #4.- Conectar botones a funciones
        #Botones para cambiar de página
        self.boton_agregar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_agregar))
        self.boton_buscar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_buscar))
        self.boton_actualizar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_actualizar))
        self.boton_eliminar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_eliminar))
        self.boton_consultar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_consultar))

        
        #Botones para guardar, buscar, actualizar, eliminar y salir
        self.boton_accion_agregar.clicked.connect(self.guardar_producto)
        self.boton_accion_actualizar.clicked.connect(self.actualizar_producto)
        self.boton_accion_eliminar.clicked.connect(self.eliminar_producto)
        self.boton_accion_limpiar.clicked.connect(self.limpiar_formulario)
        self.boton_accion_refrescar.clicked.connect(self.llenar_tabla)
        
        self.boton_buscar_actualizar.clicked.connect(self.buscar_actualizar)
        self.boton_buscar_eliminar.clicked.connect(self.buscar_eliminar)
        self.boton_buscar_buscar.clicked.connect(self.buscar_buscar)

        self.boton_accion_refrescar.clicked.connect(self.llenar_tabla)
        
    
#5.- Operaciones con el modelo de datos 

    def volver_al_menu(self):
        self.close()
        # Importar la clase correcta
        from load.load_ui_login import Load_ui_login
        
        # Crear nueva instancia del login
        self.login_dialog = Load_ui_login()
        self.login_dialog.show()
        self.login_dialog.stackedWidget.setCurrentWidget(self.login_dialog.page_menu)
        
    def guardar_producto(self):
        self.productodao.producto.clave = self.sku_agregar.text()
        self.productodao.producto.descripcion = self.descripcion_agregar.text()
        self.productodao.producto.existencia = int(self.existencia_agregar.text())
        self.productodao.producto.precio = float(self.precio_agregar.text())

        
        self.productodao.guardarProducto()

    def actualizar_producto(self):
        clave = self.sku_actualizar.text()
        descripcion = self.descripcion_actualizar.text()
        existencia= self.existencia_actualizar.text()
        precio= self.precio_actualizar.text()

        if not clave or not descripcion or not existencia or not precio:
            print("Todos los campos son obligatorios.")
            return

        if not existencia.isdigit():
            print("El campo 'existencia' debe ser un número entero.")
            return

        existenciai = int(existencia)
        preciof = float(precio)

        self.productodao.producto.clave = clave
        self.productodao.producto.descripcion = descripcion
        self.productodao.producto.existencia = existenciai
        self.productodao.producto.precio = preciof

        self.productodao.actualizarProducto()
        print("Producto actualizado correctamente.")


    def eliminar_producto(self):
        clave = self.sku_eliminar.text().strip()

        if not clave:
            print("Debes ingresar el SKU del producto a eliminar.")
            return

        self.productodao.producto.clave = clave
        self.productodao.eliminarProducto()

        print("Producto eliminado correctamente.")


    def limpiar_formulario(self):
        self.sku_buscar.clear()
        self.descripcion_buscar.clear()
        self.existencia_buscar.clear()
        self.precio_buscar.clear()


    def llenar_tabla(self):
        datos = self.productodao.listarProductos()
        self.tabla_productos.setRowCount(len(datos))
        fila =0
        for item in datos:
            self.tabla_productos.setItem(fila, 0, QtWidgets.QTableWidgetItem(str(item[1])))
            self.tabla_productos.setItem(fila, 1, QtWidgets.QTableWidgetItem(str(item[2])))
            self.tabla_productos.setItem(fila, 2, QtWidgets.QTableWidgetItem(str(item[3])))
            self.tabla_productos.setItem(fila, 3, QtWidgets.QTableWidgetItem(str(item[4])))
            fila += 1



    def buscar_actualizar(self):
        clave = self.sku_actualizar.text().strip()
        if not clave:
            print("Debes ingresar el SKU del producto a buscar.")
            return
        self.productodao.producto.clave = clave

        producto = self.productodao.buscarProductoPorClave()

        if producto:
            self.descripcion_actualizar.setText(str(producto.descripcion))
            self.existencia_actualizar.setText(str(producto.existencia))
            self.precio_actualizar.setText(str(producto.precio))
            print("Producto encontrado.")
        else:
            print("No se encontró ningún producto con esa clave.")
    
    def buscar_eliminar(self):
        clave = self.sku_eliminar.text().strip()
        if not clave:
            print("Debes ingresar el SKU del producto a buscar.")
            return
        self.productodao.producto.clave = clave

        producto = self.productodao.buscarProductoPorClave()

        if producto:
            self.descripcion_eliminar.setText(str(producto.descripcion))
            self.existencia_eliminar.setText(str(producto.existencia))
            self.precio_eliminar.setText(str(producto.precio))
            print("Producto encontrado.")
        else:
            print("No se encontró ningún producto con esa clave.")
    

    def buscar_buscar(self):
    
        clave = self.sku_buscar.text().strip()
        if not clave:
            print("Debes ingresar el SKU del producto a buscar.")
            return
        self.productodao.producto.clave = clave

        producto = self.productodao.buscarProductoPorClave()

        if producto:
            self.descripcion_buscar.setText(str(producto.descripcion))
            self.existencia_buscar.setText(str(producto.existencia))
            self.precio_buscar.setText(str(producto.precio))
            print("Producto encontrado.")
        else:
            print("No se encontró ningún producto con esa clave.")

    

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