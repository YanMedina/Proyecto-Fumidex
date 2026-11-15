from pathlib import Path

from PyQt6 import uic
from PyQt6.QtGui import QDoubleValidator
from PyQt6.QtWidgets import QDialog, QMessageBox

from src.controllers.servicio_controller import ServicioController
from src.exceptions import AplicacionError


class ServicioDialog(QDialog):
    """Formulario modal para crear o modificar un servicio de Fumidex."""

    def __init__(self, usuario, servicio=None, parent=None):
        super().__init__(parent)
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_servicios_dialog.ui'
        uic.loadUi(str(archivo_ui), self)
        self.setStyleSheet('QLineEdit, QComboBox { padding: 5px; } QPushButton { padding: 5px 10px; }')
        self.usuario = usuario
        self.controlador = ServicioController()
        self.servicio = servicio

        validador = QDoubleValidator(0.0, 99999999.99, 2, self.txt_precio_base)
        validador.setNotation(QDoubleValidator.Notation.StandardNotation)
        self.txt_precio_base.setValidator(validador)

        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)

        if servicio:
            self.lbl_titulo.setText('Editar servicio')
            self.txt_nombre.setText(str(servicio.get('nombre') or ''))
            self.cbx_tipo.setCurrentText(str(servicio.get('tipo_servicio') or 'Fumigacion'))
            self.txt_precio_base.setText(str(servicio.get('precio_base') or '0'))
            self.txt_unidad_medida.setText(str(servicio.get('unidad_medida') or ''))

    def guardar(self):
        nombre = self.txt_nombre.text().strip()
        tipo = self.cbx_tipo.currentText()
        precio_texto = self.txt_precio_base.text().strip().replace(',', '.')
        unidad = self.txt_unidad_medida.text().strip() or None

        if not nombre or not precio_texto:
            QMessageBox.warning(self, 'Datos incompletos', 'Escribe el nombre y el precio base.')
            return
        try:
            precio = float(precio_texto)
            if self.servicio:
                self.controlador.actualizar(
                    int(self.servicio['id_servicio']), nombre, tipo, precio, unidad, self.usuario
                )
                mensaje = 'El servicio se actualizó correctamente.'
            else:
                self.controlador.registrar(nombre, tipo, precio, unidad, self.usuario)
                mensaje = 'El servicio se registró correctamente.'
            QMessageBox.information(self, 'Operación completada', mensaje)
            self.accept()
        except (ValueError, AplicacionError, RuntimeError) as error:
            QMessageBox.warning(self, 'No se pudo guardar', str(error))
        except Exception as error:
            QMessageBox.critical(self, 'Error inesperado', str(error))
