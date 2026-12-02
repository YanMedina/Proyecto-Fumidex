# Importa check_password_hash, generate_password_hash desde el módulo `werkzeug.security`.
import bcrypt
from werkzeug.security import check_password_hash
# Importa ejecutar desde el módulo `src.database.operacion`.
from src.database.operacion import ejecutar
# Importa UsuarioGeneral, Tecnico, Supervisor, Administrativo desde el módulo `src.models.entities`.
from src.models.entities import UsuarioGeneral,Tecnico,Supervisor,Administrativo

# Define la clase `UsuarioModel`, que agrupa datos y comportamientos relacionados.
class UsuarioModel:
    # Define la función o método `_crear_entidad` y organiza esta operación.
    def _crear_entidad(self,fila):
        # Asigna a `id_empleado` el valor calculado en esta instrucción.
        # Asigna a `tipo` el valor calculado en esta instrucción.
        id_empleado=fila.get('id_empleado'); tipo=fila.get('tipo_empleado')
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Devuelve el resultado de esta función al código que la llamó.
        if id_empleado is None or tipo is None: return UsuarioGeneral(fila['id_usuario'],fila['nombre_completo'],fila['correo'],fila['clave_acceso'])
        # Asigna a `clase` el valor calculado en esta instrucción.
        clase={'Tecnico':Tecnico,'Supervisor':Supervisor,'Administrativo':Administrativo}.get(tipo)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if clase is None: raise ValueError('Tipo de empleado no valido')
        # Devuelve el resultado de esta función al código que la llamó.
        return clase(fila['id_usuario'],fila['nombre_completo'],fila['correo'],fila['clave_acceso'],id_empleado,tipo,fila.get('nivel_prioridad'),fila.get('certificacion_sanitaria'),fila.get('esta_disponible',True))
    # Define la función o método `autenticar` y organiza esta operación.
    def autenticar(self, correo, clave):
        filas = ejecutar('sp_buscar_usuario', (correo,), consulta=True)
        if not filas:
            return None
        fila = filas[0]
        # El procedimiento debe entregar estado; si falta, se rechaza por seguridad.
        if fila.get('estado') != 'Activo':
            return None

        hash_guardado = fila.get('clave_acceso') or ''
        clave_bytes = clave.encode('utf-8')
        # bcrypt solo procesa hasta 72 bytes; rechazar más evita validar claves truncadas.
        if len(clave_bytes) > 72:
            return None
        hash_bytes = hash_guardado.encode('utf-8')
        if hash_guardado.startswith(('$2a$', '$2b$', '$2y$')):
            try:
                valido = bcrypt.checkpw(clave_bytes, hash_bytes)
            except (ValueError, TypeError):
                valido = False
        else:
            # Compatibilidad temporal: al iniciar sesión se convierte el hash antiguo a bcrypt.
            try:
                valido = check_password_hash(hash_guardado, clave)
            except (ValueError, TypeError):
                valido = False
            if valido:
                nuevo_hash = bcrypt.hashpw(clave_bytes, bcrypt.gensalt()).decode('utf-8')
                ejecutar('sp_actualizar_hash_usuario', (fila['id_usuario'], nuevo_hash))
                fila['clave_acceso'] = nuevo_hash
        return self._crear_entidad(fila) if valido else None
    def crear_usuario(self,nombre,correo,clave): return ejecutar('sp_crear_usuario',(nombre,correo,bcrypt.hashpw(clave.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')))
    # Define la función o método `crear_empleado` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def crear_empleado(self,id_usuario,tipo,nivel=None,certificacion=None,disponible=True): return ejecutar('sp_crear_empleado',(id_usuario,tipo,nivel,certificacion,disponible))
    # Define la función o método `crear_empleado_completo` y organiza esta operación.
    def crear_empleado_completo(self,nombre,correo,clave,tipo,nivel=None,certificacion=None):
        # Asigna a `hash_clave` el valor calculado en esta instrucción.
        hash_clave=bcrypt.hashpw(clave.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        # Devuelve el resultado de esta función al código que la llamó.
        return ejecutar('sp_crear_usuario_empleado',(nombre,correo,hash_clave,tipo,nivel,certificacion))
