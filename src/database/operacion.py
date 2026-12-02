"""DAO común para ejecutar procedimientos almacenados con transacciones seguras."""

from mysql.connector import IntegrityError

from src.database.conexion import obtener_conexion
from src.exceptions import PersistenciaError


def ejecutar(procedimiento, parametros=(), consulta=False):
    conexion = None
    cursor = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)
        cursor.callproc(procedimiento, tuple(parametros or ()))
        filas = []
        for resultado in cursor.stored_results():
            filas.extend(resultado.fetchall())
        if consulta:
            conexion.rollback()
        else:
            conexion.commit()
        return filas
    except IntegrityError as error:
        if conexion and conexion.is_connected():
            conexion.rollback()
        if getattr(error, "errno", None) == 1451:
            raise PersistenciaError(
                "No se puede eliminar el registro porque existen datos relacionados."
            ) from error
        raise
    except Exception:
        if conexion and conexion.is_connected():
            conexion.rollback()
        raise
    finally:
        if cursor:
            cursor.close()
        if conexion and conexion.is_connected():
            conexion.close()