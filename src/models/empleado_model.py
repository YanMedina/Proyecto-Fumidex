# Importa ejecutar desde el módulo `src.database.operacion`.
from src.database.operacion import ejecutar


# Define la clase `EmpleadoModel`, que agrupa datos y comportamientos relacionados.
class EmpleadoModel:
    # Define la función o método `listar` y organiza esta operación.
    def listar(self, busqueda=""):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar("sp_listar_empleados", (busqueda or None,), consulta=True)

    # Define la función o método `actualizar` y organiza esta operación.
    def actualizar(self, id_empleado, nombre, correo, tipo, nivel=None, certificacion=None, disponible=True):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar("sp_actualizar_empleado", (id_empleado, nombre, correo, tipo, nivel, certificacion, disponible))

    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self, id_empleado):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar("sp_eliminar_empleado", (id_empleado,))
