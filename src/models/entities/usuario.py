# Importa ABC, abstractmethod desde el módulo `abc`.
from abc import ABC, abstractmethod

# Define la clase `Usuario`, que agrupa datos y comportamientos relacionados.
class Usuario(ABC):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, id_usuario, nombre_completo, correo, clave_acceso):
        # Asigna a `self._id_usuario` el valor calculado en esta instrucción.
        # Asigna a `self._nombre_completo` el valor calculado en esta instrucción.
        self._id_usuario=id_usuario; self._nombre_completo=nombre_completo
        # Asigna a `self._correo` el valor calculado en esta instrucción.
        # Asigna a `self._clave_acceso` el valor calculado en esta instrucción.
        self._correo=correo; self._clave_acceso=clave_acceso
    # Define la función o método `id_usuario` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_usuario(self): return self._id_usuario
    # Define la función o método `nombre_completo` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def nombre_completo(self): return self._nombre_completo
    # Define la función o método `correo` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def correo(self): return self._correo
    # Define la función o método `clave_acceso` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def clave_acceso(self): return self._clave_acceso
    # Define la función o método `obtener_tipo` y organiza esta operación.
    @abstractmethod
    # Lanza una excepción para informar o propagar el error ocurrido.
    def obtener_tipo(self): raise NotImplementedError

# Define la clase `UsuarioGeneral`, que agrupa datos y comportamientos relacionados.
class UsuarioGeneral(Usuario):
    # Define la función o método `obtener_tipo` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def obtener_tipo(self): return 'Usuario'
