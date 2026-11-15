from src.models.orden_servicio_model import OrdenServicioModel
from src.exceptions import ValidacionError
from src.controllers.permisos import exigir_rol
class OrdenServicioController:
    def __init__(self): self.modelo=OrdenServicioModel()
    def crear(self,numero,id_cliente,id_supervisor=None,id_tecnico=None,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        if not numero or not id_cliente: raise ValidacionError('Numero y cliente obligatorios')
        return self.modelo.crear(numero,id_cliente,id_supervisor,id_tecnico)
    def asignar_personal(self,numero,id_supervisor=None,id_tecnico=None,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        return self.modelo.asignar_personal(numero,id_supervisor,id_tecnico)
    def programar(self,numero,fecha,hora,horas,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        if not numero or horas<0: raise ValidacionError('Datos de programacion no validos')
        return self.modelo.programar(numero,fecha,hora,horas)
    def cambiar_estado(self,numero,estado,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        return self.modelo.cambiar_estado(numero,estado)
    def listar(self,usuario):
        tipo=usuario.obtener_tipo()
        if tipo == 'Tecnico': return self.modelo.listar_asignadas(usuario.id_empleado)
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        return self.modelo.listar_todas()
