"""Carga formularios Qt Designer para clientes, empleados y órdenes."""

from pathlib import Path

from PyQt6 import uic
from PyQt6.QtCore import QDate, QTime
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
    QStackedWidget,
    QWidget,
)

from src.controllers.cliente_controller import ClienteController
from src.controllers.detalle_orden_controller import DetalleOrdenController
from src.controllers.orden_servicio_controller import OrdenServicioController
from src.controllers.servicio_controller import ServicioController
from src.views.servicios_list_view import ServiciosListView
from src.views.clientes_list_view import ClientesListView
from src.views.empleados_list_view import EmpleadosListView
from src.views.empleado_dialog import EmpleadoDialog


def _cargar_ui(ventana, archivo):
    ruta = Path(__file__).parent / 'ui' / archivo
    uic.loadUi(str(ruta), ventana)


def _mostrar_error(parent, titulo, error):
    QMessageBox.warning(parent, titulo, str(error))


class ClienteDialog(QDialog):
    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        _cargar_ui(self, 'frm_cliente.ui')
        self.usuario = usuario
        self.controlador = ClienteController()
        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    def guardar(self):
        try:
            self.controlador.registrar(
                self.txt_documento.text().strip(),
                self.txt_razon.text().strip(),
                self.txt_direccion.text().strip() or None,
                self.txt_telefono.text().strip() or None,
                self.usuario,
            )
            QMessageBox.information(self, 'Listo', 'Cliente registrado.')
            self.accept()
        except Exception as error:
            _mostrar_error(self, 'No se pudo registrar el cliente', error)


class OrdenDialog(QDialog):
    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        _cargar_ui(self, 'frm_orden.ui')
        self.usuario = usuario
        self.controlador = OrdenServicioController()
        if usuario.obtener_tipo() == 'Supervisor':
            self.spn_supervisor.setValue(int(usuario.id_empleado))
            self.spn_supervisor.setEnabled(False)
        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    def guardar(self):
        try:
            self.controlador.crear(
                self.txt_numero.text().strip(),
                self.spn_cliente.value(),
                self.spn_supervisor.value() or None,
                self.spn_tecnico.value() or None,
                self.usuario,
            )
            QMessageBox.information(self, 'Listo', 'Orden creada.')
            self.accept()
        except Exception as error:
            _mostrar_error(self, 'No se pudo crear la orden', error)


class DetalleOrdenDialog(QDialog):
    def __init__(self, usuario, numero=None, parent=None):
        super().__init__(parent)
        _cargar_ui(self, 'frm_detalle_orden.ui')
        self.usuario = usuario
        self.controlador = DetalleOrdenController()
        self.catalogo = ServicioController()
        if numero:
            self.txt_numero.setText(str(numero))
        try:
            for fila in self.catalogo.listar('', usuario):
                id_servicio = fila.get('id_servicio')
                precio = float(fila.get('precio_base') or 0)
                self.cbx_servicio.addItem(
                    f"{id_servicio} - {fila.get('nombre', '')}", (id_servicio, precio)
                )
            self.cbx_servicio.currentIndexChanged.connect(self.actualizar_precio)
            self.actualizar_precio()
        except Exception as error:
            _mostrar_error(self, 'No se pudo cargar el catálogo', error)
        self.btn_agregar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    def actualizar_precio(self):
        datos = self.cbx_servicio.currentData()
        if datos:
            self.spn_precio.setValue(float(datos[1]))

    def guardar(self):
        datos = self.cbx_servicio.currentData()
        if not datos:
            QMessageBox.information(self, 'Sin servicios', 'No hay servicios disponibles.')
            return
        try:
            self.controlador.agregar(
                self.txt_numero.text().strip(),
                int(datos[0]),
                self.spn_cantidad.value(),
                self.spn_precio.value(),
                self.usuario,
            )
            QMessageBox.information(self, 'Listo', 'Servicio agregado a la orden.')
            self.accept()
        except Exception as error:
            _mostrar_error(self, 'No se pudo agregar el servicio', error)


