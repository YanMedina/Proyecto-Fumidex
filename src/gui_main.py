import sys
from pathlib import Path

from PyQt6 import uic
from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import QApplication, QDialog, QMessageBox

from src.controllers.auth_controller import AuthController
from src.views.operaciones_view import GestionWindow, OrdenesView


class LoginDialog(QDialog):
    def __init__(self, autenticacion):
        super().__init__()
        archivo_ui = Path(__file__).parent / 'views' / 'ui' / 'frm_login.ui'
        uic.loadUi(str(archivo_ui), self)
        self.autenticacion = autenticacion
        self.usuario = None
        self.setStyleSheet('''
            QDialog { background: #f4f6f8; }
            QLabel#lbl_titulo { color: #202b3c; font-size: 22px; font-weight: 600; }
            QLabel#lbl_subtitulo { color: #687386; font-size: 13px; }
            QLabel#lbl_correo, QLabel#lbl_clave { color: #344054; font-weight: 500; }
            QLineEdit { color: #202b3c; background: white; border: 1px solid #cbd3df; border-radius: 6px; padding: 8px 10px; }
            QLineEdit::placeholder { color: #687386; }
            QLineEdit:focus { border: 2px solid #3b82f6; }
            QPushButton { color: #344054; border: 1px solid #cbd3df; border-radius: 6px; padding: 8px 14px; background: white; }
            QPushButton#btn_cancelar { color: #344054; }
            QPushButton#btn_entrar { background: #2563eb; color: white; border: none; font-weight: 600; }
            QPushButton#btn_entrar:hover { background: #1d4ed8; }
        ''')
        for campo in (self.txt_correo, self.txt_clave):
            paleta = campo.palette()
            paleta.setColor(QPalette.ColorRole.Text, QColor("#202b3c"))
            paleta.setColor(QPalette.ColorRole.PlaceholderText, QColor("#687386"))
            campo.setPalette(paleta)
        self.btn_cancelar.setText("Salir")
        self.btn_entrar.clicked.connect(self.iniciar_sesion)
        self.btn_cancelar.clicked.connect(self.reject)
        self.txt_clave.returnPressed.connect(self.iniciar_sesion)
        self.txt_correo.setFocus()

    def iniciar_sesion(self):
        try:
            self.usuario = self.autenticacion.iniciar_sesion(
                self.txt_correo.text().strip(), self.txt_clave.text()
            )
            if self.usuario is None:
                self.lbl_error.setText('El correo o la contraseña no son correctos.')
                self.txt_clave.selectAll()
                self.txt_clave.setFocus()
                return
            if self.usuario.obtener_tipo() not in {'Tecnico', 'Supervisor', 'Administrativo'}:
                self.usuario = None
                self.lbl_error.setText('Esta cuenta no tiene un rol de empleado activo.')
                return
            self.accept()
        except Exception as error:
            self.lbl_error.setText(str(error))


def main():
    app = QApplication(sys.argv)
    auth = AuthController()
    acceso = LoginDialog(auth)
    if acceso.exec() != QDialog.DialogCode.Accepted:
        return 0

    try:
        if acceso.usuario.obtener_tipo() == 'Tecnico':
            ventana = OrdenesView(acceso.usuario)
            ventana.show()
        else:
            ventana = GestionWindow(acceso.usuario)
            ventana.show()
        return app.exec()
    except Exception as error:
        QMessageBox.critical(None, 'No se pudo abrir la aplicación', str(error))
        return 1


if __name__ == '__main__':
    sys.exit(main())



