"""Adaptador PySide6 para cargar formularios Qt Designer en vistas existentes."""

from PySide6.QtCore import QFile, QIODevice, QObject, Qt
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QMainWindow, QVBoxLayout


class _UicCompat:
    """Conserva la interfaz uic.loadUi usando el cargador oficial de PySide6."""

    @staticmethod
    def loadUi(path, baseinstance):
        archivo = QFile(str(path))
        if not archivo.open(QIODevice.OpenModeFlag.ReadOnly):
            raise OSError(f"No se pudo abrir el formulario: {path}")
        try:
            formulario = QUiLoader().load(archivo, baseinstance)
        finally:
            archivo.close()
        if formulario is None:
            raise RuntimeError(f"No se pudo cargar el formulario: {path}")

        titulo = formulario.windowTitle()
        formulario.setWindowFlags(Qt.WindowType.Widget)
        if isinstance(baseinstance, QMainWindow):
            baseinstance.setCentralWidget(formulario)
        else:
            contenedor = baseinstance.layout()
            if contenedor is None:
                contenedor = QVBoxLayout(baseinstance)
                contenedor.setContentsMargins(0, 0, 0, 0)
            contenedor.addWidget(formulario)
        if titulo:
            baseinstance.setWindowTitle(titulo)

        for objeto in formulario.findChildren(QObject):
            nombre = objeto.objectName()
            if nombre and not hasattr(baseinstance, nombre):
                setattr(baseinstance, nombre, objeto)
        return formulario


uic = _UicCompat()