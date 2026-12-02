# Importa ejecutar desde el módulo `src.database.operacion`.
from src.database.operacion import ejecutar
# Define la clase `ServicioModel`, que agrupa datos y comportamientos relacionados.
class ServicioModel:
    # Define la función o método `listar` y organiza esta operación.
    def listar(self,busqueda=''):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar('sp_listar_servicios',(busqueda or None,),consulta=True)
    # Define la función o método `crear` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def crear(self,nombre,tipo,precio,unidad=None): return ejecutar('sp_crear_servicio',(nombre,tipo,precio,unidad))
    # Define la función o método `actualizar` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def actualizar(self,id_servicio,nombre,tipo,precio,unidad=None): return ejecutar('sp_actualizar_servicio',(id_servicio,nombre,tipo,precio,unidad))
    # Define la función o método `eliminar` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def eliminar(self,id_servicio): return ejecutar('sp_eliminar_servicio',(id_servicio,))

    # Define la función o método `servicios_por_cliente` y organiza esta operación.
    def servicios_por_cliente(self, id_cliente):
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar('sp_servicios_por_cliente', (id_cliente,), consulta=True)
