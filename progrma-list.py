# Importa componentes necesarios para la ventana y el acceso a datos.
from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QDialog, QHeaderView
# Importa componentes necesarios para la ventana y el acceso a datos.
from PyQt6 import uic

# Importa componentes necesarios para la ventana y el acceso a datos.
from views.programa_form_dialog import ProgramaFormDialog
# Importa componentes necesarios para la ventana y el acceso a datos.
from controllers.programa_controller import ProgramaController
# Importa componentes necesarios para la ventana y el acceso a datos.
from exceptions.biblioteca_exceptions import BibliotecaException


# Define la clase de la ventana de listado de programas.
class ProgramaListView(QWidget):
    """Controla la pantalla principal del Módulo de Programas."""

    # Define una función para gestionar la interacción de esta ventana.
    def __init__(self):
        # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
        super().__init__()
        # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
        uic.loadUi("src/views/ui/frm_programa_list.ui", self)
        # Guarda o calcula el valor necesario para la operación de la ventana.
        self._controller = ProgramaController()

        # Conexión de Eventos
        # Conecta la señal de la interfaz con la función que la atenderá.
        self.btn_nuevo.clicked.connect(self._on_btn_nuevo_click)
        # Conecta la señal de la interfaz con la función que la atenderá.
        self.tbl_programas.itemSelectionChanged.connect(self._on_tabla_seleccion)

        # 🟢 UX/UI DINÁMICO: Ajuste inteligente de columnas desde Python
        # Guarda o calcula el valor necesario para la operación de la ventana.
        header = self.tbl_programas.horizontalHeader()
        # Columna 0 (Código): Se ajusta al tamaño del texto (pequeño)
        # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        # Columna 1 (Estado): Se ajusta al tamaño del texto
        # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        # Columna 2 (Nombre): Se estira como una liga para ocupar todo el espacio sobrante
        # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        # Columna 3 (Creación): Se ajusta al tamaño de la fecha

    # Captura este tipo de error y permite mostrarlo al usuario.
    except BibliotecaException as ex:
            # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
            QMessageBox.critical(self, "Error de Conexión", str(ex))
    # Captura este tipo de error y permite mostrarlo al usuario.
    except Exception as ex:
            # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
            QMessageBox.critical(self, "Error de Interfaz", f"Fallo al cargar datos: {ex}")

    # Define una función para gestionar la interacción de esta ventana.
    def _on_tabla_seleccion(self):
        """Activa/Desactiva botones dependiendo si hay una fila seleccionada."""
        # Guarda o calcula el valor necesario para la operación de la ventana.
        hay_seleccion = len(self.tbl_programas.selectedItems()) > 0
        # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
        self.btn_editar.setEnabled(hay_seleccion)
        # Ejecuta la llamada necesaria para inicializar o actualizar la interfaz.
        self.btn_eliminar.setEnabled(hay_seleccion)

    # Define una función para gestionar la interacción de esta ventana.
    def _on_btn_nuevo_click(self):