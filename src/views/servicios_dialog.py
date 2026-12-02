# Importa Path desde el módulo `pathlib`.
from pathlib import Path

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QDoubleValidator desde el módulo `PySide6.QtGui`.
from PySide6.QtGui import QDoubleValidator
# Importa QDialog, QMessageBox desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QDialog, QMessageBox

# Importa ServicioController desde el módulo `src.controllers.servicio_controller`.
from src.controllers.servicio_controller import ServicioController
# Importa AplicacionError desde el módulo `src.exceptions`.
from src.exceptions import AplicacionError


# Define la clase `ServicioDialog`, que agrupa datos y comportamientos relacionados.
class ServicioDialog(QDialog):
    # Documenta este bloque con una cadena descriptiva.
    """Formulario modal para crear o modificar un servicio de Fumidex."""

    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, servicio=None, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_servicios_dialog.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        self.txt_nombre.setMaxLength(150)
        self.txt_unidad_medida.setMaxLength(50)
        self.txt_precio_base.setValidator(QDoubleValidator(0.0, 99999999.99, 2, self))
        # Llama a `self.setStyleSheet` para realizar esta acción.
        self.setStyleSheet('QLineEdit, QComboBox { padding: 5px; } QPushButton { padding: 5px 10px; }')
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = ServicioController()
        # Asigna a `self.servicio` el valor calculado en esta instrucción.
        self.servicio = servicio

        # Asigna a `validador` el valor calculado en esta instrucción.
        validador = QDoubleValidator(0.0, 99999999.99, 2, self.txt_precio_base)
        # Llama a `validador.setNotation` para realizar esta acción.
        validador.setNotation(QDoubleValidator.Notation.StandardNotation)
        # Llama a `self.txt_precio_base.setValidator` para realizar esta acción.
        self.txt_precio_base.setValidator(validador)

        # Llama a `self.btn_guardar.clicked.connect` para realizar esta acción.
        self.btn_guardar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)

        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if servicio:
            # Llama a `self.lbl_titulo.setText` para realizar esta acción.
            self.lbl_titulo.setText('Editar servicio')
            # Llama a `self.txt_nombre.setText` para realizar esta acción.
            self.txt_nombre.setText(str(servicio.get('nombre') or ''))
            # Llama a `self.cbx_tipo.setCurrentText` para realizar esta acción.
            self.cbx_tipo.setCurrentText(str(servicio.get('tipo_servicio') or 'Fumigacion'))
            # Llama a `self.txt_precio_base.setText` para realizar esta acción.
            self.txt_precio_base.setText(str(servicio.get('precio_base') or '0'))
            # Llama a `self.txt_unidad_medida.setText` para realizar esta acción.
            self.txt_unidad_medida.setText(str(servicio.get('unidad_medida') or ''))

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Asigna a `nombre` el valor calculado en esta instrucción.
        nombre = self.txt_nombre.text().strip()
        # Asigna a `tipo` el valor calculado en esta instrucción.
        tipo = self.cbx_tipo.currentText()
        # Asigna a `precio_texto` el valor calculado en esta instrucción.
        precio_texto = self.txt_precio_base.text().strip().replace(',', '.')
        # Asigna a `unidad` el valor calculado en esta instrucción.
        unidad = self.txt_unidad_medida.text().strip() or None

        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not nombre or not precio_texto:
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'Datos incompletos', 'Escribe el nombre y el precio base.')
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `precio` el valor calculado en esta instrucción.
            precio = float(precio_texto)
            # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
            if self.servicio:
                # Llama a `self.controlador.actualizar` para realizar esta acción.
                self.controlador.actualizar(
                    int(self.servicio['id_servicio']), nombre, tipo, precio, unidad, self.usuario
                )
                # Asigna a `mensaje` el valor calculado en esta instrucción.
                mensaje = 'El servicio se actualizó correctamente.'
            else:
                # Llama a `self.controlador.registrar` para realizar esta acción.
                self.controlador.registrar(nombre, tipo, precio, unidad, self.usuario)
                # Asigna a `mensaje` el valor calculado en esta instrucción.
                mensaje = 'El servicio se registró correctamente.'
            # Llama a `QMessageBox.information` para realizar esta acción.
            QMessageBox.information(self, 'Operación completada', mensaje)
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except (ValueError, AplicacionError, RuntimeError) as error:
            # Llama a `QMessageBox.warning` para realizar esta acción.
            QMessageBox.warning(self, 'No se pudo guardar', str(error))
        except Exception as error:
            # Llama a `QMessageBox.critical` para realizar esta acción.
            QMessageBox.critical(self, 'Error inesperado', str(error))