class AsignarPersonalDialog(QDialog):
    def __init__(self, ordenes, usuario, parent=None):
        super().__init__(parent)
        _cargar_ui(self, 'frm_asignar_personal.ui')
        self.ordenes = ordenes
        self.usuario = usuario
        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    def guardar(self):
        try:
            self.ordenes.asignar_personal(
                self.numero,
                self.spn_supervisor.value() or None,
                self.spn_tecnico.value() or None,
                self.usuario,
            )
            self.accept()
        except Exception as error:
            _mostrar_error(self, 'No se pudo asignar el personal', error)


class ProgramarOrdenDialog(QDialog):
    def __init__(self, ordenes, usuario, parent=None):
        super().__init__(parent)
        _cargar_ui(self, 'frm_programar_orden.ui')
        self.ordenes = ordenes
        self.usuario = usuario
        self.dt_fecha.setDate(QDate.currentDate())
        self.tm_hora.setTime(QTime.currentTime())
        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    def guardar(self):
        try:
            self.ordenes.programar(
                self.numero,
                self.dt_fecha.date().toString('yyyy-MM-dd'),
                self.tm_hora.time().toString('HH:mm:ss'),
                self.spn_duracion.value(),
                self.usuario,
            )
            self.accept()
        except Exception as error:
            _mostrar_error(self, 'No se pudo programar la orden', error)


