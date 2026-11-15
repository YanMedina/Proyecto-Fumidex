from collections import defaultdict
from pathlib import Path

from PyQt6 import uic
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QDialog

from src.controllers.servicio_controller import ServicioController


class ServiciosResumenView(QDialog):
    """Resumen visual del catálogo de servicios disponible."""

    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_servicios_resumen.ui'
        uic.loadUi(str(archivo_ui), self)
        self.usuario = usuario
        self.controlador = ServicioController()
        self.btn_cerrar.clicked.connect(self.accept)
        self.tbl_resumen_tipos.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tbl_resumen_tipos.verticalHeader().setVisible(False)
        self.tbl_resumen_tipos.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tbl_resumen_tipos.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.cargar_resumen()

    def cargar_resumen(self):
        try:
            filas = self.controlador.listar('', self.usuario)
            precios = [float(fila.get('precio_base') or 0) for fila in filas]
            por_tipo = defaultdict(list)
            for fila in filas:
                tipo = str(fila.get('tipo_servicio') or 'Sin tipo')
                por_tipo[tipo].append(float(fila.get('precio_base') or 0))

            self.lbl_total.setText(str(len(filas)))
            promedio = sum(precios) / len(precios) if precios else 0
            self.lbl_precio_promedio.setText(f'S/ {promedio:,.2f}')
            self.lbl_tipos_activos.setText(str(len(por_tipo)))
            self.lbl_alcance.setText(f'Resumen de los {len(filas)} servicios devueltos por el catálogo (máximo 20).')

            self.tbl_resumen_tipos.setRowCount(0)
            for tipo, valores in sorted(por_tipo.items(), key=lambda par: par[0].casefold()):
                fila_idx = self.tbl_resumen_tipos.rowCount()
                self.tbl_resumen_tipos.insertRow(fila_idx)
                valores_celda = (tipo, str(len(valores)), f'S/ {sum(valores) / len(valores):,.2f}')
                for columna, texto in enumerate(valores_celda):
                    item = QTableWidgetItem(texto)
                    if columna > 0:
                        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    self.tbl_resumen_tipos.setItem(fila_idx, columna, item)
        except Exception as error:
            QMessageBox.critical(self, 'No se pudo generar el resumen', str(error))
            self.reject()
