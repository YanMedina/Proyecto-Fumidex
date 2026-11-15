from .usuario import Usuario

class Empleado(Usuario):
    TIPOS={'Tecnico','Supervisor','Administrativo'}
    def __init__(self,id_usuario,nombre_completo,correo,clave_acceso,id_empleado,tipo_empleado,nivel_prioridad=None,certificacion_sanitaria=None,esta_disponible=True):
        super().__init__(id_usuario,nombre_completo,correo,clave_acceso)
        if tipo_empleado not in self.TIPOS: raise ValueError('Tipo de empleado no valido')
        self._id_empleado=id_empleado; self._tipo_empleado=tipo_empleado
        self._nivel_prioridad=nivel_prioridad; self._certificacion_sanitaria=certificacion_sanitaria; self._esta_disponible=bool(esta_disponible)
    @property
    def id_empleado(self): return self._id_empleado
    @property
    def tipo_empleado(self): return self._tipo_empleado
    @property
    def nivel_prioridad(self): return self._nivel_prioridad
    @property
    def certificacion_sanitaria(self): return self._certificacion_sanitaria
    @property
    def esta_disponible(self): return self._esta_disponible
    def obtener_tipo(self): return self.tipo_empleado

class Tecnico(Empleado):
    pass
class Supervisor(Empleado):
    pass
class Administrativo(Empleado):
    pass
