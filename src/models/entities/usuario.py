from abc import ABC, abstractmethod

class Usuario(ABC):
    def __init__(self, id_usuario, nombre_completo, correo, clave_acceso):
        self._id_usuario=id_usuario; self._nombre_completo=nombre_completo
        self._correo=correo; self._clave_acceso=clave_acceso
    @property
    def id_usuario(self): return self._id_usuario
    @property
    def nombre_completo(self): return self._nombre_completo
    @property
    def correo(self): return self._correo
    @property
    def clave_acceso(self): return self._clave_acceso
    @abstractmethod
    def obtener_tipo(self): raise NotImplementedError

class UsuarioGeneral(Usuario):
    def obtener_tipo(self): return 'Usuario'
