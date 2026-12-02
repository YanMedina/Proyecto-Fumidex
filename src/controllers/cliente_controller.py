# Importa ClienteModel desde el módulo `src.models.cliente_model`.
from src.models.cliente_model import ClienteModel
# Importa ValidacionError desde el módulo `src.exceptions`.
from src.exceptions import ValidacionError
# Importa exigir_rol desde el módulo `src.controllers.permisos`.
from src.controllers.permisos import exigir_rol


# Define la clase `ClienteController`, que agrupa datos y comportamientos relacionados.
class ClienteController:
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self):
        # Asigna a `self.modelo` el valor calculado en esta instrucción.
        self.modelo = ClienteModel()

    # Define la función o método `listar` y organiza esta operación.
    def listar(self, busqueda="", usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, "Supervisor", "Administrativo")
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.listar((busqueda or "").strip())

    # Define la función o método `registrar` y organiza esta operación.
    def registrar(self, ruc, razon, direccion=None, telefono=None, usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, "Supervisor", "Administrativo")
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not ruc or not razon:
            # Lanza una excepción para informar o propagar el error ocurrido.
            raise ValidacionError("Documento y razón social son obligatorios")
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.crear(ruc, razon, direccion, telefono)

    # Define la función o método `actualizar` y organiza esta operación.
    def actualizar(self, id_cliente, ruc, razon, direccion=None, telefono=None, usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, "Supervisor", "Administrativo")
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not ruc or not razon:
            # Lanza una excepción para informar o propagar el error ocurrido.
            raise ValidacionError("Documento y razón social son obligatorios")
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.actualizar(id_cliente, ruc, razon, direccion, telefono)

    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self, id_cliente, usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, "Supervisor", "Administrativo")
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not id_cliente or int(id_cliente) < 1:
            # Lanza una excepción para informar o propagar el error ocurrido.
            raise ValidacionError("ID de cliente no válido")
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.eliminar(int(id_cliente))
