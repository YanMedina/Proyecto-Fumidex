from src.database.operacion import ejecutar
class OrdenServicioModel:
    def crear(self,numero,id_cliente,id_supervisor=None,id_tecnico=None): return ejecutar('sp_crear_orden',(numero,id_cliente,id_supervisor,id_tecnico))
    def asignar_personal(self,numero,id_supervisor=None,id_tecnico=None): return ejecutar('sp_asignar_personal_orden',(numero,id_supervisor,id_tecnico))
    def programar(self,numero,fecha,hora,horas): return ejecutar('sp_programar_orden',(numero,fecha,hora,horas))
    def cambiar_estado(self,numero,estado): return ejecutar('sp_cambiar_estado_orden',(numero,estado))
    def listar_todas(self): return ejecutar('sp_listar_ordenes',(),consulta=True)
    def listar_asignadas(self,id_empleado): return ejecutar('sp_listar_ordenes_tecnico',(id_empleado,),consulta=True)
