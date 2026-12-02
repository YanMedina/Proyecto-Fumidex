# Importa Path desde el módulo `pathlib`.
from pathlib import Path

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget

# Importa ServicioController desde el módulo `src.controllers.servicio_controller`.
from src.controllers.servicio_controller import ServicioController
# Importa AplicacionError desde el módulo `src.exceptions`.
from src.exceptions import AplicacionError
# Importa ServicioDialog desde el módulo `src.views.servicios_dialog`.
from src.views.servicios_dialog import ServicioDialog


# Define la clase `ServiciosListView`, que agrupa datos y comportamientos relacionados.
class ServiciosListView(QWidget):
    # Documenta este bloque con una cadena descriptiva.
    """Vista maestra de servicios: búsqueda, selección, alta y edición."""

    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_servicios_list.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        # Llama a `self.setStyleSheet` para realizar esta acción.
        self.setStyleSheet('QPushButton { padding: 5px 10px; } QTableWidget { gridline-color: #cccccc; }')
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = ServicioController()

        # Asigna a `encabezado` el valor calculado en esta instrucción.
        encabezado = self.tbl_servicios.horizontalHeader()
        # Llama a `encabezado.setSectionResizeMode` para realizar esta acción.
        encabezado.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # Llama a `self.tbl_servicios.verticalHeader().setDefaultSectionSize` para realizar esta acción.
        self.tbl_servicios.verticalHeader().setDefaultSectionSize(40)
        # Llama a `self.tbl_servicios.verticalHeader().setVisible` para realizar esta acción.
        self.tbl_servicios.verticalHeader().setVisible(False)
        # Llama a `self.tbl_servicios.setSelectionBehavior` para realizar esta acción.
        self.tbl_servicios.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        # Llama a `self.tbl_servicios.setEditTriggers` para realizar esta acción.
        self.tbl_servicios.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        # Llama a `self.tbl_servicios.setSortingEnabled` para realizar esta acción.
        self.tbl_servicios.setSortingEnabled(True)
        # Llama a `self.tbl_servicios.setColumnHidden` para realizar esta acción.
        self.tbl_servicios.setColumnHidden(0, True)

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
        # Llama a `self.tbl_servicios.itemSelectionChanged.connect` para realizar esta acción.
        self.tbl_servicios.itemSelectionChanged.connect(self.actualizar_estado_botones)
        # Llama a `self.cargar_servicios` para realizar esta acción.
        self.cargar_servicios()

    # Define la función o método `actualizar_estado_botones` y organiza esta operación.
    def actualizar_estado_botones(self):
        # Asigna a `seleccionado` el valor calculado en esta instrucción.
        seleccionado = bool(self.tbl_servicios.selectionModel().selectedRows())
        # Llama a `self.btn_editar.setEnabled` para realizar esta acción.
        self.btn_editar.setEnabled(seleccionado)
        # Llama a `self.btn_eliminar.setEnabled` para realizar esta acción.
        self.btn_eliminar.setEnabled(seleccionado)

    # Define la función o método `buscar` y organiza esta operación.
    def buscar(self):
        # Llama a `self.cargar_servicios` para realizar esta acción.
        self.cargar_servicios()

    # Define la función o método `cargar_servicios` y organiza esta operación.
    def cargar_servicios(self, busqueda=None):
        # Asigna a `texto` el valor calculado en esta instrucción.
        texto = self.txt_buscar.text().strip() if busqueda is None else busqueda
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `filas` el valor calculado en esta instrucción.
            filas = self.controlador.listar(texto, self.usuario)
            # Llama a `self.tbl_servicios.setSortingEnabled` para realizar esta acción.
            self.tbl_servicios.setSortingEnabled(False)
            # Llama a `self.tbl_servicios.setRowCount` para realizar esta acción.
            self.tbl_servicios.setRowCount(0)
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for fila in filas:
                # Asigna a `indice` el valor calculado en esta instrucción.
                indice = self.tbl_servicios.rowCount()
                # Llama a `self.tbl_servicios.insertRow` para realizar esta acción.
                self.tbl_servicios.insertRow(indice)
                # Asigna a `valores` el valor calculado en esta instrucción.
                valores = (
                    fila.get('id_servicio'),
                    fila.get('nombre', ''),
                    fila.get('tipo_servicio', ''),
                    f"{float(fila.get('precio_base') or 0):.2f}",
                    fila.get('unidad_medida') or '',
                )
                # Recorre los elementos indicados y procesa cada uno dentro del bloque.
                for columna, valor in enumerate(valores):
                    # Asigna a `item` el valor calculado en esta instrucción.
                    item = QTableWidgetItem(str(valor if valor is not None else ''))
                    # Llama a `self.tbl_servicios.setItem` para realizar esta acción.
                    if columna == 1:
                        item.setData(99, fila.get('id_servicio'))
                    self.tbl_servicios.setItem(indice, columna, item)
            # Llama a `self.tbl_servicios.setSortingEnabled` para realizar esta acción.
            self.tbl_servicios.setSortingEnabled(True)
            # Llama a `self.tbl_servicios.clearSelection` para realizar esta acción.
            self.tbl_servicios.clearSelection()
            # Llama a `self.lbl_total_servicios.setText` para realizar esta acción.
            self.lbl_total_servicios.setText(str(len(filas)))
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText(
                f'{len(filas)} servicio(s) encontrado(s)' if filas else 'No hay servicios para mostrar'
            )
            # Llama a `self.actualizar_estado_botones` para realizar esta acción.
            self.actualizar_estado_botones()
        except (AplicacionError, RuntimeError) as error:
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText('No se pudo conectar con el catálogo')
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudo cargar la lista', str(error))
        except Exception as error:
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText('Ocurrió un error al cargar')
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'Error inesperado', str(error))

    # Define la función o método `_servicio_seleccionado` y organiza esta operación.
    def _servicio_seleccionado(self):
        # Asigna a `filas` el valor calculado en esta instrucción.
        filas = self.tbl_servicios.selectionModel().selectedRows()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not filas:
            # Devuelve el resultado de esta función al código que la llamó.
            return None
        # Asigna a `fila` el valor calculado en esta instrucción.
        fila = filas[0].row()
        # Devuelve el resultado de esta función al código que la llamó.
        return {
            'id_servicio': self.tbl_servicios.item(fila, 1).data(99),
            'nombre': self.tbl_servicios.item(fila, 1).text(),
            'tipo_servicio': self.tbl_servicios.item(fila, 2).text(),
            'precio_base': self.tbl_servicios.item(fila, 3).text(),
            'unidad_medida': self.tbl_servicios.item(fila, 4).text(),
        }

    # Define la función o método `nuevo` y organiza esta operación.
    def nuevo(self):
        # Asigna a `dialogo` el valor calculado en esta instrucción.
        dialogo = ServicioDialog(self.usuario, parent=self)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if dialogo.exec():
            # Llama a `self.cargar_servicios` para realizar esta acción.
            self.cargar_servicios()

    # Define la función o método `editar` y organiza esta operación.
    def editar(self):
        # Asigna a `servicio` el valor calculado en esta instrucción.
        servicio = self._servicio_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not servicio:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Asigna a `dialogo` el valor calculado en esta instrucción.
        dialogo = ServicioDialog(self.usuario, servicio=servicio, parent=self)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if dialogo.exec():
            # Llama a `self.cargar_servicios` para realizar esta acción.
            self.cargar_servicios()

    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self):
        # Asigna a `servicio` el valor calculado en esta instrucción.
        servicio = self._servicio_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not servicio:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Asigna a `respuesta` el valor calculado en esta instrucción.
        respuesta = QMessageBox.question(
            self,
            'Confirmar eliminación',
            f"¿Eliminar el servicio '{servicio['nombre']}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if respuesta != QMessageBox.StandardButton.Yes:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.controlador.eliminar` para realizar esta acción.
            self.controlador.eliminar(servicio['id_servicio'], self.usuario)
            # Llama a `self.cargar_servicios` para realizar esta acción.
            self.cargar_servicios()
        except (AplicacionError, RuntimeError) as error:
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudo eliminar', str(error))
        except Exception as error:
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'Error inesperado', str(error))
