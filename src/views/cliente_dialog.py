from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QDialog, QMessageBox

from src.controllers.cliente_controller import ClienteController
from src.exceptions import AplicacionError


class ClienteDialog(QDialog):
    def __init__(self, usuario, cliente=None, parent=None):
        super().__init__(parent)
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_cliente.ui'
        uic.loadUi(str(archivo_ui), self)
        self.usuario = usuario
        self.cliente = cliente
        self.controlador = ClienteController()
        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)
        if cliente:
            self.setWindowTitle('Editar cliente')
            self.txt_documento.setText(str(cliente.get('ruc_dni') or ''))
            self.txt_razon.setText(str(cliente.get('razon_social') or ''))
            self.txt_direccion.setText(str(cliente.get('direccion_predio') or ''))
            self.txt_telefono.setText(str(cliente.get('telefono') or ''))

    def guardar(self):
        try:
            datos = (
                self.txt_documento.text().strip(),
                self.txt_razon.text().strip(),
                self.txt_direccion.text().strip() or None,
                self.txt_telefono.text().strip() or None,
            )
            if self.cliente:
                self.controlador.actualizar(int(self.cliente['id_cliente']), *datos, usuario=self.usuario)
                mensaje = 'El cliente se actualizó correctamente.'
            else:
                self.controlador.registrar(*datos, usuario=self.usuario)
                mensaje = 'El cliente se registró correctamente.'
            QMessageBox.information(self, 'Operación completada', mensaje)
            self.accept()
        except (AplicacionError, RuntimeError, ValueError) as error:
            QMessageBox.warning(self, 'No se pudo guardar', str(error))
        except Exception as error:
            QMessageBox.critical(self, 'Error inesperado', str(error))
