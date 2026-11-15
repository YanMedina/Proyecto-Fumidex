from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget

from src.controllers.servicio_controller import ServicioController
from src.exceptions import AplicacionError
from src.views.servicios_dialog import ServicioDialog


class ServiciosListView(QWidget):
    """Vista maestra de servicios: búsqueda, selección, alta y edición."""

    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_servicios_list.ui'
        uic.loadUi(str(archivo_ui), self)
        self.setStyleSheet('QPushButton { padding: 5px 10px; } QTableWidget { gridline-color: #cccccc; }')
        self.usuario = usuario
        self.controlador = ServicioController()

        encabezado = self.tbl_servicios.horizontalHeader()
        encabezado.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tbl_servicios.verticalHeader().setDefaultSectionSize(40)
        self.tbl_servicios.verticalHeader().setVisible(False)
        self.tbl_servicios.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tbl_servicios.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tbl_servicios.setSortingEnabled(True)
        self.tbl_servicios.setColumnHidden(0, True)

        self.btn_editar.setEnabled(False)
        self.btn_eliminar.setEnabled(False)
        self.btn_buscar.clicked.connect(self.buscar)
        self.txt_buscar.returnPressed.connect(self.buscar)
        self.btn_nuevo.clicked.connect(self.nuevo)
        self.btn_editar.clicked.connect(self.editar)
        self.btn_eliminar.clicked.connect(self.eliminar)
        self.tbl_servicios.itemSelectionChanged.connect(self.actualizar_estado_botones)
        self.cargar_servicios()

    def actualizar_estado_botones(self):
        seleccionado = bool(self.tbl_servicios.selectionModel().selectedRows())
        self.btn_editar.setEnabled(seleccionado)
        self.btn_eliminar.setEnabled(seleccionado)

    def buscar(self):
        self.cargar_servicios()

    def cargar_servicios(self, busqueda=None):
        texto = self.txt_buscar.text().strip() if busqueda is None else busqueda
        try:
            filas = self.controlador.listar(texto, self.usuario)
            self.tbl_servicios.setSortingEnabled(False)
            self.tbl_servicios.setRowCount(0)
            for fila in filas:
                indice = self.tbl_servicios.rowCount()
                self.tbl_servicios.insertRow(indice)
                valores = (
                    fila.get('id_servicio'),
                    fila.get('nombre', ''),
                    fila.get('tipo_servicio', ''),
                    f"{float(fila.get('precio_base') or 0):.2f}",
                    fila.get('unidad_medida') or '',
                )
                for columna, valor in enumerate(valores):
                    item = QTableWidgetItem(str(valor if valor is not None else ''))
                    self.tbl_servicios.setItem(indice, columna, item)
            self.tbl_servicios.setSortingEnabled(True)
            self.tbl_servicios.clearSelection()
            self.lbl_total_servicios.setText(str(len(filas)))
            self.lbl_estado.setText(
                f'{len(filas)} servicio(s) encontrado(s)' if filas else 'No hay servicios para mostrar'
            )
            self.actualizar_estado_botones()
        except (AplicacionError, RuntimeError) as error:
            self.lbl_estado.setText('No se pudo conectar con el catálogo')
            QMessageBox.warning(self, 'No se pudo cargar la lista', str(error))
        except Exception as error:
            self.lbl_estado.setText('Ocurrió un error al cargar')
            QMessageBox.critical(self, 'Error inesperado', str(error))

    def _servicio_seleccionado(self):
        filas = self.tbl_servicios.selectionModel().selectedRows()
        if not filas:
            return None
        fila = filas[0].row()
        return {
            'id_servicio': int(self.tbl_servicios.item(fila, 0).text()),
            'nombre': self.tbl_servicios.item(fila, 1).text(),
            'tipo_servicio': self.tbl_servicios.item(fila, 2).text(),
            'precio_base': self.tbl_servicios.item(fila, 3).text(),
            'unidad_medida': self.tbl_servicios.item(fila, 4).text(),
        }

    def nuevo(self):
        dialogo = ServicioDialog(self.usuario, parent=self)
        if dialogo.exec():
            self.cargar_servicios()

    def editar(self):
        servicio = self._servicio_seleccionado()
        if not servicio:
            return
        dialogo = ServicioDialog(self.usuario, servicio=servicio, parent=self)
        if dialogo.exec():
            self.cargar_servicios()

    def eliminar(self):
        servicio = self._servicio_seleccionado()
        if not servicio:
            return
        respuesta = QMessageBox.question(
            self,
            'Confirmar eliminación',
            f"¿Eliminar el servicio '{servicio['nombre']}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta != QMessageBox.StandardButton.Yes:
            return
        try:
            self.controlador.eliminar(servicio['id_servicio'], self.usuario)
            self.cargar_servicios()
        except (AplicacionError, RuntimeError) as error:
            QMessageBox.warning(self, 'No se pudo eliminar', str(error))
        except Exception as error:
            QMessageBox.critical(self, 'Error inesperado', str(error))
