from src.models.usuario_model import UsuarioModel
from src.exceptions import ValidacionError
class AuthController:
    def __init__(self): self.modelo=UsuarioModel()
    def iniciar_sesion(self,correo,clave):
        if not correo or not clave: raise ValidacionError('Correo y clave obligatorios')
        return self.modelo.autenticar(correo.strip(),clave)
    def registrar_usuario(self,nombre,correo,clave):
        if not nombre or not correo or len(clave)<8: raise ValidacionError('Datos incompletos o clave menor a 8 caracteres')
        return self.modelo.crear_usuario(nombre.strip(),correo.strip(),clave)
    def registrar_empleado(self,id_usuario,tipo,nivel=None,certificacion=None,disponible=True,usuario_sesion=None):
        from src.controllers.permisos import exigir_rol
        exigir_rol(usuario_sesion, 'Administrativo')
        return self.modelo.crear_empleado(id_usuario,tipo,nivel,certificacion,disponible)
    def registrar_empleado_completo(self,nombre,correo,clave,tipo,nivel=None,certificacion=None,usuario_sesion=None):
        from src.controllers.permisos import exigir_rol
        exigir_rol(usuario_sesion, 'Administrativo')
        if not nombre or not correo or len(clave)<8:
            raise ValidacionError('Nombre, correo y clave de al menos 8 caracteres son obligatorios')
        if tipo not in {'Tecnico','Supervisor','Administrativo'}:
            raise ValidacionError('Rol de empleado no valido')
        return self.modelo.crear_empleado_completo(nombre.strip(),correo.strip(),clave,tipo,nivel,certificacion)
