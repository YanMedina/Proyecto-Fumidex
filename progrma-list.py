from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QDialog, QHeaderView
from PyQt6 import uic

from views.programa_form_dialog import ProgramaFormDialog
from controllers.programa_controller import ProgramaController
from exceptions.biblioteca_exceptions import BibliotecaException


class ProgramaListView(QWidget):
    """Controla la pantalla principal del Módulo de Programas."""

    def __init__(self):
        super().__init__()
        uic.loadUi("src/views/ui/frm_programa_list.ui", self)
        self._controller = ProgramaController()

        # Conexión de Eventos
        self.btn_nuevo.clicked.connect(self._on_btn_nuevo_click)
        self.tbl_programas.itemSelectionChanged.connect(self._on_tabla_seleccion)

        # 🟢 UX/UI DINÁMICO: Ajuste inteligente de columnas desde Python
        header = self.tbl_programas.horizontalHeader()
        # Columna 0 (Código): Se ajusta al tamaño del texto (pequeño)
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        # Columna 1 (Estado): Se ajusta al tamaño del texto
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        # Columna 2 (Nombre): Se estira como una liga para ocupar todo el espacio sobrante
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        # Columna 3 (Creación): Se ajusta al tamaño de la fecha

    except BibliotecaException as ex:
            QMessageBox.critical(self, "Error de Conexión", str(ex))
    except Exception as ex:
            QMessageBox.critical(self, "Error de Interfaz", f"Fallo al cargar datos: {ex}")

    def _on_tabla_seleccion(self):
        """Activa/Desactiva botones dependiendo si hay una fila seleccionada."""
        hay_seleccion = len(self.tbl_programas.selectedItems()) > 0
        self.btn_editar.setEnabled(hay_seleccion)
        self.btn_eliminar.setEnabled(hay_seleccion)

    def _on_btn_nuevo_click(self):