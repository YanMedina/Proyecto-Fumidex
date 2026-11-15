from src.database.operacion import ejecutar
class ServicioModel:
    def listar(self,busqueda=''):
        return ejecutar('sp_listar_servicios',(busqueda or None,),consulta=True)
    def crear(self,nombre,tipo,precio,unidad=None): return ejecutar('sp_crear_servicio',(nombre,tipo,precio,unidad))
    def actualizar(self,id_servicio,nombre,tipo,precio,unidad=None): return ejecutar('sp_actualizar_servicio',(id_servicio,nombre,tipo,precio,unidad))
    def eliminar(self,id_servicio): return ejecutar('sp_eliminar_servicio',(id_servicio,))

    def servicios_por_cliente(self, id_cliente):
        return ejecutar('sp_servicios_por_cliente', (id_cliente,), consulta=True)
