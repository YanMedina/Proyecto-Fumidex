from src.models.cliente_model import ClienteModel
from src.exceptions import ValidacionError
from src.controllers.permisos import exigir_rol


class ClienteController:
    def __init__(self):
        self.modelo = ClienteModel()

    def listar(self, busqueda="", usuario=None):
        exigir_rol(usuario, "Supervisor", "Administrativo")
        return self.modelo.listar((busqueda or "").strip())

    def registrar(self, ruc, razon, direccion=None, telefono=None, usuario=None):
        exigir_rol(usuario, "Supervisor", "Administrativo")
        if not ruc or not razon:
            raise ValidacionError("Documento y razón social son obligatorios")
        return self.modelo.crear(ruc, razon, direccion, telefono)

    def actualizar(self, id_cliente, ruc, razon, direccion=None, telefono=None, usuario=None):
        exigir_rol(usuario, "Supervisor", "Administrativo")
        if not ruc or not razon:
            raise ValidacionError("Documento y razón social son obligatorios")
        return self.modelo.actualizar(id_cliente, ruc, razon, direccion, telefono)

    def eliminar(self, id_cliente, usuario=None):
        exigir_rol(usuario, "Supervisor", "Administrativo")
        if not id_cliente or int(id_cliente) < 1:
            raise ValidacionError("ID de cliente no válido")
        return self.modelo.eliminar(int(id_cliente))
