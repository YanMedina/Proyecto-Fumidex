# Documenta este bloque con una cadena descriptiva.
"""Carga formularios Qt Designer para clientes, empleados y órdenes."""

# Importa Path desde el módulo `pathlib`.
from pathlib import Path

# Importa uic desde el módulo `PySide6`.
from src.ui_loader import uic
# Importa QDate, QTime desde el módulo `PySide6.QtCore`.
from PySide6.QtCore import QDate, QTime, Qt
# Importa QAbstractItemView, QDialog, QHeaderView, QMainWindow, QMessageBox, QTableWidgetItem, QStackedWidget, QWidget desde el módulo `PySide6.QtWidgets`.
from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QHeaderView,
    QLabel,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

# Importa ClienteController desde el módulo `src.controllers.cliente_controller`.
from src.controllers.cliente_controller import ClienteController
# Importa DetalleOrdenController desde el módulo `src.controllers.detalle_orden_controller`.
from src.controllers.detalle_orden_controller import DetalleOrdenController
# Importa OrdenServicioController desde el módulo `src.controllers.orden_servicio_controller`.
from src.controllers.orden_servicio_controller import OrdenServicioController
# Importa ServicioController desde el módulo `src.controllers.servicio_controller`.
from src.controllers.servicio_controller import ServicioController
# Importa ServiciosListView desde el módulo `src.views.servicios_list_view`.
from src.views.servicios_list_view import ServiciosListView
# Importa ClientesListView desde el módulo `src.views.clientes_list_view`.
from src.views.clientes_list_view import ClientesListView
# Importa EmpleadosListView desde el módulo `src.views.empleados_list_view`.
from src.views.empleados_list_view import EmpleadosListView
from src.views.dashboard_view import DashboardView
from src.views.reportes_view import ReportesView
# Importa EmpleadoDialog desde el módulo `src.views.empleado_dialog`.
from src.views.empleado_dialog import EmpleadoDialog


# Define la función o método `_cargar_ui` y organiza esta operación.
def _cargar_ui(ventana, archivo):
    # Asigna a `ruta` el valor calculado en esta instrucción.
    ruta = Path(__file__).parent / 'ui' / archivo
    # Llama a `uic.loadUi` para realizar esta acción.
    uic.loadUi(str(ruta), ventana)


# Define la función o método `_mostrar_error` y organiza esta operación.
def _mostrar_error(parent, titulo, error):
    # Llama a `QMessageBox.warning` para realizar esta acción.
    QMessageBox.warning(parent, titulo, str(error))


# Define la clase `ClienteDialog`, que agrupa datos y comportamientos relacionados.
class ClienteDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Llama a `_cargar_ui` para realizar esta acción.
        _cargar_ui(self, 'frm_cliente.ui')
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = ClienteController()
        # Llama a `self.btn_guardar.clicked.connect` para realizar esta acción.
        self.btn_guardar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.controlador.registrar` para realizar esta acción.
            self.controlador.registrar(
                self.txt_documento.text().strip(),
                self.txt_razon.text().strip(),
                self.txt_direccion.text().strip() or None,
                self.txt_telefono.text().strip() or None,
                self.usuario,
            )
            # Llama a `QMessageBox.information` para realizar esta acción.
            QMessageBox.information(self, 'Listo', 'Cliente registrado.')
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except Exception as error:
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudo registrar el cliente', error)


# Define la clase `OrdenDialog`, que agrupa datos y comportamientos relacionados.
class OrdenDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Llama a `_cargar_ui` para realizar esta acción.
        _cargar_ui(self, 'frm_orden.ui')
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = OrdenServicioController()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if usuario.obtener_tipo() == 'Supervisor':
            # Llama a `self.spn_supervisor.setValue` para realizar esta acción.
            self.spn_supervisor.setValue(int(usuario.id_empleado))
            # Llama a `self.spn_supervisor.setEnabled` para realizar esta acción.
            self.spn_supervisor.setEnabled(False)
        # Llama a `self.btn_guardar.clicked.connect` para realizar esta acción.
        self.btn_guardar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.controlador.crear` para realizar esta acción.
            self.controlador.crear(
                self.txt_numero.text().strip(),
                self.spn_cliente.value(),
                self.spn_supervisor.value() or None,
                self.spn_tecnico.value() or None,
                self.usuario,
            )
            # Llama a `QMessageBox.information` para realizar esta acción.
            QMessageBox.information(self, 'Listo', 'Orden creada.')
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except Exception as error:
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudo crear la orden', error)


