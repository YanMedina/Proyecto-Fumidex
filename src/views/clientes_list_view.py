from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget

from src.controllers.cliente_controller import ClienteController
from src.exceptions import AplicacionError
from src.views.cliente_dialog import ClienteDialog


class ClientesListView(QWidget):
    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_clientes_list.ui'
        uic.loadUi(str(archivo_ui), self)
        self.setStyleSheet('QPushButton { padding: 5px 10px; } QTableWidget { gridline-color: #cccccc; }')
        self.usuario = usuario
        self.controlador = ClienteController()
        self.tbl_clientes.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tbl_clientes.verticalHeader().setDefaultSectionSize(40)
        self.tbl_clientes.verticalHeader().setVisible(False)
        self.tbl_clientes.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tbl_clientes.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tbl_clientes.setSortingEnabled(True)
        self.tbl_clientes.setColumnHidden(0, True)
        self.btn_editar.setEnabled(False)
        self.btn_eliminar.setEnabled(False)
        self.btn_buscar.clicked.connect(self.buscar)
        self.txt_buscar.returnPressed.connect(self.buscar)
        self.btn_nuevo.clicked.connect(self.nuevo)
        self.btn_editar.clicked.connect(self.editar)
        self.btn_eliminar.clicked.connect(self.eliminar)
        self.tbl_clientes.itemSelectionChanged.connect(self.actualizar_estado_botones)
        self.cargar_clientes()

    def actualizar_estado_botones(self):
        seleccionado = bool(self.tbl_clientes.selectionModel().selectedRows())
        self.btn_editar.setEnabled(seleccionado)
        self.btn_eliminar.setEnabled(seleccionado)

    def buscar(self):
        self.cargar_clientes()

    def cargar_clientes(self, busqueda=None):
        texto = self.txt_buscar.text().strip() if busqueda is None else busqueda
        try:
            filas = self.controlador.listar(texto, self.usuario)
            self.tbl_clientes.setSortingEnabled(False)
            self.tbl_clientes.setRowCount(0)
            for fila in filas:
                indice = self.tbl_clientes.rowCount()
                self.tbl_clientes.insertRow(indice)
                valores = (fila.get('id_cliente'), fila.get('ruc_dni', ''), fila.get('razon_social', ''),
                           fila.get('direccion_predio') or '', fila.get('telefono') or '')
                for columna, valor in enumerate(valores):
                    self.tbl_clientes.setItem(indice, columna, QTableWidgetItem(str(valor or '')))
            self.tbl_clientes.setSortingEnabled(True)
            self.tbl_clientes.clearSelection()
            self.lbl_total_clientes.setText(str(len(filas)))
            self.lbl_estado.setText(f'{len(filas)} cliente(s) encontrado(s)' if filas else 'No hay clientes para mostrar')
            self.actualizar_estado_botones()
        except (AplicacionError, RuntimeError) as error:
            self.lbl_estado.setText('No se pudo cargar la lista')
            QMessageBox.warning(self, 'No se pudo cargar la lista', str(error))
        except Exception as error:
            QMessageBox.critical(self, 'Error inesperado', str(error))

    def cliente_seleccionado(self):
        filas = self.tbl_clientes.selectionModel().selectedRows()
        if not filas:
            return None
        fila = filas[0].row()
        return {key: self.tbl_clientes.item(fila, col).text() for key, col in (
            ('id_cliente', 0), ('ruc_dni', 1), ('razon_social', 2),
            ('direccion_predio', 3), ('telefono', 4))}

    def nuevo(self):
        if ClienteDialog(self.usuario, parent=self).exec():
            self.cargar_clientes()

    def editar(self):
        cliente = self.cliente_seleccionado()
        if cliente and ClienteDialog(self.usuario, cliente=cliente, parent=self).exec():
            self.cargar_clientes()

    def eliminar(self):
        cliente = self.cliente_seleccionado()
        if not cliente:
            return
        respuesta = QMessageBox.question(self, 'Confirmar eliminación',
            f"¿Eliminar al cliente '{cliente['razon_social']}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No)
        if respuesta != QMessageBox.StandardButton.Yes:
            return
        try:
            self.controlador.eliminar(int(cliente['id_cliente']), self.usuario)
            self.cargar_clientes()
        except (AplicacionError, RuntimeError) as error:
            QMessageBox.warning(self, 'No se pudo eliminar', str(error))
        except Exception as error:
            QMessageBox.critical(self, 'Error inesperado', str(error))
