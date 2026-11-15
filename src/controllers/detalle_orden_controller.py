from src.models.detalle_orden_model import DetalleOrdenModel
from src.exceptions import ValidacionError
from src.controllers.permisos import exigir_rol
class DetalleOrdenController:
    def __init__(self): self.modelo=DetalleOrdenModel()
    def agregar(self,numero,id_servicio,cantidad,precio,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        if not numero or cantidad<=0 or precio<0: raise ValidacionError('Cantidad o precio no valido')
        return self.modelo.agregar(numero,id_servicio,cantidad,precio)
    def eliminar(self,id_detalle,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        return self.modelo.eliminar(id_detalle)
    def confirmar_conformidad(self,numero,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        return self.modelo.confirmar_conformidad(numero)
