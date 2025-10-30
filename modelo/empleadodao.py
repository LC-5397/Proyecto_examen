from modelo.empleados import Empleados
from modelo.conexionbd import ConexionBD

class EmpleadoDAO:
    def __init__(self):
        self.empleado = Empleados()

    def listarEmpleados(self):
        bd = ConexionBD()
        bd.establecerConexionBD()
        if not bd.conexion:
            print("No se pudo conectar a la base de datos.")
            return []

        cursor = bd.conexion.cursor()
        cursor.execute('exec [dbo].[sp_listar_empleados]')
        filas = cursor.fetchall()
        bd.cerrarConexionBD()
        return filas

 
    def guardarEmpleado(self):
        basedatos= ConexionBD()
        basedatos.establecerConexionBD()
        sp = 'exec [dbo].[sp_insertar_empleados] @nombre=?,@apellido=?, @telefono=?, @correo=?, @puesto=?, @salario=?'
        param = (
            self.empleado.nombre,
            self.empleado.apellido,
            self.empleado.telefono,
            self.empleado.correo,
            self.empleado.puesto,
            self.empleado.salario
        )
        cursor = basedatos.conexion.cursor()
        cursor.execute(sp, param)     
        cursor.commit()
        basedatos.cerrarConexionBD()

    def actualizarEmpleado(self):
        basedatos= ConexionBD()
        basedatos.establecerConexionBD()
        #hacemos la conexion

        sp = 'exec [dbo].[sp_actualizar_empleados] @id_empleado=?,@nombre=?,@apellido=?, @telefono=?, @correo=?, @puesto=?, @salario=?'
        param = (
            self.empleado.id_empleado,
            self.empleado.nombre,
            self.empleado.apellido,
            self.empleado.telefono,
            self.empleado.correo,
            self.empleado.puesto,
            self.empleado.salario
        )
        cursor = basedatos.conexion.cursor()
        cursor.execute(sp, param)     
        cursor.commit()
        
        #cerramos la conexion
        basedatos.cerrarConexionBD()

    def eliminarEmpleado(self,id_empleado):
        bd = ConexionBD()
        bd.establecerConexionBD()
        if not bd.conexion:
            print("No se pudo conectar a la base de datos.")
            return

        try:
            cursor = bd.conexion.cursor()
            cursor.execute("exec [dbo].[sp_eliminar_empleado] @id_empleado = ?", (id_empleado,))
            bd.conexion.commit()
            print(f"Empleado con ID {id_empleado} eliminado correctamente.")
        except Exception as e:
            print("Error al eliminar empleado:", e)
        finally:
            bd.cerrarConexionBD()

    def buscarEmpleadoPorID(self, id_empleado):
            bd = ConexionBD()
            bd.establecerConexionBD()
            if not bd.conexion:
                print("No se pudo conectar a la base de datos.")
                return None

            try:
                cursor = bd.conexion.cursor()
                cursor.execute("exec [dbo].[sp_buscar_empleado] @id_empleado = ?", (id_empleado,))
                fila = cursor.fetchone()
                if fila:
                    # Retorna como diccionario o tu modelo Empleado
                    empleado = {
                        "id_empleado": fila[0],
                        "nombre": fila[1],
                        "apellido": fila[2],
                        "telefono": fila[3],
                        "correo": fila[4],
                        "puesto": fila[5],
                        "salario": fila[6],
                    }
                    return empleado
                return None
            except Exception as e:
                print("Error al buscar empleado:", e)
                return None
            finally:
                bd.cerrarConexionBD()