# Importa Path desde el módulo `pathlib`.
from pathlib import Path
from PySide6.QtCore import QRegularExpression
from PySide6.QtGui import QRegularExpressionValidator

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QDialog, QMessageBox desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QDialog, QMessageBox

# Importa ClienteController desde el módulo `src.controllers.cliente_controller`.
from src.controllers.cliente_controller import ClienteController
# Importa AplicacionError desde el módulo `src.exceptions`.
from src.exceptions import AplicacionError


# Define la clase `ClienteDialog`, que agrupa datos y comportamientos relacionados.
class ClienteDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, cliente=None, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_cliente.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        self.txt_documento.setMaxLength(20)
        self.txt_razon.setMaxLength(150)
        self.txt_direccion.setMaxLength(200)
        self.txt_telefono.setMaxLength(20)
        self.txt_documento.setValidator(QRegularExpressionValidator(
            QRegularExpression(r"^(?:[0-9]{8}|[0-9]{11})$"), self
        ))
        self.txt_telefono.setValidator(QRegularExpressionValidator(
            QRegularExpression(r"^(?:\+?[0-9]{6,15})?$"), self
        ))
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.cliente` el valor calculado en esta instrucción.
        self.cliente = cliente
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = ClienteController()
        # Llama a `self.btn_guardar.clicked.connect` para realizar esta acción.
        self.btn_guardar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if cliente:
            # Llama a `self.setWindowTitle` para realizar esta acción.
            self.setWindowTitle('Editar cliente')
            # Llama a `self.txt_documento.setText` para realizar esta acción.
            self.txt_documento.setText(str(cliente.get('ruc_dni') or ''))
            self.txt_documento.setReadOnly(True)
            self.btn_guardar.setText('Actualizar')
            # Llama a `self.txt_razon.setText` para realizar esta acción.
            self.txt_razon.setText(str(cliente.get('razon_social') or ''))
            # Llama a `self.txt_direccion.setText` para realizar esta acción.
            self.txt_direccion.setText(str(cliente.get('direccion_predio') or ''))
            # Llama a `self.txt_telefono.setText` para realizar esta acción.
            self.txt_telefono.setText(str(cliente.get('telefono') or ''))

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `datos` el valor calculado en esta instrucción.
            datos = (
                self.txt_documento.text().strip(),
                self.txt_razon.text().strip(),
                self.txt_direccion.text().strip() or None,
                self.txt_telefono.text().strip() or None,
            )
            # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
            if self.cliente:
                # Llama a `self.controlador.actualizar` para realizar esta acción.
                self.controlador.actualizar(int(self.cliente['id_cliente']), *datos, usuario=self.usuario)
                # Asigna a `mensaje` el valor calculado en esta instrucción.
                mensaje = 'El cliente se actualizó correctamente.'
            else:
                # Llama a `self.controlador.registrar` para realizar esta acción.
                self.controlador.registrar(*datos, usuario=self.usuario)
                # Asigna a `mensaje` el valor calculado en esta instrucción.
                mensaje = 'El cliente se registró correctamente.'
            # Llama a `QMessageBox.information` para realizar esta acción.
            QMessageBox.information(self, 'Operación completada', mensaje)
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except (AplicacionError, RuntimeError, ValueError) as error:
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudo guardar', str(error))
        except Exception as error:
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'Error inesperado', str(error))
