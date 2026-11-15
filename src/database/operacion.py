from .conexion import obtener_conexion

def ejecutar(procedimiento,parametros=(),consulta=False):
    conexion=obtener_conexion(); cursor=conexion.cursor(dictionary=True); filas=[]
    try:
        cursor.callproc(procedimiento,parametros)
        for resultado in cursor.stored_results(): filas.extend(resultado.fetchall())
        if consulta: conexion.rollback()
        else: conexion.commit()
        return filas
    except Exception:
        conexion.rollback(); raise
    finally:
        cursor.close(); conexion.close()
