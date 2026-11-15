from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QDialog, QMessageBox

from src.controllers.auth_controller import AuthController
from src.controllers.empleado_controller import EmpleadoController
from src.exceptions import AplicacionError


class EmpleadoDialog(QDialog):
    def __init__(self, usuario, empleado=None, parent=None):
        super().__init__(parent)
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_empleado.ui'
        uic.loadUi(str(archivo_ui), self)
        self.usuario = usuario
        self.empleado = empleado
        self.auth = AuthController()
        self.controlador = EmpleadoController()
        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)

        if empleado:
            self.setWindowTitle('Editar empleado')
            self.lbl_clave.hide()
            self.txt_clave.hide()
            self.txt_nombre.setText(str(empleado.get('nombre_completo') or ''))
            self.txt_correo.setText(str(empleado.get('correo') or ''))
            self.cbx_rol.setCurrentText(str(empleado.get('tipo_empleado') or 'Tecnico'))
            self.txt_nivel.setText(str(empleado.get('nivel_prioridad') or ''))
            self.txt_certificacion.setText(str(empleado.get('certificacion_sanitaria') or ''))
            self.chk_disponible.setChecked(bool(empleado.get('esta_disponible')))
        else:
            self.lbl_disponible.hide()
            self.chk_disponible.hide()

    def guardar(self):
        nombre = self.txt_nombre.text().strip()
        correo = self.txt_correo.text().strip()
        nivel = self.txt_nivel.text().strip() or None
        certificacion = self.txt_certificacion.text().strip() or None
        try:
            if self.empleado:
                self.controlador.actualizar(
                    int(self.empleado['id_empleado']), nombre, correo,
                    self.cbx_rol.currentText(), nivel, certificacion,
                    self.chk_disponible.isChecked(), self.usuario,
                )
                mensaje = 'Los datos del empleado se actualizaron correctamente.'
            else:
                self.auth.registrar_empleado_completo(
                    nombre, correo, self.txt_clave.text(), self.cbx_rol.currentText(),
                    nivel, certificacion, self.usuario,
                )
                mensaje = 'El empleado se registró correctamente.'
            QMessageBox.information(self, 'Operación completada', mensaje)
            self.accept()
        except (AplicacionError, RuntimeError, ValueError) as error:
            QMessageBox.warning(self, 'No se pudo guardar', str(error))
        except Exception as error:
            QMessageBox.critical(self, 'Error inesperado', str(error))
