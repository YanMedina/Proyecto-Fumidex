# Importa OrdenServicioModel desde el módulo `src.models.orden_servicio_model`.
from src.models.orden_servicio_model import OrdenServicioModel
# Importa ValidacionError desde el módulo `src.exceptions`.
from src.exceptions import ValidacionError
# Importa exigir_rol desde el módulo `src.controllers.permisos`.
from src.controllers.permisos import exigir_rol
# Define la clase `OrdenServicioController`, que agrupa datos y comportamientos relacionados.
class OrdenServicioController:
    # Define la función o método `__init__` y organiza esta operación.
    # Asigna a `self.modelo` el valor calculado en esta instrucción.
    def __init__(self): self.modelo=OrdenServicioModel()
    # Define la función o método `crear` y organiza esta operación.
    def crear(self,numero,id_cliente,id_supervisor=None,id_tecnico=None,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not numero or not id_cliente: raise ValidacionError('Numero y cliente obligatorios')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.crear(numero,id_cliente,id_supervisor,id_tecnico)
    # Define la función o método `asignar_personal` y organiza esta operación.
    def asignar_personal(self,numero,id_supervisor=None,id_tecnico=None,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.asignar_personal(numero,id_supervisor,id_tecnico)
    # Define la función o método `programar` y organiza esta operación.
    def programar(self,numero,fecha,hora,horas,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not numero or horas<0: raise ValidacionError('Datos de programacion no validos')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.programar(numero,fecha,hora,horas)
    # Define la función o método `cambiar_estado` y organiza esta operación.
    def cambiar_estado(self,numero,estado,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.cambiar_estado(numero,estado)
    # Define la función o método `listar` y organiza esta operación.
    def listar(self,usuario):
        # Asigna a `tipo` el valor calculado en esta instrucción.
        tipo=usuario.obtener_tipo()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Devuelve el resultado de esta función al código que la llamó.
        if tipo == 'Tecnico': return self.modelo.listar_asignadas(usuario.id_empleado)
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.listar_todas()
