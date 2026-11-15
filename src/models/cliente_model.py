from src.database.operacion import ejecutar


class ClienteModel:
    def listar(self, busqueda=""):
        return ejecutar("sp_listar_clientes", (busqueda or None,), consulta=True)

    def crear(self, ruc, razon, direccion=None, telefono=None):
        return ejecutar("sp_crear_cliente", (ruc, razon, direccion, telefono))

    def actualizar(self, id_cliente, ruc, razon, direccion=None, telefono=None):
        return ejecutar("sp_actualizar_cliente", (id_cliente, ruc, razon, direccion, telefono))

    def eliminar(self, id_cliente):
        return ejecutar("sp_eliminar_cliente", (id_cliente,))
