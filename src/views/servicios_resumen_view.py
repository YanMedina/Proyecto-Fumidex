# Importa defaultdict desde el módulo `collections`.
from collections import defaultdict
# Importa Path desde el módulo `pathlib`.
from pathlib import Path

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa Qt desde el módulo `PySide6.QtCore`.
from PySide6.QtCore import Qt
# Importa QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QDialog desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QMessageBox, QTableWidgetItem, QDialog

# Importa ServicioController desde el módulo `src.controllers.servicio_controller`.
from src.controllers.servicio_controller import ServicioController


# Define la clase `ServiciosResumenView`, que agrupa datos y comportamientos relacionados.
class ServiciosResumenView(QDialog):
    # Documenta este bloque con una cadena descriptiva.
    """Resumen visual del catálogo de servicios disponible."""

    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_servicios_resumen.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = ServicioController()
        # Llama a `self.btn_cerrar.clicked.connect` para realizar esta acción.
        self.btn_cerrar.clicked.connect(self.accept)
        # Llama a `self.tbl_resumen_tipos.horizontalHeader().setSectionResizeMode` para realizar esta acción.
        self.tbl_resumen_tipos.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # Llama a `self.tbl_resumen_tipos.verticalHeader().setVisible` para realizar esta acción.
        self.tbl_resumen_tipos.verticalHeader().setVisible(False)
        # Llama a `self.tbl_resumen_tipos.setSelectionBehavior` para realizar esta acción.
        self.tbl_resumen_tipos.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        # Llama a `self.tbl_resumen_tipos.setEditTriggers` para realizar esta acción.
        self.tbl_resumen_tipos.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        # Llama a `self.cargar_resumen` para realizar esta acción.
        self.cargar_resumen()

    # Define la función o método `cargar_resumen` y organiza esta operación.
    def cargar_resumen(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `filas` el valor calculado en esta instrucción.
            filas = self.controlador.listar('', self.usuario)
            # Asigna a `precios` el valor calculado en esta instrucción.
            precios = [float(fila.get('precio_base') or 0) for fila in filas]
            # Asigna a `por_tipo` el valor calculado en esta instrucción.
            por_tipo = defaultdict(list)
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for fila in filas:
                # Asigna a `tipo` el valor calculado en esta instrucción.
                tipo = str(fila.get('tipo_servicio') or 'Sin tipo')
                # Llama a `por_tipo[tipo].append` para realizar esta acción.
                por_tipo[tipo].append(float(fila.get('precio_base') or 0))

            # Llama a `self.lbl_total.setText` para realizar esta acción.
            self.lbl_total.setText(str(len(filas)))
            # Asigna a `promedio` el valor calculado en esta instrucción.
            promedio = sum(precios) / len(precios) if precios else 0
            # Llama a `self.lbl_precio_promedio.setText` para realizar esta acción.
            self.lbl_precio_promedio.setText(f'S/ {promedio:,.2f}')
            # Llama a `self.lbl_tipos_activos.setText` para realizar esta acción.
            self.lbl_tipos_activos.setText(str(len(por_tipo)))
            # Llama a `self.lbl_alcance.setText` para realizar esta acción.
            self.lbl_alcance.setText(f'Resumen de los {len(filas)} servicios devueltos por el catálogo (máximo 20).')

            # Llama a `self.tbl_resumen_tipos.setRowCount` para realizar esta acción.
            self.tbl_resumen_tipos.setRowCount(0)
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for tipo, valores in sorted(por_tipo.items(), key=lambda par: par[0].casefold()):
                # Asigna a `fila_idx` el valor calculado en esta instrucción.
                fila_idx = self.tbl_resumen_tipos.rowCount()
                # Llama a `self.tbl_resumen_tipos.insertRow` para realizar esta acción.
                self.tbl_resumen_tipos.insertRow(fila_idx)
                # Asigna a `valores_celda` el valor calculado en esta instrucción.
                valores_celda = (tipo, str(len(valores)), f'S/ {sum(valores) / len(valores):,.2f}')
                # Recorre los elementos indicados y procesa cada uno dentro del bloque.
                for columna, texto in enumerate(valores_celda):
                    # Asigna a `item` el valor calculado en esta instrucción.
                    item = QTableWidgetItem(texto)
                    # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
                    if columna > 0:
                        # Llama a `item.setTextAlignment` para realizar esta acción.
                        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    # Llama a `self.tbl_resumen_tipos.setItem` para realizar esta acción.
                    self.tbl_resumen_tipos.setItem(fila_idx, columna, item)
        except Exception as error:
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'No se pudo generar el resumen', str(error))
            # Llama a `self.reject` para realizar esta acción.
            self.reject()
