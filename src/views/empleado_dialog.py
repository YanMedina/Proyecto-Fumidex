# Importa Path desde el módulo `pathlib`.
from pathlib import Path
from PySide6.QtCore import QRegularExpression
from PySide6.QtGui import QRegularExpressionValidator

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QDialog, QMessageBox desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QDialog, QMessageBox

# Importa AuthController desde el módulo `src.controllers.auth_controller`.
from src.controllers.auth_controller import AuthController
# Importa EmpleadoController desde el módulo `src.controllers.empleado_controller`.
from src.controllers.empleado_controller import EmpleadoController
# Importa AplicacionError desde el módulo `src.exceptions`.
from src.exceptions import AplicacionError


# Define la clase `EmpleadoDialog`, que agrupa datos y comportamientos relacionados.
class EmpleadoDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, empleado=None, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'ui' / 'frm_empleado.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        self.txt_nombre.setMaxLength(150)
        self.txt_correo.setMaxLength(100)
        self.txt_correo.setValidator(QRegularExpressionValidator(
            QRegularExpression(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"), self
        ))
        self.txt_nivel.setMaxLength(50)
        self.txt_certificacion.setMaxLength(100)
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.empleado` el valor calculado en esta instrucción.
        self.empleado = empleado
        # Asigna a `self.auth` el valor calculado en esta instrucción.
        self.auth = AuthController()
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = EmpleadoController()
        # Llama a `self.btn_guardar.clicked.connect` para realizar esta acción.
        self.btn_guardar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)

        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if empleado:
            # Llama a `self.setWindowTitle` para realizar esta acción.
            self.setWindowTitle('Editar empleado')
            # Llama a `self.lbl_clave.hide` para realizar esta acción.
            self.lbl_clave.hide()
            # Llama a `self.txt_clave.hide` para realizar esta acción.
            self.txt_clave.hide()
            # Llama a `self.txt_nombre.setText` para realizar esta acción.
            self.txt_nombre.setText(str(empleado.get('nombre_completo') or ''))
            # Llama a `self.txt_correo.setText` para realizar esta acción.
            self.txt_correo.setText(str(empleado.get('correo') or ''))
            self.txt_correo.setReadOnly(True)
            self.btn_guardar.setText('Actualizar')
            # Llama a `self.cbx_rol.setCurrentText` para realizar esta acción.
            self.cbx_rol.setCurrentText(str(empleado.get('tipo_empleado') or 'Tecnico'))
            # Llama a `self.txt_nivel.setText` para realizar esta acción.
            self.txt_nivel.setText(str(empleado.get('nivel_prioridad') or ''))
            # Llama a `self.txt_certificacion.setText` para realizar esta acción.
            self.txt_certificacion.setText(str(empleado.get('certificacion_sanitaria') or ''))
            # Llama a `self.chk_disponible.setChecked` para realizar esta acción.
            self.chk_disponible.setChecked(bool(empleado.get('esta_disponible')))
        else:
            # Llama a `self.lbl_disponible.hide` para realizar esta acción.
            self.lbl_disponible.hide()
            # Llama a `self.chk_disponible.hide` para realizar esta acción.
            self.chk_disponible.hide()

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Asigna a `nombre` el valor calculado en esta instrucción.
        nombre = self.txt_nombre.text().strip()
        # Asigna a `correo` el valor calculado en esta instrucción.
        correo = self.txt_correo.text().strip()
        # Asigna a `nivel` el valor calculado en esta instrucción.
        nivel = self.txt_nivel.text().strip() or None
        # Asigna a `certificacion` el valor calculado en esta instrucción.
        certificacion = self.txt_certificacion.text().strip() or None
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
            if self.empleado:
                # Llama a `self.controlador.actualizar` para realizar esta acción.
                self.controlador.actualizar(
                    int(self.empleado['id_empleado']), nombre, correo,
                    self.cbx_rol.currentText(), nivel, certificacion,
                    self.chk_disponible.isChecked(), self.usuario,
                )
                # Asigna a `mensaje` el valor calculado en esta instrucción.
                mensaje = 'Los datos del empleado se actualizaron correctamente.'
            else:
                # Llama a `self.auth.registrar_empleado_completo` para realizar esta acción.
                self.auth.registrar_empleado_completo(
                    nombre, correo, self.txt_clave.text(), self.cbx_rol.currentText(),
                    nivel, certificacion, self.usuario,
                )
                # Asigna a `mensaje` el valor calculado en esta instrucción.
                mensaje = 'El empleado se registró correctamente.'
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
