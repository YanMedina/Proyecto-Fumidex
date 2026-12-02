# Importa Usuario desde el módulo `usuario`.
from .usuario import Usuario

# Define la clase `Empleado`, que agrupa datos y comportamientos relacionados.
class Empleado(Usuario):
    # Asigna a `TIPOS` el valor calculado en esta instrucción.
    TIPOS={'Tecnico','Supervisor','Administrativo'}
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self,id_usuario,nombre_completo,correo,clave_acceso,id_empleado,tipo_empleado,nivel_prioridad=None,certificacion_sanitaria=None,esta_disponible=True):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(id_usuario,nombre_completo,correo,clave_acceso)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if tipo_empleado not in self.TIPOS: raise ValueError('Tipo de empleado no valido')
        # Asigna a `self._id_empleado` el valor calculado en esta instrucción.
        # Asigna a `self._tipo_empleado` el valor calculado en esta instrucción.
        self._id_empleado=id_empleado; self._tipo_empleado=tipo_empleado
        # Asigna a `self._nivel_prioridad` el valor calculado en esta instrucción.
        # Asigna a `self._certificacion_sanitaria` el valor calculado en esta instrucción.
        # Asigna a `self._esta_disponible` el valor calculado en esta instrucción.
        self._nivel_prioridad=nivel_prioridad; self._certificacion_sanitaria=certificacion_sanitaria; self._esta_disponible=bool(esta_disponible)
    # Define la función o método `id_empleado` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_empleado(self): return self._id_empleado
    # Define la función o método `tipo_empleado` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def tipo_empleado(self): return self._tipo_empleado
    # Define la función o método `nivel_prioridad` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def nivel_prioridad(self): return self._nivel_prioridad
    # Define la función o método `certificacion_sanitaria` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def certificacion_sanitaria(self): return self._certificacion_sanitaria
    # Define la función o método `esta_disponible` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def esta_disponible(self): return self._esta_disponible
    # Define la función o método `obtener_tipo` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def obtener_tipo(self): return self.tipo_empleado

# Define la clase `Tecnico`, que agrupa datos y comportamientos relacionados.
class Tecnico(Empleado):
    # Deja este bloque intencionalmente sin acciones.
    pass
# Define la clase `Supervisor`, que agrupa datos y comportamientos relacionados.
class Supervisor(Empleado):
    # Deja este bloque intencionalmente sin acciones.
    pass
# Define la clase `Administrativo`, que agrupa datos y comportamientos relacionados.
class Administrativo(Empleado):
    # Deja este bloque intencionalmente sin acciones.
    pass
