from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QDialog, QMessageBox, QTableWidgetItem

from src.controllers.cliente_controller import ClienteController
from src.controllers.servicio_controller import ServicioController


class ServiciosPorClienteDialog(QDialog):
    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_servicios_cliente.ui'
        uic.loadUi(str(archivo_ui), self)
        self.usuario = usuario
        self.clientes = ClienteController()
        self.servicios = ServicioController()
        self.btn_cerrar.clicked.connect(self.reject)
        self.cbx_cliente.currentIndexChanged.connect(self.cargar_servicios)
        self.tbl_detalles.horizontalHeader().setStretchLastSection(True)
        self.cargar_clientes()

    def cargar_clientes(self):
        try:
            filas = self.clientes.listar('', self.usuario)
            self.cbx_cliente.clear()
            for fila in filas:
                texto = f"{fila.get('razon_social', '')} — {fila.get('ruc_dni', '')}"
                self.cbx_cliente.addItem(texto, fila.get('id_cliente'))
            if filas:
                self.cargar_servicios()
            else:
                self.lbl_estado.setText('No hay clientes registrados.')
        except Exception as error:
            QMessageBox.warning(self, 'No se pudieron cargar los clientes', str(error))

    def cargar_servicios(self, *_):
        id_cliente = self.cbx_cliente.currentData()
        if id_cliente is None:
            return
        try:
            filas = self.servicios.servicios_por_cliente(int(id_cliente), self.usuario)
            self.tbl_detalles.setRowCount(0)
            orden_anterior = None
            for fila in filas:
                indice = self.tbl_detalles.rowCount()
                self.tbl_detalles.insertRow(indice)
                orden = fila.get('numero_orden') or ''
                fecha = fila.get('fecha_programada') or ''
                valores = (
                    orden,
                    str(fecha),
                    fila.get('estado') or '',
                    fila.get('servicio') or 'Sin servicios agregados',
                    fila.get('cantidad') if fila.get('cantidad') is not None else '',
                    f"{float(fila.get('precio_aplicado') or 0):.2f}" if fila.get('servicio') else '',
                    f"{float(fila.get('subtotal') or 0):.2f}" if fila.get('servicio') else '',
                    f"{float(fila.get('total_cotizado') or 0):.2f}" if orden != orden_anterior else '',
                )
                for columna, valor in enumerate(valores):
                    self.tbl_detalles.setItem(indice, columna, QTableWidgetItem(str(valor)))
                orden_anterior = orden
            self.lbl_estado.setText(
                f'{len(filas)} detalle(s) de servicio' if filas else 'Este cliente aún no tiene órdenes.'
            )
        except Exception as error:
            QMessageBox.warning(self, 'No se pudieron cargar los servicios', str(error))
