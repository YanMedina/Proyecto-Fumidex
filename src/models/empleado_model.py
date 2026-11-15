from src.database.operacion import ejecutar


class EmpleadoModel:
    def listar(self, busqueda=""):
        return ejecutar("sp_listar_empleados", (busqueda or None,), consulta=True)

    def actualizar(self, id_empleado, nombre, correo, tipo, nivel=None, certificacion=None, disponible=True):
        return ejecutar("sp_actualizar_empleado", (id_empleado, nombre, correo, tipo, nivel, certificacion, disponible))

    def eliminar(self, id_empleado):
        return ejecutar("sp_eliminar_empleado", (id_empleado,))
