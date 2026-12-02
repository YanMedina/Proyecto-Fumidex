# Importa exigir_rol desde el módulo `src.controllers.permisos`.
from src.controllers.permisos import exigir_rol
# Importa ValidacionError desde el módulo `src.exceptions`.
from src.exceptions import ValidacionError
# Importa EmpleadoModel desde el módulo `src.models.empleado_model`.
from src.models.empleado_model import EmpleadoModel


# Define la clase `EmpleadoController`, que agrupa datos y comportamientos relacionados.
class EmpleadoController:
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self):
        # Asigna a `self.modelo` el valor calculado en esta instrucción.
        self.modelo = EmpleadoModel()

    # Define la función o método `listar` y organiza esta operación.
    def listar(self, busqueda="", usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, "Administrativo")
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.listar((busqueda or "").strip())

    # Define la función o método `actualizar` y organiza esta operación.
    def actualizar(self, id_empleado, nombre, correo, tipo, nivel=None, certificacion=None, disponible=True, usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, "Administrativo")
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not id_empleado or int(id_empleado) < 1 or not nombre or not correo:
            # Lanza una excepción para informar o propagar el error ocurrido.
            raise ValidacionError("ID, nombre y correo son obligatorios")
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if tipo not in {"Tecnico", "Supervisor", "Administrativo"}:
            # Lanza una excepción para informar o propagar el error ocurrido.
            raise ValidacionError("Rol de empleado no válido")
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.actualizar(int(id_empleado), nombre.strip(), correo.strip(), tipo, nivel, certificacion, disponible)

    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self, id_empleado, usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, "Administrativo")
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not id_empleado or int(id_empleado) < 1:
            # Lanza una excepción para informar o propagar el error ocurrido.
            raise ValidacionError("ID de empleado no válido")
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.eliminar(int(id_empleado))
