"""Coordina validación y consulta para la ventana de reportes."""

from src.models.reporte_model import ReporteModel


class ReporteController:
    def __init__(self):
        self.modelo = ReporteModel()

    def listar_ordenes(self, busqueda="", estado=None, desde=None, hasta=None, solo_activas=False):
        if desde and hasta and desde > hasta:
            raise ValueError("La fecha inicial no puede ser posterior a la fecha final.")
        return self.modelo.listar_ordenes(busqueda.strip(), estado, desde, hasta, solo_activas)