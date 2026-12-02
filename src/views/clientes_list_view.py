# Importa Path desde el módulo `pathlib`.
from pathlib import Path

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget

# Importa ClienteController desde el módulo `src.controllers.cliente_controller`.
from src.controllers.cliente_controller import ClienteController
# Importa AplicacionError desde el módulo `src.exceptions`.
from src.exceptions import AplicacionError
# Importa ClienteDialog desde el módulo `src.views.cliente_dialog`.
from src.views.cliente_dialog import ClienteDialog


# Define la clase `ClientesListView`, que agrupa datos y comportamientos relacionados.
class ClientesListView(QWidget):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_clientes_list.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        # Llama a `self.setStyleSheet` para realizar esta acción.
        self.setStyleSheet('QPushButton { padding: 5px 10px; } QTableWidget { gridline-color: #cccccc; }')
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = ClienteController()
        # Llama a `self.tbl_clientes.horizontalHeader().setSectionResizeMode` para realizar esta acción.
        self.tbl_clientes.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # Llama a `self.tbl_clientes.verticalHeader().setDefaultSectionSize` para realizar esta acción.
        self.tbl_clientes.verticalHeader().setDefaultSectionSize(40)
        # Llama a `self.tbl_clientes.verticalHeader().setVisible` para realizar esta acción.
        self.tbl_clientes.verticalHeader().setVisible(False)
        # Llama a `self.tbl_clientes.setSelectionBehavior` para realizar esta acción.
        self.tbl_clientes.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        # Llama a `self.tbl_clientes.setEditTriggers` para realizar esta acción.
        self.tbl_clientes.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        # Llama a `self.tbl_clientes.setSortingEnabled` para realizar esta acción.
        self.tbl_clientes.setSortingEnabled(True)
        # Llama a `self.tbl_clientes.setColumnHidden` para realizar esta acción.
        self.tbl_clientes.setColumnHidden(0, True)
        # Llama a `self.btn_editar.setEnabled` para realizar esta acción.
        self.btn_editar.setEnabled(False)
        # Llama a `self.btn_eliminar.setEnabled` para realizar esta acción.
        self.btn_eliminar.setEnabled(False)
        # Llama a `self.btn_buscar.clicked.connect` para realizar esta acción.
        self.btn_buscar.clicked.connect(self.buscar)
        # Llama a `self.txt_buscar.returnPressed.connect` para realizar esta acción.
        self.txt_buscar.returnPressed.connect(self.buscar)
        self.txt_buscar.setClearButtonEnabled(True)
        self.txt_buscar.textChanged.connect(self.buscar)
        # Llama a `self.btn_nuevo.clicked.connect` para realizar esta acción.
        self.btn_nuevo.clicked.connect(self.nuevo)
        # Llama a `self.btn_editar.clicked.connect` para realizar esta acción.
        self.btn_editar.clicked.connect(self.editar)
        # Llama a `self.btn_eliminar.clicked.connect` para realizar esta acción.
        self.btn_eliminar.clicked.connect(self.eliminar)
        # Llama a `self.tbl_clientes.itemSelectionChanged.connect` para realizar esta acción.
        self.tbl_clientes.itemSelectionChanged.connect(self.actualizar_estado_botones)
        # Llama a `self.cargar_clientes` para realizar esta acción.
        self.cargar_clientes()

    # Define la función o método `actualizar_estado_botones` y organiza esta operación.
    def actualizar_estado_botones(self):
        # Asigna a `seleccionado` el valor calculado en esta instrucción.
        seleccionado = bool(self.tbl_clientes.selectionModel().selectedRows())
        # Llama a `self.btn_editar.setEnabled` para realizar esta acción.
        self.btn_editar.setEnabled(seleccionado)
        # Llama a `self.btn_eliminar.setEnabled` para realizar esta acción.
        self.btn_eliminar.setEnabled(seleccionado)

    # Define la función o método `buscar` y organiza esta operación.
    def buscar(self):
        # Llama a `self.cargar_clientes` para realizar esta acción.
        self.cargar_clientes()

    # Define la función o método `cargar_clientes` y organiza esta operación.
    def cargar_clientes(self, busqueda=None):
        # Asigna a `texto` el valor calculado en esta instrucción.
        texto = self.txt_buscar.text().strip() if busqueda is None else busqueda
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `filas` el valor calculado en esta instrucción.
            filas = self.controlador.listar(texto, self.usuario)
            # Llama a `self.tbl_clientes.setSortingEnabled` para realizar esta acción.
            self.tbl_clientes.setSortingEnabled(False)
            # Llama a `self.tbl_clientes.setRowCount` para realizar esta acción.
            self.tbl_clientes.setRowCount(0)
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for fila in filas:
                # Asigna a `indice` el valor calculado en esta instrucción.
                indice = self.tbl_clientes.rowCount()
                # Llama a `self.tbl_clientes.insertRow` para realizar esta acción.
                self.tbl_clientes.insertRow(indice)
                # Asigna a `valores` el valor calculado en esta instrucción.
                valores = (fila.get('id_cliente'), fila.get('ruc_dni', ''), fila.get('razon_social', ''),
                           fila.get('direccion_predio') or '', fila.get('telefono') or '')
                # Recorre los elementos indicados y procesa cada uno dentro del bloque.
                for columna, valor in enumerate(valores):
                    # Llama a `self.tbl_clientes.setItem` para realizar esta acción.
                    item = QTableWidgetItem(str(valor or ''))
                    if columna == 1:
                        item.setData(99, fila.get('id_cliente'))
                    self.tbl_clientes.setItem(indice, columna, item)
            # Llama a `self.tbl_clientes.setSortingEnabled` para realizar esta acción.
            self.tbl_clientes.setSortingEnabled(True)
            # Llama a `self.tbl_clientes.clearSelection` para realizar esta acción.
            self.tbl_clientes.clearSelection()
            # Llama a `self.lbl_total_clientes.setText` para realizar esta acción.
            self.lbl_total_clientes.setText(str(len(filas)))
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText(f'{len(filas)} cliente(s) encontrado(s)' if filas else 'No hay clientes para mostrar')
            # Llama a `self.actualizar_estado_botones` para realizar esta acción.
            self.actualizar_estado_botones()
        except (AplicacionError, RuntimeError) as error:
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText('No se pudo cargar la lista')
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudo cargar la lista', str(error))
        except Exception as error:
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'Error inesperado', str(error))

    # Define la función o método `cliente_seleccionado` y organiza esta operación.
    def cliente_seleccionado(self):
        # Asigna a `filas` el valor calculado en esta instrucción.
        filas = self.tbl_clientes.selectionModel().selectedRows()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not filas:
            # Devuelve el resultado de esta función al código que la llamó.
            return None
        # Asigna a `fila` el valor calculado en esta instrucción.
        fila = filas[0].row()
        # Devuelve el resultado de esta función al código que la llamó.
        return {key: self.tbl_clientes.item(fila, col).text() for key, col in (
            ('id_cliente', self.tbl_clientes.item(fila, 1).data(99)), ('ruc_dni', 1), ('razon_social', 2),
            ('direccion_predio', 3), ('telefono', 4))}

    # Define la función o método `nuevo` y organiza esta operación.
    def nuevo(self):
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if ClienteDialog(self.usuario, parent=self).exec():
            # Llama a `self.cargar_clientes` para realizar esta acción.
            self.cargar_clientes()

    # Define la función o método `editar` y organiza esta operación.
    def editar(self):
        # Asigna a `cliente` el valor calculado en esta instrucción.
        cliente = self.cliente_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if cliente and ClienteDialog(self.usuario, cliente=cliente, parent=self).exec():
            # Llama a `self.cargar_clientes` para realizar esta acción.
            self.cargar_clientes()

    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self):
        # Asigna a `cliente` el valor calculado en esta instrucción.
        cliente = self.cliente_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not cliente:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Asigna a `respuesta` el valor calculado en esta instrucción.
        respuesta = QMessageBox.question(self, 'Confirmar eliminación',
            f"¿Eliminar al cliente '{cliente['razon_social']}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if respuesta != QMessageBox.StandardButton.Yes:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.controlador.eliminar` para realizar esta acción.
            self.controlador.eliminar(int(cliente['id_cliente']), self.usuario)
            # Llama a `self.cargar_clientes` para realizar esta acción.
            self.cargar_clientes()
        except (AplicacionError, RuntimeError) as error:
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudo eliminar', str(error))
        except Exception as error:
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'Error inesperado', str(error))
