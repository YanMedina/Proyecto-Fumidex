"""Centraliza la configuración y apertura de conexiones a MySQL."""

import os

import mysql.connector
from mysql.connector import Error


class ConexionBD:
    """Helper especializado en gestionar las conexiones MySQL de Fumidex."""

    _CONFIG = {
        "host": "localhost",
        "user": "root",
        "password": os.getenv("FUMIDEX_DB_PASSWORD", ""),
        "database": "gestion_servicios",
        "port": 3306,
        "charset": "utf8mb4",
        "use_unicode": True,
        "autocommit": False,
    }

    @staticmethod
    def obtener_conexion():
        """Abre y devuelve una nueva conexión a la base de datos."""
        if not ConexionBD._CONFIG["password"]:
            raise RuntimeError(
                "Configura la variable de entorno FUMIDEX_DB_PASSWORD en Windows."
            )
        try:
            return mysql.connector.connect(**ConexionBD._CONFIG)
        except Error as error:
            raise RuntimeError(
                f"Error crítico de conexión a la base de datos: {error}"
            ) from error

    @staticmethod
    def ejecutar_sp_resultado(nombre_sp: str, parametros=None) -> list[dict]:
        """Ejecuta una consulta almacenada y delega la limpieza segura al DAO."""
        from src.database.operacion import ejecutar

        return ejecutar(nombre_sp, parametros or (), consulta=True)


def obtener_conexion():
    """Mantiene compatibilidad con el DAO existente."""
    return ConexionBD.obtener_conexion()
