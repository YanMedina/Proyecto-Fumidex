"""Acceso DAO a los procedimientos de reportes y tablero."""

from src.database.operacion import ejecutar


class ReporteModel:
    def listar_ordenes(self, busqueda, estado, desde, hasta, solo_activas):
        return ejecutar(
            "sp_reporte_ordenes",
            (busqueda or None, estado or None, desde, hasta, solo_activas),
            consulta=True,
        )


class DashboardModel:
    def kpis(self, anio, estado, solo_activas):
        filas = ejecutar(
            "sp_dashboard_kpis",
            (anio, estado or None, solo_activas),
            consulta=True,
        )
        return filas[0] if filas else {}

    def por_estado(self, anio, estado, solo_activas):
        return ejecutar(
            "sp_dashboard_por_estado",
            (anio, estado or None, solo_activas),
            consulta=True,
        )

    def por_mes(self, anio, estado, solo_activas):
        return ejecutar(
            "sp_dashboard_por_mes",
            (anio, estado or None, solo_activas),
            consulta=True,
        )