from src.database.operacion import ejecutar
class DetalleOrdenModel:
    def agregar(self,numero,id_servicio,cantidad,precio): return ejecutar('sp_agregar_detalle',(numero,id_servicio,cantidad,precio))
    def eliminar(self,id_detalle): return ejecutar('sp_eliminar_detalle',(id_detalle,))
    def confirmar_conformidad(self,numero): return ejecutar('sp_confirmar_conformidad',(numero,))
