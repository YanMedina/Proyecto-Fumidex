# Importa DetalleOrdenModel desde el módulo `src.models.detalle_orden_model`.
from src.models.detalle_orden_model import DetalleOrdenModel
# Importa ValidacionError desde el módulo `src.exceptions`.
from src.exceptions import ValidacionError
# Importa exigir_rol desde el módulo `src.controllers.permisos`.
from src.controllers.permisos import exigir_rol
# Define la clase `DetalleOrdenController`, que agrupa datos y comportamientos relacionados.
class DetalleOrdenController:
    # Define la función o método `__init__` y organiza esta operación.
    # Asigna a `self.modelo` el valor calculado en esta instrucción.
    def __init__(self): self.modelo=DetalleOrdenModel()
    # Define la función o método `agregar` y organiza esta operación.
    def agregar(self,numero,id_servicio,cantidad,precio,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not numero or cantidad<=0 or precio<0: raise ValidacionError('Cantidad o precio no valido')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.agregar(numero,id_servicio,cantidad,precio)
    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self,id_detalle,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.eliminar(id_detalle)
    # Define la función o método `confirmar_conformidad` y organiza esta operación.
    def confirmar_conformidad(self,numero,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.confirmar_conformidad(numero)
