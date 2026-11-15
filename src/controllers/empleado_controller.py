from src.controllers.permisos import exigir_rol
from src.exceptions import ValidacionError
from src.models.empleado_model import EmpleadoModel


class EmpleadoController:
    def __init__(self):
        self.modelo = EmpleadoModel()

    def listar(self, busqueda="", usuario=None):
        exigir_rol(usuario, "Administrativo")
        return self.modelo.listar((busqueda or "").strip())

    def actualizar(self, id_empleado, nombre, correo, tipo, nivel=None, certificacion=None, disponible=True, usuario=None):
        exigir_rol(usuario, "Administrativo")
        if not id_empleado or int(id_empleado) < 1 or not nombre or not correo:
            raise ValidacionError("ID, nombre y correo son obligatorios")
        if tipo not in {"Tecnico", "Supervisor", "Administrativo"}:
            raise ValidacionError("Rol de empleado no válido")
        return self.modelo.actualizar(int(id_empleado), nombre.strip(), correo.strip(), tipo, nivel, certificacion, disponible)

    def eliminar(self, id_empleado, usuario=None):
        exigir_rol(usuario, "Administrativo")
        if not id_empleado or int(id_empleado) < 1:
            raise ValidacionError("ID de empleado no válido")
        return self.modelo.eliminar(int(id_empleado))
