# Importa Path desde el módulo `pathlib`.
from pathlib import Path

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget

# Importa EmpleadoController desde el módulo `src.controllers.empleado_controller`.
from src.controllers.empleado_controller import EmpleadoController
# Importa AplicacionError desde el módulo `src.exceptions`.
from src.exceptions import AplicacionError
# Importa EmpleadoDialog desde el módulo `src.views.empleado_dialog`.
from src.views.empleado_dialog import EmpleadoDialog


# Define la clase `EmpleadosListView`, que agrupa datos y comportamientos relacionados.
class EmpleadosListView(QWidget):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, crear_callback, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_empleados_list.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        # Llama a `self.setStyleSheet` para realizar esta acción.
        self.setStyleSheet('QPushButton { padding: 5px 10px; } QTableWidget { gridline-color: #cccccc; }')
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.crear_callback` el valor calculado en esta instrucción.
        self.crear_callback = crear_callback
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = EmpleadoController()
        # Llama a `self.tbl_empleados.horizontalHeader().setSectionResizeMode` para realizar esta acción.
        self.tbl_empleados.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # Llama a `self.tbl_empleados.verticalHeader().setDefaultSectionSize` para realizar esta acción.
        self.tbl_empleados.verticalHeader().setDefaultSectionSize(40)
        # Llama a `self.tbl_empleados.verticalHeader().setVisible` para realizar esta acción.
        self.tbl_empleados.verticalHeader().setVisible(False)
        # Llama a `self.tbl_empleados.setSelectionBehavior` para realizar esta acción.
        self.tbl_empleados.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        # Llama a `self.tbl_empleados.setEditTriggers` para realizar esta acción.
        self.tbl_empleados.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        # Llama a `self.tbl_empleados.setColumnHidden` para realizar esta acción.
        self.tbl_empleados.setColumnHidden(0, True)
        # Llama a `self.btn_editar.setEnabled` para realizar esta acción.
        self.btn_editar.setEnabled(False)
        # Llama a `self.btn_eliminar.setEnabled` para realizar esta acción.
        self.btn_eliminar.setEnabled(False)
        # Llama a `self.tbl_empleados.itemSelectionChanged.connect` para realizar esta acción.
        self.tbl_empleados.itemSelectionChanged.connect(self.actualizar_estado_botones)
        self.tbl_empleados.setSortingEnabled(True)
        self.tbl_empleados.horizontalHeader().setStretchLastSection(True)
        # Llama a `self.btn_buscar.clicked.connect` para realizar esta acción.
        self.btn_buscar.clicked.connect(self.buscar)
        # Llama a `self.txt_buscar.returnPressed.connect` para realizar esta acción.
        self.txt_buscar.returnPressed.connect(self.buscar)
        self.txt_buscar.setClearButtonEnabled(True)
        self.txt_buscar.textChanged.connect(self.buscar)
        # Llama a `self.btn_actualizar.clicked.connect` para realizar esta acción.
        self.btn_actualizar.clicked.connect(lambda: self.cargar_empleados(''))
        # Llama a `self.btn_nuevo.clicked.connect` para realizar esta acción.
        self.btn_nuevo.clicked.connect(self.crear_callback)
        # Llama a `self.btn_editar.clicked.connect` para realizar esta acción.
        self.btn_editar.clicked.connect(self.editar)
        # Llama a `self.btn_eliminar.clicked.connect` para realizar esta acción.
        self.btn_eliminar.clicked.connect(self.eliminar)
        # Llama a `self.cargar_empleados` para realizar esta acción.
        self.cargar_empleados()

    # Define la función o método `buscar` y organiza esta operación.
    def buscar(self):
        # Llama a `self.cargar_empleados` para realizar esta acción.
        self.cargar_empleados()

    # Define la función o método `actualizar_estado_botones` y organiza esta operación.
    def actualizar_estado_botones(self):
        # Asigna a `seleccionado` el valor calculado en esta instrucción.
        seleccionado = bool(self.tbl_empleados.selectionModel().selectedRows())
        # Llama a `self.btn_editar.setEnabled` para realizar esta acción.
        self.btn_editar.setEnabled(seleccionado)
        # Llama a `self.btn_eliminar.setEnabled` para realizar esta acción.
        self.btn_eliminar.setEnabled(seleccionado)

    # Define la función o método `empleado_seleccionado` y organiza esta operación.
    def empleado_seleccionado(self):
        # Asigna a `seleccionadas` el valor calculado en esta instrucción.
        seleccionadas = self.tbl_empleados.selectionModel().selectedRows()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not seleccionadas:
            # Devuelve el resultado de esta función al código que la llamó.
            return None
        # Asigna a `fila` el valor calculado en esta instrucción.
        fila = seleccionadas[0].row()
        # Devuelve el resultado de esta función al código que la llamó.
        return {
            'id_empleado': self.tbl_empleados.item(fila, 1).data(99),
            'nombre_completo': self.tbl_empleados.item(fila, 1).text(),
            'correo': self.tbl_empleados.item(fila, 2).text(),
            'tipo_empleado': self.tbl_empleados.item(fila, 3).text(),
            'nivel_prioridad': self.tbl_empleados.item(fila, 4).text(),
            'certificacion_sanitaria': self.tbl_empleados.item(fila, 5).text(),
            'esta_disponible': self.tbl_empleados.item(fila, 6).text() == 'Sí',
        }

    # Define la función o método `editar` y organiza esta operación.
    def editar(self):
        # Asigna a `empleado` el valor calculado en esta instrucción.
        empleado = self.empleado_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if empleado and EmpleadoDialog(self.usuario, empleado=empleado, parent=self).exec():
            # Llama a `self.cargar_empleados` para realizar esta acción.
            self.cargar_empleados()

    # Define la función o método `eliminar` y organiza esta operación.
    def eliminar(self):
        # Asigna a `empleado` el valor calculado en esta instrucción.
        empleado = self.empleado_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not empleado:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Asigna a `respuesta` el valor calculado en esta instrucción.
        respuesta = QMessageBox.question(
            self, 'Confirmar eliminación',
            f"¿Eliminar la cuenta de {empleado['nombre_completo']}? También se eliminará su acceso; sus órdenes se conservarán sin ese empleado asignado.",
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
            self.controlador.eliminar(empleado['id_empleado'], self.usuario)
            # Llama a `self.cargar_empleados` para realizar esta acción.
            self.cargar_empleados()
        except (AplicacionError, RuntimeError) as error:
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudo eliminar', str(error))
        except Exception as error:
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'Error inesperado', str(error))

    # Define la función o método `cargar_empleados` y organiza esta operación.
    def cargar_empleados(self, busqueda=None):
        # Asigna a `texto` el valor calculado en esta instrucción.
        texto = self.txt_buscar.text().strip() if busqueda is None else busqueda
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `filas` el valor calculado en esta instrucción.
            filas = self.controlador.listar(texto, self.usuario)
            # Llama a `self.tbl_empleados.setRowCount` para realizar esta acción.
            self.tbl_empleados.setRowCount(0)
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for fila in filas:
                # Asigna a `indice` el valor calculado en esta instrucción.
                indice = self.tbl_empleados.rowCount()
                # Llama a `self.tbl_empleados.insertRow` para realizar esta acción.
                self.tbl_empleados.insertRow(indice)
                # Asigna a `activo` el valor calculado en esta instrucción.
                activo = 'Sí' if fila.get('esta_disponible') else 'No'
                # Asigna a `valores` el valor calculado en esta instrucción.
                valores = (
                    fila.get('id_empleado'), fila.get('nombre_completo', ''),
                    fila.get('correo', ''), fila.get('tipo_empleado', ''),
                    fila.get('nivel_prioridad') or '',
                    fila.get('certificacion_sanitaria') or '', activo,
                )
                # Recorre los elementos indicados y procesa cada uno dentro del bloque.
                for columna, valor in enumerate(valores):
                    # Llama a `self.tbl_empleados.setItem` para realizar esta acción.
                    item = QTableWidgetItem(str(valor or ''))
                    if columna == 1:
                        item.setData(99, fila.get('id_empleado'))
                    self.tbl_empleados.setItem(indice, columna, item)
            # Llama a `self.tbl_empleados.clearSelection` para realizar esta acción.
            self.tbl_empleados.clearSelection()
            # Llama a `self.actualizar_estado_botones` para realizar esta acción.
            self.actualizar_estado_botones()
            # Llama a `self.lbl_total_empleados.setText` para realizar esta acción.
            self.lbl_total_empleados.setText(str(len(filas)))
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText(
                f'{len(filas)} empleado(s) encontrado(s)' if filas else 'No hay empleados para mostrar'
            )
        except (AplicacionError, RuntimeError) as error:
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText('No se pudo cargar la lista')
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudo cargar la lista', str(error))
        except Exception as error:
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'Error inesperado', str(error))
