# Importa ServicioModel desde el módulo `src.models.servicio_model`.
from src.models.servicio_model import ServicioModel
# Importa ValidacionError desde el módulo `src.exceptions`.
from src.exceptions import ValidacionError
# Importa exigir_rol desde el módulo `src.controllers.permisos`.
from src.controllers.permisos import exigir_rol
# Importa los módulos unicodedata para usarlos en este archivo.
import unicodedata


# Define la función o método `_normalizar_tipo` y organiza esta operación.
def _normalizar_tipo(tipo):
    # Asigna a `texto` el valor calculado en esta instrucción.
    texto = unicodedata.normalize('NFD', str(tipo or '').strip().casefold())
    # Asigna a `texto` el valor calculado en esta instrucción.
    texto = ''.join(caracter for caracter in texto if unicodedata.category(caracter) != 'Mn')
    # Asigna a `equivalencias` el valor calculado en esta instrucción.
    equivalencias = {
        'fumigacion': 'Fumigacion',
        'limpieza': 'Limpieza',
        'mantenimiento': 'Mantenimiento',
        'otros': 'Otros',
    }
    # Devuelve el resultado de esta función al código que la llamó.
    return equivalencias.get(texto)


# Define la clase `ServicioController`, que agrupa datos y comportamientos relacionados.
class ServicioController:
    # Define la función o método `__init__` y organiza esta operación.
    # Asigna a `self.modelo` el valor calculado en esta instrucción.
    def __init__(self): self.modelo=ServicioModel()
    # Define la función o método `listar` y organiza esta operación.
    def listar(self,busqueda='',usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.listar(busqueda.strip())
    # Define la función o método `registrar` y organiza esta operación.
    def registrar(self,nombre,tipo,precio,unidad=None,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Asigna a `tipo_normalizado` el valor calculado en esta instrucción.
        tipo_normalizado = _normalizar_tipo(tipo)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not nombre or tipo_normalizado is None or precio<0: raise ValidacionError('Datos de servicio no validos')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.crear(nombre,tipo_normalizado,precio,unidad)
    # Define la función o método `actualizar` y organiza esta operación.
    def actualizar(self,id_servicio,nombre,tipo,precio,unidad=None,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Asigna a `tipo_normalizado` el valor calculado en esta instrucción.
        tipo_normalizado = _normalizar_tipo(tipo)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not nombre or tipo_normalizado is None or precio<0: raise ValidacionError('Datos de servicio no validos')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.actualizar(id_servicio,nombre,tipo_normalizado,precio,unidad)
    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self,id_servicio,usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not id_servicio or int(id_servicio)<1: raise ValidacionError('ID de servicio no valido')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.eliminar(int(id_servicio))

    # Define la función o método `servicios_por_cliente` y organiza esta operación.
    def servicios_por_cliente(self, id_cliente, usuario=None):
        # Llama a `exigir_rol` para realizar esta acción.
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not id_cliente or int(id_cliente) < 1:
            # Lanza una excepción para informar o propagar el error ocurrido.
            raise ValidacionError('Selecciona un cliente valido')
        # Devuelve el resultado de esta función al código que la llamó.
        return self.modelo.servicios_por_cliente(int(id_cliente))
