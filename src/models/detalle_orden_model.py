# Importa ejecutar desde el módulo `src.database.operacion`.
from src.database.operacion import ejecutar
# Define la clase `DetalleOrdenModel`, que agrupa datos y comportamientos relacionados.
class DetalleOrdenModel:
    # Define la función o método `agregar` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def agregar(self,numero,id_servicio,cantidad,precio): return ejecutar('sp_agregar_detalle',(numero,id_servicio,cantidad,precio))
    # Define la función o método `eliminar` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def eliminar(self,id_detalle): return ejecutar('sp_eliminar_detalle',(id_detalle,))
    # Define la función o método `confirmar_conformidad` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def confirmar_conformidad(self,numero): return ejecutar('sp_confirmar_conformidad',(numero,))
