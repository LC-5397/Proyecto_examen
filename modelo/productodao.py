from modelo.producto import Producto
from modelo.conexionbd import ConexionBD

class ProductoDAO:
    def __init__(self):
        self.bd = ConexionBD()
        self.producto= Producto()
        
    def listarProductos(self):
        self.bd.establecerConexionBD()
        cursor = self.bd.conexion.cursor()
        sp = 'exec [dbo].[sp_listar_productos]'   
        cursor.execute(sp)     
        filas= cursor.fetchall()
        self.bd.cerrarConexionBD()

        return filas
    
    def guardarProducto(self):
        basedatos= ConexionBD()
        basedatos.establecerConexionBD()
        #hacemos la conexion
        sp = 'exec [dbo].[sp_insertar_producto] @clave=?,@descripcion=?, @existencia=?, @precio=?'   
        param = (self.producto.clave,self.producto.descripcion,self.producto.existencia,self.producto.precio)
        cursor = basedatos.conexion.cursor()
        cursor.execute(sp, param)     
        cursor.commit()
                
        #cerramos la conexion
        basedatos.cerrarConexionBD()

    def actualizarProducto(self):
        basedatos= ConexionBD()
        basedatos.establecerConexionBD()
        #hacemos la conexion
        sp = 'exec [dbo].[sp_actualizar_producto] @clave=?,@descripcion=?, @existencia=?, @precio=?'   
        param = (self.producto.clave,self.producto.descripcion,self.producto.existencia,self.producto.precio)
        cursor = basedatos.conexion.cursor()
        cursor.execute(sp, param)     
        cursor.commit()
        
        #cerramos la conexion
        basedatos.cerrarConexionBD()
        
        
    def eliminarProducto(self):
        basedatos= ConexionBD()
        basedatos.establecerConexionBD()
        #hacemos la conexion
        sp = 'exec [dbo].[sp_eliminar_producto] @clave=?'   
        param = (self.producto.clave)
        cursor = basedatos.conexion.cursor()
        cursor.execute(sp, param)     
        cursor.commit()
        
        #cerramos la conexion
        basedatos.cerrarConexionBD()
        
    def contarProductos(self):
        basedatos= ConexionBD()
        basedatos.establecerConexionBD()
        #hacemos la conexion
        funcion = "SELECT [dbo].[fn_contar_productos]()"
        cursor = basedatos.conexion.cursor()
        cursor.execute(funcion)
        cantidad = cursor.fetchone()
        print("Cantidad de productos:", cantidad[0])
        cursor.commit()
        #cerramos la conexion
        basedatos.cerrarConexionBD()

    def buscarProductoPorClave(self):
        basedatos = ConexionBD()
        basedatos.establecerConexionBD()

        sp = "EXEC [dbo].[sp_buscar_producto] @clave=?"
        param = (self.producto.clave,)

        cursor = basedatos.conexion.cursor()
        cursor.execute(sp, param)
        fila = cursor.fetchone()

        producto = None
        if fila:
            self.producto.idproducto = fila[0]
            self.producto.clave = fila[1]
            self.producto.descripcion = fila[2]
            self.producto.existencia = fila[3]
            self.producto.precio = fila[4]
            producto = self.producto

        cursor.close()
        basedatos.conexion.close()
        return producto
