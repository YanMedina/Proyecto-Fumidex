from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QWidget

from src.controllers.empleado_controller import EmpleadoController
from src.exceptions import AplicacionError
from src.views.empleado_dialog import EmpleadoDialog


class EmpleadosListView(QWidget):
    def __init__(self, usuario, crear_callback, parent=None):
        super().__init__(parent)
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_empleados_list.ui'
        uic.loadUi(str(archivo_ui), self)
        self.setStyleSheet('QPushButton { padding: 5px 10px; } QTableWidget { gridline-color: #cccccc; }')
        self.usuario = usuario
        self.crear_callback = crear_callback
        self.controlador = EmpleadoController()
        self.tbl_empleados.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tbl_empleados.verticalHeader().setDefaultSectionSize(40)
        self.tbl_empleados.verticalHeader().setVisible(False)
        self.tbl_empleados.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tbl_empleados.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tbl_empleados.setColumnHidden(0, True)
        self.btn_editar.setEnabled(False)
        self.btn_eliminar.setEnabled(False)
        self.tbl_empleados.itemSelectionChanged.connect(self.actualizar_estado_botones)
        self.btn_buscar.clicked.connect(self.buscar)
        self.txt_buscar.returnPressed.connect(self.buscar)
        self.btn_actualizar.clicked.connect(lambda: self.cargar_empleados(''))
        self.btn_nuevo.clicked.connect(self.crear_callback)
        self.btn_editar.clicked.connect(self.editar)
        self.btn_eliminar.clicked.connect(self.eliminar)
        self.cargar_empleados()

    def buscar(self):
        self.cargar_empleados()

    def actualizar_estado_botones(self):
        seleccionado = bool(self.tbl_empleados.selectionModel().selectedRows())
        self.btn_editar.setEnabled(seleccionado)
        self.btn_eliminar.setEnabled(seleccionado)

    def empleado_seleccionado(self):
        seleccionadas = self.tbl_empleados.selectionModel().selectedRows()
        if not seleccionadas:
            return None
        fila = seleccionadas[0].row()
        return {
            'id_empleado': int(self.tbl_empleados.item(fila, 0).text()),
            'nombre_completo': self.tbl_empleados.item(fila, 1).text(),
            'correo': self.tbl_empleados.item(fila, 2).text(),
            'tipo_empleado': self.tbl_empleados.item(fila, 3).text(),
            'nivel_prioridad': self.tbl_empleados.item(fila, 4).text(),
            'certificacion_sanitaria': self.tbl_empleados.item(fila, 5).text(),
            'esta_disponible': self.tbl_empleados.item(fila, 6).text() == 'Sí',
        }

    def editar(self):
        empleado = self.empleado_seleccionado()
        if empleado and EmpleadoDialog(self.usuario, empleado=empleado, parent=self).exec():
            self.cargar_empleados()

    def eliminar(self):
        empleado = self.empleado_seleccionado()
        if not empleado:
            return
        respuesta = QMessageBox.question(
            self, 'Confirmar eliminación',
            f"¿Eliminar la cuenta de {empleado['nombre_completo']}? También se eliminará su acceso; sus órdenes se conservarán sin ese empleado asignado.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta != QMessageBox.StandardButton.Yes:
            return
        try:
            self.controlador.eliminar(empleado['id_empleado'], self.usuario)
            self.cargar_empleados()
        except (AplicacionError, RuntimeError) as error:
            QMessageBox.warning(self, 'No se pudo eliminar', str(error))
        except Exception as error:
            QMessageBox.critical(self, 'Error inesperado', str(error))

    def cargar_empleados(self, busqueda=None):
        texto = self.txt_buscar.text().strip() if busqueda is None else busqueda
        try:
            filas = self.controlador.listar(texto, self.usuario)
            self.tbl_empleados.setRowCount(0)
            for fila in filas:
                indice = self.tbl_empleados.rowCount()
                self.tbl_empleados.insertRow(indice)
                activo = 'Sí' if fila.get('esta_disponible') else 'No'
                valores = (
                    fila.get('id_empleado'), fila.get('nombre_completo', ''),
                    fila.get('correo', ''), fila.get('tipo_empleado', ''),
                    fila.get('nivel_prioridad') or '',
                    fila.get('certificacion_sanitaria') or '', activo,
                )
                for columna, valor in enumerate(valores):
                    self.tbl_empleados.setItem(indice, columna, QTableWidgetItem(str(valor or '')))
            self.tbl_empleados.clearSelection()
            self.actualizar_estado_botones()
            self.lbl_total_empleados.setText(str(len(filas)))
            self.lbl_estado.setText(
                f'{len(filas)} empleado(s) encontrado(s)' if filas else 'No hay empleados para mostrar'
            )
        except (AplicacionError, RuntimeError) as error:
            self.lbl_estado.setText('No se pudo cargar la lista')
            QMessageBox.warning(self, 'No se pudo cargar la lista', str(error))
        except Exception as error:
            QMessageBox.critical(self, 'Error inesperado', str(error))
