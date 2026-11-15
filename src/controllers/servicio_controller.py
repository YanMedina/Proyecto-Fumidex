from src.models.servicio_model import ServicioModel
from src.exceptions import ValidacionError
from src.controllers.permisos import exigir_rol
import unicodedata


def _normalizar_tipo(tipo):
    texto = unicodedata.normalize('NFD', str(tipo or '').strip().casefold())
    texto = ''.join(caracter for caracter in texto if unicodedata.category(caracter) != 'Mn')
    equivalencias = {
        'fumigacion': 'Fumigacion',
        'limpieza': 'Limpieza',
        'mantenimiento': 'Mantenimiento',
        'otros': 'Otros',
    }
    return equivalencias.get(texto)


class ServicioController:
    def __init__(self): self.modelo=ServicioModel()
    def listar(self,busqueda='',usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        return self.modelo.listar(busqueda.strip())
    def registrar(self,nombre,tipo,precio,unidad=None,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        tipo_normalizado = _normalizar_tipo(tipo)
        if not nombre or tipo_normalizado is None or precio<0: raise ValidacionError('Datos de servicio no validos')
        return self.modelo.crear(nombre,tipo_normalizado,precio,unidad)
    def actualizar(self,id_servicio,nombre,tipo,precio,unidad=None,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        tipo_normalizado = _normalizar_tipo(tipo)
        if not nombre or tipo_normalizado is None or precio<0: raise ValidacionError('Datos de servicio no validos')
        return self.modelo.actualizar(id_servicio,nombre,tipo_normalizado,precio,unidad)
    def eliminar(self,id_servicio,usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        if not id_servicio or int(id_servicio)<1: raise ValidacionError('ID de servicio no valido')
        return self.modelo.eliminar(int(id_servicio))

    def servicios_por_cliente(self, id_cliente, usuario=None):
        exigir_rol(usuario, 'Supervisor', 'Administrativo')
        if not id_cliente or int(id_cliente) < 1:
            raise ValidacionError('Selecciona un cliente valido')
        return self.modelo.servicios_por_cliente(int(id_cliente))
