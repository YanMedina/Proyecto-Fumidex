# Importa ejecutar desde el módulo `src.database.operacion`.
from src.database.operacion import ejecutar
# Define la clase `OrdenServicioModel`, que agrupa datos y comportamientos relacionados.
class OrdenServicioModel:
    # Define la función o método `crear` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def crear(self,numero,id_cliente,id_supervisor=None,id_tecnico=None): return ejecutar('sp_crear_orden',(numero,id_cliente,id_supervisor,id_tecnico))
    # Define la función o método `asignar_personal` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def asignar_personal(self,numero,id_supervisor=None,id_tecnico=None): return ejecutar('sp_asignar_personal_orden',(numero,id_supervisor,id_tecnico))
    # Define la función o método `programar` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def programar(self,numero,fecha,hora,horas): return ejecutar('sp_programar_orden',(numero,fecha,hora,horas))
    # Define la función o método `cambiar_estado` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def cambiar_estado(self,numero,estado): return ejecutar('sp_cambiar_estado_orden',(numero,estado))
    # Define la función o método `listar_todas` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def listar_todas(self): return ejecutar('sp_listar_ordenes',(),consulta=True)
    # Define la función o método `listar_asignadas` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def listar_asignadas(self,id_empleado): return ejecutar('sp_listar_ordenes_tecnico',(id_empleado,),consulta=True)
