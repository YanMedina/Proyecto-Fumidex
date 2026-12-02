# Importa Path desde el módulo `pathlib`.
from pathlib import Path

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QDialog, QMessageBox, QTableWidgetItem desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QDialog, QMessageBox, QTableWidgetItem

# Importa ClienteController desde el módulo `src.controllers.cliente_controller`.
from src.controllers.cliente_controller import ClienteController
# Importa ServicioController desde el módulo `src.controllers.servicio_controller`.
from src.controllers.servicio_controller import ServicioController


# Define la clase `ServiciosPorClienteDialog`, que agrupa datos y comportamientos relacionados.
class ServiciosPorClienteDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_servicios_cliente.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.clientes` el valor calculado en esta instrucción.
        self.clientes = ClienteController()
        # Asigna a `self.servicios` el valor calculado en esta instrucción.
        self.servicios = ServicioController()
        # Llama a `self.btn_cerrar.clicked.connect` para realizar esta acción.
        self.btn_cerrar.clicked.connect(self.reject)
        # Llama a `self.cbx_cliente.currentIndexChanged.connect` para realizar esta acción.
        self.cbx_cliente.currentIndexChanged.connect(self.cargar_servicios)
        # Llama a `self.tbl_detalles.horizontalHeader().setStretchLastSection` para realizar esta acción.
        self.tbl_detalles.horizontalHeader().setStretchLastSection(True)
        # Llama a `self.cargar_clientes` para realizar esta acción.
        self.cargar_clientes()

    # Define la función o método `cargar_clientes` y organiza esta operación.
    def cargar_clientes(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `filas` el valor calculado en esta instrucción.
            filas = self.clientes.listar('', self.usuario)
            # Llama a `self.cbx_cliente.clear` para realizar esta acción.
            self.cbx_cliente.clear()
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for fila in filas:
                # Asigna a `texto` el valor calculado en esta instrucción.
                texto = f"{fila.get('razon_social', '')} — {fila.get('ruc_dni', '')}"
                # Llama a `self.cbx_cliente.addItem` para realizar esta acción.
                self.cbx_cliente.addItem(texto, fila.get('id_cliente'))
            # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
            if filas:
                # Llama a `self.cargar_servicios` para realizar esta acción.
                self.cargar_servicios()
            else:
                # Llama a `self.lbl_estado.setText` para realizar esta acción.
                self.lbl_estado.setText('No hay clientes registrados.')
        except Exception as error:
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudieron cargar los clientes', str(error))

    # Define la función o método `cargar_servicios` y organiza esta operación.
    def cargar_servicios(self, *_):
        # Asigna a `id_cliente` el valor calculado en esta instrucción.
        id_cliente = self.cbx_cliente.currentData()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if id_cliente is None:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `filas` el valor calculado en esta instrucción.
            filas = self.servicios.servicios_por_cliente(int(id_cliente), self.usuario)
            # Llama a `self.tbl_detalles.setRowCount` para realizar esta acción.
            self.tbl_detalles.setRowCount(0)
            # Asigna a `orden_anterior` el valor calculado en esta instrucción.
            orden_anterior = None
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for fila in filas:
                # Asigna a `indice` el valor calculado en esta instrucción.
                indice = self.tbl_detalles.rowCount()
                # Llama a `self.tbl_detalles.insertRow` para realizar esta acción.
                self.tbl_detalles.insertRow(indice)
                # Asigna a `orden` el valor calculado en esta instrucción.
                orden = fila.get('numero_orden') or ''
                # Asigna a `fecha` el valor calculado en esta instrucción.
                fecha = fila.get('fecha_programada') or ''
                # Asigna a `valores` el valor calculado en esta instrucción.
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
                # Recorre los elementos indicados y procesa cada uno dentro del bloque.
                for columna, valor in enumerate(valores):
                    # Llama a `self.tbl_detalles.setItem` para realizar esta acción.
                    self.tbl_detalles.setItem(indice, columna, QTableWidgetItem(str(valor)))
                # Asigna a `orden_anterior` el valor calculado en esta instrucción.
                orden_anterior = orden
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText(
                f'{len(filas)} detalle(s) de servicio' if filas else 'Este cliente aún no tiene órdenes.'
            )
        except Exception as error:
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudieron cargar los servicios', str(error))
