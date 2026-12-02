"""Coordina consultas para los indicadores y gráficos del tablero."""

from src.models.reporte_model import DashboardModel


class DashboardController:
    def __init__(self):
        self.modelo = DashboardModel()

    def cargar(self, anio=None, estado=None, solo_activas=False):
        return {
            "kpis": self.modelo.kpis(anio, estado, solo_activas),
            "estados": self.modelo.por_estado(anio, estado, solo_activas),
            "meses": self.modelo.por_mes(anio, estado, solo_activas),
        }