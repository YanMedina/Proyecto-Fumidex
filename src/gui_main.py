# Importa los módulos sys para usarlos en este archivo.
import sys
# Importa Path desde el módulo `pathlib`.
from pathlib import Path

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QColor, QPalette desde el módulo `PySide6.QtGui`.
from PySide6.QtGui import QColor, QPalette
# Importa QApplication, QDialog, QMessageBox desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import QApplication, QDialog, QLineEdit, QMessageBox

# Importa AuthController desde el módulo `src.controllers.auth_controller`.
from src.controllers.auth_controller import AuthController
# Importa GestionWindow, OrdenesView desde el módulo `src.views.operaciones_view`.
from src.views.operaciones_view import GestionWindow, OrdenesView
from src.utils.session import SesionUsuario


# Define la clase `LoginDialog`, que agrupa datos y comportamientos relacionados.
class LoginDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, autenticacion):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__()
        # Asigna a `archivo_ui` el valor calculado en esta instrucción.
        archivo_ui = Path(__file__).parent / 'views' / 'ui' / 'frm_login.ui'
        # Llama a `uic.loadUi` para realizar esta acción.
        uic.loadUi(str(archivo_ui), self)
        # Asigna a `self.autenticacion` el valor calculado en esta instrucción.
        self.autenticacion = autenticacion
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = None
        # Llama a `self.setStyleSheet` para realizar esta acción.
        self.setStyleSheet('''
            QDialog { background: #1e1e1e; }
            QLabel { color: #f2f2f2; }
            QLabel#lbl_titulo { color: #ffffff; font-size: 21px; font-weight: 700; }
            QLabel#lbl_correo, QLabel#lbl_clave { color: #f2f2f2; font-weight: 500; }
            QLineEdit { color: #f2f2f2; background: #292929; border: 1px solid #111111; border-radius: 3px; padding: 6px 9px; }
            QLineEdit::placeholder { color: #9ca3af; }
            QLineEdit:focus { border: 1px solid #1683d8; }
            QPushButton { color: #ffffff; border: 1px solid #404040; border-radius: 3px; padding: 6px 12px; background: #555555; }
            QPushButton:hover { background: #626262; }
            QPushButton#btn_entrar { border: 1px solid #1683d8; }
            QToolButton { color: #f2f2f2; border: 1px solid #404040; border-radius: 3px; padding: 5px; background: #555555; }
            QToolButton:hover { background: #626262; }
        ''')
        # Recorre los elementos indicados y procesa cada uno dentro del bloque.
        for campo in (self.txt_correo, self.txt_clave):
            # Asigna a `paleta` el valor calculado en esta instrucción.
            paleta = campo.palette()
            # Llama a `paleta.setColor` para realizar esta acción.
            paleta.setColor(QPalette.ColorRole.Text, QColor("#f2f2f2"))
            # Llama a `paleta.setColor` para realizar esta acción.
            paleta.setColor(QPalette.ColorRole.PlaceholderText, QColor("#9ca3af"))
            # Llama a `campo.setPalette` para realizar esta acción.
            campo.setPalette(paleta)
        # Llama a `self.btn_cancelar.setText` para realizar esta acción.
        self.btn_cancelar.setText("Cancelar")
        self.btn_entrar.setText("Ingresar al Sistema")
        # Llama a `self.btn_entrar.clicked.connect` para realizar esta acción.
        self.btn_entrar.clicked.connect(self.iniciar_sesion)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)
        self.btn_ver_clave.toggled.connect(self.alternar_visibilidad_clave)
        # Llama a `self.txt_clave.returnPressed.connect` para realizar esta acción.
        self.txt_clave.returnPressed.connect(self.iniciar_sesion)
        # Llama a `self.txt_correo.setFocus` para realizar esta acción.
        self.txt_correo.setFocus()

    def alternar_visibilidad_clave(self, visible):
        modo = QLineEdit.EchoMode.Normal if visible else QLineEdit.EchoMode.Password
        self.txt_clave.setEchoMode(modo)
        self.btn_ver_clave.setText("Ocultar" if visible else "Ver")
        self.btn_ver_clave.setToolTip(
            "Ocultar contraseña" if visible else "Mostrar contraseña"
        )

    # Define la función o método `iniciar_sesion` y organiza esta operación.
    def iniciar_sesion(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `self.usuario` el valor calculado en esta instrucción.
            self.usuario = self.autenticacion.iniciar_sesion(
                self.txt_correo.text().strip(), self.txt_clave.text()
            )
            # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
            if self.usuario is None:
                # Llama a `self.lbl_error.setText` para realizar esta acción.
                self.lbl_error.setText('El correo o la contraseña no son correctos.')
                # Llama a `self.txt_clave.selectAll` para realizar esta acción.
                self.txt_clave.selectAll()
                # Llama a `self.txt_clave.setFocus` para realizar esta acción.
                self.txt_clave.setFocus()
                # Devuelve el resultado de esta función al código que la llamó.
                return
            # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
            if self.usuario.obtener_tipo() not in {'Tecnico', 'Supervisor', 'Administrativo'}:
                # Asigna a `self.usuario` el valor calculado en esta instrucción.
                self.usuario = None
                # Llama a `self.lbl_error.setText` para realizar esta acción.
                self.lbl_error.setText('Esta cuenta no tiene un rol de empleado activo.')
                # Devuelve el resultado de esta función al código que la llamó.
                return
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except Exception as error:
            # Llama a `self.lbl_error.setText` para realizar esta acción.
            self.lbl_error.setText(str(error))


# Define la función o método `main` y organiza esta operación.
def main():
    # Asigna a `app` el valor calculado en esta instrucción.
    app = QApplication(sys.argv)
    # Asigna a `auth` el valor calculado en esta instrucción.
    auth = AuthController()
    # Asigna a `acceso` el valor calculado en esta instrucción.
    acceso = LoginDialog(auth)
    # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
    if acceso.exec() != QDialog.DialogCode.Accepted:
        # Devuelve el resultado de esta función al código que la llamó.
        return 0

    sesion = SesionUsuario(acceso.usuario)
    usuario = sesion.usuario

    # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
    try:
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if sesion.tiene_rol('Tecnico'):
            # Asigna a `ventana` el valor calculado en esta instrucción.
            ventana = OrdenesView(usuario)
            # Llama a `ventana.show` para realizar esta acción.
            ventana.show()
        else:
            # Asigna a `ventana` el valor calculado en esta instrucción.
            ventana = GestionWindow(usuario)
            # Llama a `ventana.show` para realizar esta acción.
            ventana.show()
        # Devuelve el resultado de esta función al código que la llamó.
        return app.exec()
    except Exception as error:
        # Llama a `QMessageBox.critical` para realizar esta acción.
        QMessageBox.critical(None, 'No se pudo abrir la aplicación', str(error))
        # Devuelve el resultado de esta función al código que la llamó.
        return 1


# Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
if __name__ == '__main__':
    # Llama a `sys.exit` para realizar esta acción.
    sys.exit(main())