# Define la clase `DetalleOrdenDialog`, que agrupa datos y comportamientos relacionados.
class DetalleOrdenDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, numero=None, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Llama a `_cargar_ui` para realizar esta acción.
        _cargar_ui(self, 'frm_detalle_orden.ui')
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.controlador` el valor calculado en esta instrucción.
        self.controlador = DetalleOrdenController()
        # Asigna a `self.catalogo` el valor calculado en esta instrucción.
        self.catalogo = ServicioController()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if numero:
            # Llama a `self.txt_numero.setText` para realizar esta acción.
            self.txt_numero.setText(str(numero))
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for fila in self.catalogo.listar('', usuario):
                # Asigna a `id_servicio` el valor calculado en esta instrucción.
                id_servicio = fila.get('id_servicio')
                # Asigna a `precio` el valor calculado en esta instrucción.
                precio = float(fila.get('precio_base') or 0)
                # Llama a `self.cbx_servicio.addItem` para realizar esta acción.
                self.cbx_servicio.addItem(
                    f"{id_servicio} - {fila.get('nombre', '')}", (id_servicio, precio)
                )
            # Llama a `self.cbx_servicio.currentIndexChanged.connect` para realizar esta acción.
            self.cbx_servicio.currentIndexChanged.connect(self.actualizar_precio)
            # Llama a `self.actualizar_precio` para realizar esta acción.
            self.actualizar_precio()
        except Exception as error:
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudo cargar el catálogo', error)
        # Llama a `self.btn_agregar.clicked.connect` para realizar esta acción.
        self.btn_agregar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)

    # Define la función o método `actualizar_precio` y organiza esta operación.
    def actualizar_precio(self):
        # Asigna a `datos` el valor calculado en esta instrucción.
        datos = self.cbx_servicio.currentData()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if datos:
            # Llama a `self.spn_precio.setValue` para realizar esta acción.
            self.spn_precio.setValue(float(datos[1]))

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Asigna a `datos` el valor calculado en esta instrucción.
        datos = self.cbx_servicio.currentData()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not datos:
            # Llama a `QMessageBox.information` para realizar esta acción.
            QMessageBox.information(self, 'Sin servicios', 'No hay servicios disponibles.')
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.controlador.agregar` para realizar esta acción.
            self.controlador.agregar(
                self.txt_numero.text().strip(),
                int(datos[0]),
                self.spn_cantidad.value(),
                self.spn_precio.value(),
                self.usuario,
            )
            # Llama a `QMessageBox.information` para realizar esta acción.
            QMessageBox.information(self, 'Listo', 'Servicio agregado a la orden.')
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except Exception as error:
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudo agregar el servicio', error)


# Define la clase `AsignarPersonalDialog`, que agrupa datos y comportamientos relacionados.
class AsignarPersonalDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, ordenes, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Llama a `_cargar_ui` para realizar esta acción.
        _cargar_ui(self, 'frm_asignar_personal.ui')
        # Asigna a `self.ordenes` el valor calculado en esta instrucción.
        self.ordenes = ordenes
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Llama a `self.btn_guardar.clicked.connect` para realizar esta acción.
        self.btn_guardar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.ordenes.asignar_personal` para realizar esta acción.
            self.ordenes.asignar_personal(
                self.numero,
                self.spn_supervisor.value() or None,
                self.spn_tecnico.value() or None,
                self.usuario,
            )
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except Exception as error:
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudo asignar el personal', error)


# Define la clase `ProgramarOrdenDialog`, que agrupa datos y comportamientos relacionados.
class ProgramarOrdenDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, ordenes, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Llama a `_cargar_ui` para realizar esta acción.
        _cargar_ui(self, 'frm_programar_orden.ui')
        # Asigna a `self.ordenes` el valor calculado en esta instrucción.
        self.ordenes = ordenes
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Llama a `self.dt_fecha.setDate` para realizar esta acción.
        self.dt_fecha.setDate(QDate.currentDate())
        # Llama a `self.tm_hora.setTime` para realizar esta acción.
        self.tm_hora.setTime(QTime.currentTime())
        # Llama a `self.btn_guardar.clicked.connect` para realizar esta acción.
        self.btn_guardar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.ordenes.programar` para realizar esta acción.
            self.ordenes.programar(
                self.numero,
                self.dt_fecha.date().toString('yyyy-MM-dd'),
                self.tm_hora.time().toString('HH:mm:ss'),
                self.spn_duracion.value(),
                self.usuario,
            )
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except Exception as error:
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudo programar la orden', error)