class CambiarEstadoDialog(QDialog):
    def __init__(self, ordenes, usuario, parent=None):
        super().__init__(parent)
        _cargar_ui(self, 'frm_estado_orden.ui')
        self.ordenes = ordenes
        self.usuario = usuario
        self.btn_guardar.clicked.connect(self.guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    def guardar(self):
        try:
            self.ordenes.cambiar_estado(self.numero, self.cbx_estado.currentText(), self.usuario)
            self.accept()
        except Exception as error:
            _mostrar_error(self, 'No se pudo cambiar el estado', error)


class OrdenesView(QWidget):
    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        _cargar_ui(self, 'frm_ordenes.ui')
        self.usuario = usuario
        self.ordenes = OrdenServicioController()
        self.detalles = DetalleOrdenController()
        self.tabla = self.tbl_ordenes
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.btn_crear.clicked.connect(self.crear_orden)
        self.btn_detalle.clicked.connect(self.agregar_detalle)
        self.btn_asignar.clicked.connect(self.asignar_personal)
        self.btn_programar.clicked.connect(self.programar)
        self.btn_estado.clicked.connect(self.cambiar_estado)
        self.btn_conformidad.clicked.connect(self.confirmar_conformidad)
        self.btn_actualizar.clicked.connect(self.cargar)
        self.btn_cerrar.clicked.connect(self.close)
        if usuario.obtener_tipo() == 'Tecnico':
            self.setWindowTitle('Mis órdenes asignadas')
            for boton in (
                self.btn_crear, self.btn_detalle, self.btn_asignar,
                self.btn_programar, self.btn_estado, self.btn_conformidad,
            ):
                boton.hide()
            self.btn_cerrar.setText('Salir')
        else:
            self.btn_cerrar.hide()
        self.cargar()

    def cargar(self):
        try:
            filas = self.ordenes.listar(self.usuario)
            # Los procedimientos devuelven una fila por cada detalle de servicio.
            # Agrupa esos detalles para que la tabla muestre una fila por orden.
            ordenes = {}
            for fila in filas:
                numero = fila.get('numero_orden', '')
                if numero not in ordenes:
                    ordenes[numero] = {
                        'fila': fila,
                        'servicios': [],
                        'cantidades': [],
                    }
                servicio = fila.get('servicio')
                if servicio:
                    ordenes[numero]['servicios'].append(str(servicio))
                    cantidad = fila.get('cantidad')
                    ordenes[numero]['cantidades'].append(
                        f'{float(cantidad):g}' if cantidad is not None else ''
                    )

            agrupadas = list(ordenes.values())
            tipo = self.usuario.obtener_tipo()
            if tipo == 'Tecnico':
                self.lbl_estado.setText(
                    f'{len(agrupadas)} orden(es) asignada(s)' if agrupadas else 'No tienes órdenes asignadas.'
                )
            else:
                self.lbl_estado.setText(f'{len(agrupadas)} orden(es)')
            self.tabla.setRowCount(len(agrupadas))
            for indice, grupo in enumerate(agrupadas):
                fila = grupo['fila']
                valores = (
                    fila.get('numero_orden', ''),
                    fila.get('cliente', ''),
                    fila.get('estado', ''),
                    fila.get('tecnico', 'Sin asignar'),
                    ', '.join(grupo['servicios']) or 'Sin detalles',
                    ', '.join(grupo['cantidades']),
                    fila.get('total_cotizado', ''),
                )
                for columna, valor in enumerate(valores):
                    self.tabla.setItem(indice, columna, QTableWidgetItem(str(valor or '')))
        except Exception as error:
            self.lbl_estado.setText('No se pudieron cargar las órdenes.')
            _mostrar_error(self, 'No se pudieron cargar las órdenes', error)

    def _numero_seleccionado(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.information(self, 'Selecciona una orden', 'Selecciona una orden de la lista.')
            return None
        return self.tabla.item(fila, 0).text()

    def _abrir_dialogo_orden(self, clase):
        numero = self._numero_seleccionado()
        if not numero:
            return
        dialogo = clase(self.ordenes, self.usuario, self)
        dialogo.numero = numero
        if dialogo.exec():
            self.cargar()

    def crear_orden(self):
        if OrdenDialog(self.usuario, self).exec():
            self.cargar()

    def agregar_detalle(self):
        numero = self._numero_seleccionado()
        if not numero:
            return
        if DetalleOrdenDialog(self.usuario, numero, self).exec():
            self.cargar()

    def asignar_personal(self):
        self._abrir_dialogo_orden(AsignarPersonalDialog)

    def programar(self):
        self._abrir_dialogo_orden(ProgramarOrdenDialog)

    def cambiar_estado(self):
        self._abrir_dialogo_orden(CambiarEstadoDialog)

    def confirmar_conformidad(self):
        numero = self._numero_seleccionado()
        if not numero:
            return
        respuesta = QMessageBox.question(
            self,
            'Confirmar conformidad',
            f'¿Confirmar la conformidad de la orden {numero}?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta != QMessageBox.StandardButton.Yes:
            return
        try:
            self.detalles.confirmar_conformidad(numero, self.usuario)
            self.cargar()
        except Exception as error:
            _mostrar_error(self, 'No se pudo confirmar la orden', error)


class GestionWindow(QMainWindow):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario
        self.setWindowTitle('Fumidex | Gestión')
        self.resize(1000, 700)
        self.servicios = ServiciosListView(usuario)
        self.clientes = ClientesListView(usuario)
        self.ordenes_view = OrdenesView(usuario)
        self.modulos = QStackedWidget(self)
        self.modulos.addWidget(self.clientes)
        self.modulos.addWidget(self.servicios)
        self.modulos.addWidget(self.ordenes_view)
        self.empleados = None
        if usuario.obtener_tipo() == 'Administrativo':
            self.empleados = EmpleadosListView(usuario, self.crear_empleado)
            self.modulos.addWidget(self.empleados)
        self.setCentralWidget(self.modulos)

        menu = self.menuBar().addMenu('Módulos')
        menu.addAction('Clientes', self.mostrar_clientes)
        menu.addAction('Servicios', self.mostrar_servicios)
        menu.addAction('Órdenes de servicio', self.mostrar_ordenes)
        if usuario.obtener_tipo() == 'Administrativo':
            menu.addAction('Empleados', self.mostrar_empleados)

    def mostrar_servicios(self):
        self.servicios.cargar_servicios()
        self.modulos.setCurrentWidget(self.servicios)

    def mostrar_clientes(self):
        self.clientes.cargar_clientes()
        self.modulos.setCurrentWidget(self.clientes)

    def mostrar_ordenes(self):
        self.ordenes_view.cargar()
        self.modulos.setCurrentWidget(self.ordenes_view)

    def mostrar_empleados(self):
        if self.empleados:
            self.empleados.cargar_empleados()
            self.modulos.setCurrentWidget(self.empleados)

    def crear_empleado(self):
        if EmpleadoDialog(self.usuario, parent=self).exec() and self.empleados:
            self.empleados.cargar_empleados()

