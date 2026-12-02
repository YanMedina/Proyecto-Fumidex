# Importa ejecutar desde el módulo `src.database.operacion`.
from src.database.operacion import ejecutar


# Define la clase `ClienteModel`, que agrupa datos y comportamientos relacionados.
class ClienteModel:
    # Define la función o método `listar` y organiza esta operación.
    def listar(self, busqueda=""):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar("sp_listar_clientes", (busqueda or None,), consulta=True)

    # Define la función o método `crear` y organiza esta operación.
    def crear(self, ruc, razon, direccion=None, telefono=None):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar("sp_crear_cliente", (ruc, razon, direccion, telefono))

    # Define la función o método `actualizar` y organiza esta operación.
    def actualizar(self, id_cliente, ruc, razon, direccion=None, telefono=None):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar("sp_actualizar_cliente", (id_cliente, ruc, razon, direccion, telefono))

    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self, id_cliente):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar("sp_eliminar_cliente", (id_cliente,))