# Define la clase `CambiarEstadoDialog`, que agrupa datos y comportamientos relacionados.
class CambiarEstadoDialog(QDialog):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, ordenes, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Llama a `_cargar_ui` para realizar esta acción.
        _cargar_ui(self, 'frm_estado_orden.ui')
        # Asigna a `self.ordenes` el valor calculado en esta instrucción.
        self.ordenes = ordenes
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Llama a `self.btn_guardar.clicked.connect` para realizar esta acción.
        self.btn_guardar.clicked.connect(self.guardar)
        # Llama a `self.btn_cancelar.clicked.connect` para realizar esta acción.
        self.btn_cancelar.clicked.connect(self.reject)

    # Define la función o método `guardar` y organiza esta operación.
    def guardar(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.ordenes.cambiar_estado` para realizar esta acción.
            self.ordenes.cambiar_estado(self.numero, self.cbx_estado.currentText(), self.usuario)
            # Llama a `self.accept` para realizar esta acción.
            self.accept()
        except Exception as error:
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudo cambiar el estado', error)


# Define la clase `OrdenesView`, que agrupa datos y comportamientos relacionados.
class OrdenesView(QWidget):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario, parent=None):
        # Llama a `super().__init__` para realizar esta acción.
        super().__init__(parent)
        # Llama a `_cargar_ui` para realizar esta acción.
        _cargar_ui(self, 'frm_ordenes.ui')
        # Asigna a `self.usuario` el valor calculado en esta instrucción.
        self.usuario = usuario
        # Asigna a `self.ordenes` el valor calculado en esta instrucción.
        self.ordenes = OrdenServicioController()
        # Asigna a `self.detalles` el valor calculado en esta instrucción.
        self.detalles = DetalleOrdenController()
        # Asigna a `self.tabla` el valor calculado en esta instrucción.
        self.tabla = self.tbl_ordenes
        # Llama a `self.tabla.setSelectionBehavior` para realizar esta acción.
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        # Llama a `self.tabla.setEditTriggers` para realizar esta acción.
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        # Llama a `self.tabla.verticalHeader().setVisible` para realizar esta acción.
        self.tabla.verticalHeader().setVisible(False)
        # Llama a `self.tabla.horizontalHeader().setSectionResizeMode` para realizar esta acción.
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # Llama a `self.btn_crear.clicked.connect` para realizar esta acción.
        self.btn_crear.clicked.connect(self.crear_orden)
        # Llama a `self.btn_detalle.clicked.connect` para realizar esta acción.
        self.btn_detalle.clicked.connect(self.agregar_detalle)
        # Llama a `self.btn_asignar.clicked.connect` para realizar esta acción.
        self.btn_asignar.clicked.connect(self.asignar_personal)
        # Llama a `self.btn_programar.clicked.connect` para realizar esta acción.
        self.btn_programar.clicked.connect(self.programar)
        # Llama a `self.btn_estado.clicked.connect` para realizar esta acción.
        self.btn_estado.clicked.connect(self.cambiar_estado)
        # Llama a `self.btn_conformidad.clicked.connect` para realizar esta acción.
        self.btn_conformidad.clicked.connect(self.confirmar_conformidad)
        # Llama a `self.btn_actualizar.clicked.connect` para realizar esta acción.
        self.btn_actualizar.clicked.connect(self.cargar)
        # Llama a `self.btn_cerrar.clicked.connect` para realizar esta acción.
        self.btn_cerrar.clicked.connect(self.close)
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if usuario.obtener_tipo() == 'Tecnico':
            # Llama a `self.setWindowTitle` para realizar esta acción.
            self.setWindowTitle('Mis órdenes asignadas')
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for boton in (
                self.btn_crear, self.btn_detalle, self.btn_asignar,
                self.btn_programar, self.btn_estado, self.btn_conformidad,
            ):
                # Llama a `boton.hide` para realizar esta acción.
                boton.hide()
            # Llama a `self.btn_cerrar.setText` para realizar esta acción.
            self.btn_cerrar.setText('Salir')
        else:
            # Llama a `self.btn_cerrar.hide` para realizar esta acción.
            self.btn_cerrar.hide()
        # Llama a `self.cargar` para realizar esta acción.
        self.cargar()

    # Define la función o método `cargar` y organiza esta operación.
    def cargar(self):
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Asigna a `filas` el valor calculado en esta instrucción.
            filas = self.ordenes.listar(self.usuario)
            # Los procedimientos devuelven una fila por cada detalle de servicio.
            # Agrupa esos detalles para que la tabla muestre una fila por orden.
            ordenes = {}
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for fila in filas:
                # Asigna a `numero` el valor calculado en esta instrucción.
                numero = fila.get('numero_orden', '')
                # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
                if numero not in ordenes:
                    # Asigna a `ordenes[numero]` el valor calculado en esta instrucción.
                    ordenes[numero] = {
                        'fila': fila,
                        'servicios': [],
                        'cantidades': [],
                    }
                # Asigna a `servicio` el valor calculado en esta instrucción.
                servicio = fila.get('servicio')
                # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
                if servicio:
                    # Llama a `ordenes[numero]['servicios'].append` para realizar esta acción.
                    ordenes[numero]['servicios'].append(str(servicio))
                    # Asigna a `cantidad` el valor calculado en esta instrucción.
                    cantidad = fila.get('cantidad')
                    # Llama a `ordenes[numero]['cantidades'].append` para realizar esta acción.
                    ordenes[numero]['cantidades'].append(
                        f'{float(cantidad):g}' if cantidad is not None else ''
                    )

            # Asigna a `agrupadas` el valor calculado en esta instrucción.
            agrupadas = list(ordenes.values())
            # Asigna a `tipo` el valor calculado en esta instrucción.
            tipo = self.usuario.obtener_tipo()
            # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
            if tipo == 'Tecnico':
                # Llama a `self.lbl_estado.setText` para realizar esta acción.
                self.lbl_estado.setText(
                    f'{len(agrupadas)} orden(es) asignada(s)' if agrupadas else 'No tienes órdenes asignadas.'
                )
            else:
                # Llama a `self.lbl_estado.setText` para realizar esta acción.
                self.lbl_estado.setText(f'{len(agrupadas)} orden(es)')
            # Llama a `self.tabla.setRowCount` para realizar esta acción.
            self.tabla.setRowCount(len(agrupadas))
            # Recorre los elementos indicados y procesa cada uno dentro del bloque.
            for indice, grupo in enumerate(agrupadas):
                # Asigna a `fila` el valor calculado en esta instrucción.
                fila = grupo['fila']
                # Asigna a `valores` el valor calculado en esta instrucción.
                valores = (
                    fila.get('numero_orden', ''),
                    fila.get('cliente', ''),
                    fila.get('estado', ''),
                    fila.get('tecnico', 'Sin asignar'),
                    ', '.join(grupo['servicios']) or 'Sin detalles',
                    ', '.join(grupo['cantidades']),
                    fila.get('total_cotizado', ''),
                )
                # Recorre los elementos indicados y procesa cada uno dentro del bloque.
                for columna, valor in enumerate(valores):
                    # Llama a `self.tabla.setItem` para realizar esta acción.
                    self.tabla.setItem(indice, columna, QTableWidgetItem(str(valor or '')))
        except Exception as error:
            # Llama a `self.lbl_estado.setText` para realizar esta acción.
            self.lbl_estado.setText('No se pudieron cargar las órdenes.')
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudieron cargar las órdenes', error)

    # Define la función o método `_numero_seleccionado` y organiza esta operación.
    def _numero_seleccionado(self):
        # Asigna a `fila` el valor calculado en esta instrucción.
        fila = self.tabla.currentRow()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if fila < 0:
            # Llama a `QMessageBox.information` para realizar esta acción.
            QMessageBox.information(self, 'Selecciona una orden', 'Selecciona una orden de la lista.')
            # Devuelve el resultado de esta función al código que la llamó.
            return None
        # Devuelve el resultado de esta función al código que la llamó.
        return self.tabla.item(fila, 0).text()

    # Define la función o método `_abrir_dialogo_orden` y organiza esta operación.
    def _abrir_dialogo_orden(self, clase):
        # Asigna a `numero` el valor calculado en esta instrucción.
        numero = self._numero_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not numero:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Asigna a `dialogo` el valor calculado en esta instrucción.
        dialogo = clase(self.ordenes, self.usuario, self)
        # Asigna a `dialogo.numero` el valor calculado en esta instrucción.
        dialogo.numero = numero
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if dialogo.exec():
            # Llama a `self.cargar` para realizar esta acción.
            self.cargar()

    # Define la función o método `crear_orden` y organiza esta operación.
    def crear_orden(self):
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if OrdenDialog(self.usuario, self).exec():
            # Llama a `self.cargar` para realizar esta acción.
            self.cargar()

    # Define la función o método `agregar_detalle` y organiza esta operación.
    def agregar_detalle(self):
        # Asigna a `numero` el valor calculado en esta instrucción.
        numero = self._numero_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not numero:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if DetalleOrdenDialog(self.usuario, numero, self).exec():
            # Llama a `self.cargar` para realizar esta acción.
            self.cargar()

    # Define la función o método `asignar_personal` y organiza esta operación.
    def asignar_personal(self):
        # Llama a `self._abrir_dialogo_orden` para realizar esta acción.
        self._abrir_dialogo_orden(AsignarPersonalDialog)

    # Define la función o método `programar` y organiza esta operación.
    def programar(self):
        # Llama a `self._abrir_dialogo_orden` para realizar esta acción.
        self._abrir_dialogo_orden(ProgramarOrdenDialog)

    # Define la función o método `cambiar_estado` y organiza esta operación.
    def cambiar_estado(self):
        # Llama a `self._abrir_dialogo_orden` para realizar esta acción.
        self._abrir_dialogo_orden(CambiarEstadoDialog)

    # Define la función o método `confirmar_conformidad` y organiza esta operación.
    def confirmar_conformidad(self):
        # Asigna a `numero` el valor calculado en esta instrucción.
        numero = self._numero_seleccionado()
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if not numero:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Asigna a `respuesta` el valor calculado en esta instrucción.
        respuesta = QMessageBox.question(
            self,
            'Confirmar conformidad',
            f'¿Confirmar la conformidad de la orden {numero}?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if respuesta != QMessageBox.StandardButton.Yes:
            # Devuelve el resultado de esta función al código que la llamó.
            return
        # Ejecuta el bloque protegido y dirige los errores a sus manejadores.
        try:
            # Llama a `self.detalles.confirmar_conformidad` para realizar esta acción.
            self.detalles.confirmar_conformidad(numero, self.usuario)
            # Llama a `self.cargar` para realizar esta acción.
            self.cargar()
        except Exception as error:
            # Llama a `_mostrar_error` para realizar esta acción.
            _mostrar_error(self, 'No se pudo confirmar la orden', error)


# Define la clase `GestionWindow`, que agrupa datos y comportamientos relacionados.
class GestionWindow(QMainWindow):
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario
        self.setWindowTitle('Sistema de Gestión de Fumidex - Arquitectura MVC + DAO')
        self.resize(1200, 780)
        self.setStyleSheet('''
            QMainWindow { background: #1e1e1e; }
            QMenuBar { background: #1e1e1e; color: #f2f2f2; }
            QMenuBar::item { padding: 6px 9px; background: transparent; }
            QMenuBar::item:selected { background: #0878d1; }
            QMenu { background: #292929; color: #f2f2f2; border: 1px solid #3c3c3c; }
            QMenu::item { padding: 6px 24px; }
            QMenu::item:selected { background: #0878d1; }
            QStackedWidget { background: #1e1e1e; }
            QWidget#inicio_fumidex { background: #1e1e1e; }
            QStatusBar { background: #252526; color: #f2f2f2; }
            QLabel#lbl_inicio_fumidex { color: #f2f2f2; font-size: 22px; font-weight: 700; }
        ''')

        # Las vistas se conservan como atributos para mantener una instancia única.
        self.clientes = ClientesListView(usuario)
        self.servicios = ServiciosListView(usuario)
        self.ordenes_view = OrdenesView(usuario)
        self.reportes = ReportesView(usuario)
        self.dashboard = DashboardView(usuario, self.crear_orden_desde_dashboard)
        self.modulos = QStackedWidget(self)
        self.inicio = QWidget(self.modulos)
        self.inicio.setObjectName('inicio_fumidex')
        inicio_layout = QVBoxLayout(self.inicio)
        mensaje_inicio = QLabel(
            'Sistema Corporativo de Fumidex — Seleccione una opción en el menú superior'
        )
        mensaje_inicio.setObjectName('lbl_inicio_fumidex')
        mensaje_inicio.setAlignment(Qt.AlignmentFlag.AlignCenter)
        inicio_layout.addWidget(mensaje_inicio)
        self.modulos.addWidget(self.inicio)
        for vista in (self.dashboard, self.clientes, self.servicios,
                      self.ordenes_view, self.reportes):
            self.modulos.addWidget(vista)
        self.empleados = None
        if usuario.obtener_tipo() == 'Administrativo':
            self.empleados = EmpleadosListView(usuario, self.crear_empleado)
            self.modulos.addWidget(self.empleados)
        self.setCentralWidget(self.modulos)

        mantenimiento = self.menuBar().addMenu('Mantenimiento')
        mantenimiento.addAction('Clientes', self.mostrar_clientes)
        mantenimiento.addAction('Servicios', self.mostrar_servicios)
        if self.empleados:
            mantenimiento.addAction('Empleados', self.mostrar_empleados)
        operaciones = self.menuBar().addMenu('Operaciones')
        operaciones.addAction('Órdenes de servicio', self.mostrar_ordenes)
        reportes_menu = self.menuBar().addMenu('Reportes')
        reportes_menu.addAction('Consulta de órdenes', self.mostrar_reportes)
        reportes_menu.addAction('Tablero Estadístico (Dashboard)', self.mostrar_dashboard)

        tipo = usuario.obtener_tipo()
        self.statusBar().showMessage(
            f'Operador: {usuario.nombre_completo} | Rol: {tipo}'
        )
        self.modulos.setCurrentWidget(self.inicio)
    def mostrar_servicios(self):
        # Llama a `self.servicios.cargar_servicios` para realizar esta acción.
        self.servicios.cargar_servicios()
        # Llama a `self.modulos.setCurrentWidget` para realizar esta acción.
        self.modulos.setCurrentWidget(self.servicios)

    # Define la función o método `mostrar_clientes` y organiza esta operación.
    def mostrar_clientes(self):
        # Llama a `self.clientes.cargar_clientes` para realizar esta acción.
        self.clientes.cargar_clientes()
        # Llama a `self.modulos.setCurrentWidget` para realizar esta acción.
        self.modulos.setCurrentWidget(self.clientes)

    # Define la función o método `mostrar_ordenes` y organiza esta operación.
    def mostrar_ordenes(self):
        # Llama a `self.ordenes_view.cargar` para realizar esta acción.
        self.ordenes_view.cargar()
        # Llama a `self.modulos.setCurrentWidget` para realizar esta acción.
        self.modulos.setCurrentWidget(self.ordenes_view)

    # Define la función o método `mostrar_empleados` y organiza esta operación.
    def mostrar_empleados(self):
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if self.empleados:
            # Llama a `self.empleados.cargar_empleados` para realizar esta acción.
            self.empleados.cargar_empleados()
            # Llama a `self.modulos.setCurrentWidget` para realizar esta acción.
            self.modulos.setCurrentWidget(self.empleados)

    # Define la función o método `crear_empleado` y organiza esta operación.
    def crear_empleado(self):
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        if EmpleadoDialog(self.usuario, parent=self).exec() and self.empleados:
            # Llama a `self.empleados.cargar_empleados` para realizar esta acción.
            self.empleados.cargar_empleados()
    def mostrar_reportes(self):
        self.reportes.cargar_reporte()
        self.modulos.setCurrentWidget(self.reportes)

    def mostrar_dashboard(self):
        self.dashboard.actualizar()
        self.modulos.setCurrentWidget(self.dashboard)

    def crear_orden_desde_dashboard(self):
        creada = OrdenDialog(self.usuario, parent=self).exec()
        if creada:
            self.ordenes_view.cargar()
        return bool(creada)
