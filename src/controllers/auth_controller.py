# Importa el modelo que consulta y modifica los datos de usuarios en la base de datos.
from src.models.usuario_model import UsuarioModel
# Importa la excepción usada para informar datos de entrada inválidos.
from src.exceptions import ValidacionError

# Agrupa las reglas de autenticación y registro de usuarios y empleados.
class AuthController:
    # Inicializa el controlador con una instancia del modelo de usuarios.
    def __init__(self): self.modelo=UsuarioModel()

    # Valida las credenciales básicas y delega su verificación al modelo.
    def iniciar_sesion(self,correo,clave):
        # Rechaza el intento si falta el correo o la contraseña.
        if not correo or not clave: raise ValidacionError('Correo y clave obligatorios')
        if len(clave.encode('utf-8')) > 72: raise ValidacionError('La clave supera el máximo permitido de 72 bytes')
        # Quita espacios externos del correo antes de autenticar al usuario.
        return self.modelo.autenticar(correo.strip(),clave)

    # Registra una cuenta de usuario después de validar los datos requeridos.
    def registrar_usuario(self,nombre,correo,clave):
        # Exige nombre, correo y una clave de al menos ocho caracteres.
        if not nombre or not correo or len(clave)<8 or len(clave.encode('utf-8'))>72: raise ValidacionError('Datos incompletos o clave entre 8 caracteres y 72 bytes')
        # Limpia espacios externos en nombre y correo y delega el registro.
        return self.modelo.crear_usuario(nombre.strip(),correo.strip(),clave)

    # Registra un empleado asociado a un usuario ya existente.
    def registrar_empleado(self,id_usuario,tipo,nivel=None,certificacion=None,disponible=True,usuario_sesion=None):
        # Importa la regla que comprueba los permisos del usuario conectado.
        from src.controllers.permisos import exigir_rol
        # Restringe esta operación al rol Administrativo.
        exigir_rol(usuario_sesion, 'Administrativo')
        # Envía los datos del empleado al modelo para guardarlos.
        return self.modelo.crear_empleado(id_usuario,tipo,nivel,certificacion,disponible)

    # Crea conjuntamente la cuenta de usuario y su perfil de empleado.
    def registrar_empleado_completo(self,nombre,correo,clave,tipo,nivel=None,certificacion=None,usuario_sesion=None):
        # Importa la regla que comprueba los permisos del usuario conectado.
        from src.controllers.permisos import exigir_rol
        # Permite crear empleados solo a un usuario Administrativo.
        exigir_rol(usuario_sesion, 'Administrativo')
        # Verifica que existan nombre y correo y que la clave tenga longitud mínima.
        if not nombre or not correo or len(clave)<8 or len(clave.encode('utf-8'))>72:
            # Informa que los datos del registro no cumplen los requisitos.
            raise ValidacionError('Nombre, correo y clave entre 8 caracteres y 72 bytes son obligatorios')
        # Limita el tipo de empleado a los tres roles permitidos por la aplicación.
        if tipo not in {'Tecnico','Supervisor','Administrativo'}:
            # Rechaza los roles que no reconoce el sistema.
            raise ValidacionError('Rol de empleado no valido')
        # Limpia los datos de texto y delega la creación completa al modelo.
        return self.modelo.crear_empleado_completo(nombre.strip(),correo.strip(),clave,tipo,nivel,certificacion)
