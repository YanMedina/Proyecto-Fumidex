from werkzeug.security import check_password_hash,generate_password_hash
from src.database.operacion import ejecutar
from src.models.entities import UsuarioGeneral,Tecnico,Supervisor,Administrativo

class UsuarioModel:
    def _crear_entidad(self,fila):
        id_empleado=fila.get('id_empleado'); tipo=fila.get('tipo_empleado')
        if id_empleado is None or tipo is None: return UsuarioGeneral(fila['id_usuario'],fila['nombre_completo'],fila['correo'],fila['clave_acceso'])
        clase={'Tecnico':Tecnico,'Supervisor':Supervisor,'Administrativo':Administrativo}.get(tipo)
        if clase is None: raise ValueError('Tipo de empleado no valido')
        return clase(fila['id_usuario'],fila['nombre_completo'],fila['correo'],fila['clave_acceso'],id_empleado,tipo,fila.get('nivel_prioridad'),fila.get('certificacion_sanitaria'),fila.get('esta_disponible',True))
    def autenticar(self,correo,clave):
        filas=ejecutar('sp_buscar_usuario',(correo,),consulta=True)
        if not filas: return None
        try: valido=check_password_hash(filas[0]['clave_acceso'],clave)
        except (ValueError,TypeError): valido=False
        return self._crear_entidad(filas[0]) if valido else None
    def crear_usuario(self,nombre,correo,clave): return ejecutar('sp_crear_usuario',(nombre,correo,generate_password_hash(clave,method='pbkdf2:sha256')))
    def crear_empleado(self,id_usuario,tipo,nivel=None,certificacion=None,disponible=True): return ejecutar('sp_crear_empleado',(id_usuario,tipo,nivel,certificacion,disponible))
    def crear_empleado_completo(self,nombre,correo,clave,tipo,nivel=None,certificacion=None):
        hash_clave=generate_password_hash(clave,method='pbkdf2:sha256')
        return ejecutar('sp_crear_usuario_empleado',(nombre,correo,hash_clave,tipo,nivel,certificacion))
