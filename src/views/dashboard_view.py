"""Tablero de órdenes con indicadores y gráficos actualizados desde MySQL."""

from datetime import date

from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QColor, QPainter
from PySide6.QtCharts import (
    QBarCategoryAxis, QBarSet, QBarSeries, QChart, QChartView,
    QPieSeries, QValueAxis,
)
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFrame, QHBoxLayout, QLabel, QPushButton,
    QVBoxLayout, QWidget,
)

from src.controllers.dashboard_controller import DashboardController


class DashboardView(QWidget):
    """Muestra KPIs, distribución por estado y órdenes programadas por mes."""

    ESTADOS = ("Pendiente", "Programada", "En proceso", "Finalizada", "Cancelada")

    def __init__(self, usuario, on_nueva_orden=None, parent=None):
        super().__init__(parent)
        self.usuario = usuario
        self.on_nueva_orden = on_nueva_orden
        self.controlador = DashboardController()
        self._construir_interfaz()
        self.cbx_anio.currentIndexChanged.connect(self.actualizar)
        self.cbx_estado.currentIndexChanged.connect(self.actualizar)
        self.chk_solo_activas.toggled.connect(self.actualizar)
        self.btn_actualizar.clicked.connect(self.actualizar)
        self.btn_nueva_orden.clicked.connect(self._crear_orden)
        self.actualizar()

    def _construir_interfaz(self):
        raiz = QVBoxLayout(self)
        encabezado = QHBoxLayout()
        encabezado.addWidget(QLabel("Tablero gerencial | Órdenes de servicio"), 1)
        self.cbx_anio = QComboBox()
        self.cbx_anio.setObjectName("cbx_anio")
        self.cbx_anio.addItem("Todos los años", None)
        for anio in range(date.today().year, date.today().year - 5, -1):
            self.cbx_anio.addItem(str(anio), anio)
        self.cbx_estado = QComboBox()
        self.cbx_estado.setObjectName("cbx_estado_dashboard")
        self.cbx_estado.addItem("Todos los estados", "")
        for estado in self.ESTADOS:
            self.cbx_estado.addItem(estado, estado)
        self.chk_solo_activas = QCheckBox("Solo órdenes abiertas")
        self.chk_solo_activas.setObjectName("chk_solo_activas_dashboard")
        self.btn_actualizar = QPushButton("Actualizar")
        self.btn_actualizar.setObjectName("btn_actualizar_dashboard")
        self.btn_nueva_orden = QPushButton("Registrar orden")
        self.btn_nueva_orden.setObjectName("btn_nueva_orden")
        encabezado.addWidget(self.cbx_anio)
        encabezado.addWidget(self.cbx_estado)
        encabezado.addWidget(self.chk_solo_activas)
        encabezado.addWidget(self.btn_actualizar)
        encabezado.addWidget(self.btn_nueva_orden)
        raiz.addLayout(encabezado)

        tarjetas = QHBoxLayout()
        self.kpi_total = self._crear_tarjeta("Total de órdenes")
        self.kpi_activas = self._crear_tarjeta("Órdenes abiertas")
        self.kpi_cerradas = self._crear_tarjeta("Órdenes cerradas")
        self.kpi_importe = self._crear_tarjeta("Importe cotizado")
        for tarjeta in (self.kpi_total, self.kpi_activas, self.kpi_cerradas, self.kpi_importe):
            tarjetas.addWidget(tarjeta)
        raiz.addLayout(tarjetas)

        graficos = QHBoxLayout()
        self.vista_torta = QChartView()
        self.vista_torta.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.vista_barras = QChartView()
        self.vista_barras.setRenderHint(QPainter.RenderHint.Antialiasing)
        graficos.addWidget(self.vista_torta, 1)
        graficos.addWidget(self.vista_barras, 1)
        raiz.addLayout(graficos, 1)
        self.lbl_estado = QLabel("Listo")
        self.lbl_estado.setObjectName("lbl_estado_dashboard")
        raiz.addWidget(self.lbl_estado)

    @staticmethod
    def _crear_tarjeta(titulo):
        tarjeta = QFrame()
        tarjeta.setFrameShape(QFrame.Shape.StyledPanel)
        tarjeta.setStyleSheet("QFrame { background: #f3f6fb; border-radius: 8px; padding: 8px; }")
        layout = QVBoxLayout(tarjeta)
        etiqueta = QLabel(titulo)
        etiqueta.setStyleSheet("color: #344054; font-size: 13px; font-weight: 600;")
        valor = QLabel("—")
        valor.setStyleSheet("font-size: 24px; font-weight: 700; color: #153e75;")
        layout.addWidget(etiqueta)
        layout.addWidget(valor)
        tarjeta.valor_kpi = valor
        return tarjeta

    def _filtros(self):
        return (
            self.cbx_anio.currentData(),
            self.cbx_estado.currentData() or None,
            self.chk_solo_activas.isChecked(),
        )

    def actualizar(self, *_):
        try:
            datos = self.controlador.cargar(*self._filtros())
            kpis = datos["kpis"]
            self.kpi_total.valor_kpi.setText(str(kpis.get("total_ordenes", 0)))
            self.kpi_activas.valor_kpi.setText(str(kpis.get("ordenes_activas", 0)))
            self.kpi_cerradas.valor_kpi.setText(str(kpis.get("ordenes_cerradas", 0)))
            self.kpi_importe.valor_kpi.setText(f"S/ {float(kpis.get('total_cotizado') or 0):,.2f}")
            self._actualizar_torta(datos["estados"])
            self._actualizar_barras(datos["meses"])
            self.lbl_estado.setText("Indicadores actualizados desde la base de datos.")
        except Exception as error:
            self.lbl_estado.setText("No se pudo actualizar el tablero.")
            self.lbl_estado.setToolTip(str(error))

    def _actualizar_torta(self, filas):
        chart = QChart()
        chart.setTitle("Órdenes por estado")
        chart.setTitleBrush(QBrush(QColor("#344054")))
        chart.setBackgroundBrush(QBrush(QColor("#ffffff")))
        chart.setPlotAreaBackgroundBrush(QBrush(QColor("#ffffff")))
        chart.setPlotAreaBackgroundVisible(True)
        serie = QPieSeries()
        for fila in filas:
            trozo = serie.append(str(fila.get("estado", "Sin estado")), int(fila.get("cantidad", 0)))
            trozo.setLabelVisible(True)
            trozo.setLabelColor(QColor("#344054"))
        if filas:
            chart.addSeries(serie)
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        chart.legend().setLabelColor(QColor("#344054"))
        chart.legend().setBackgroundVisible(False)
        self.vista_torta.setChart(chart)

    def _actualizar_barras(self, filas):
        chart = QChart()
        chart.setTitle("Órdenes programadas por mes")
        chart.setTitleBrush(QBrush(QColor("#344054")))
        chart.setBackgroundBrush(QBrush(QColor("#ffffff")))
        chart.setPlotAreaBackgroundBrush(QBrush(QColor("#ffffff")))
        chart.setPlotAreaBackgroundVisible(True)
        if filas:
            serie = QBarSeries()
            conjunto = QBarSet("Órdenes")
            categorias = []
            for fila in filas:
                categorias.append(str(fila.get("mes", "")))
                conjunto.append(int(fila.get("cantidad", 0)))
            serie.append(conjunto)
            chart.addSeries(serie)
            eje_x = QBarCategoryAxis()
            eje_x.append(categorias)
            eje_x.setLabelsBrush(QBrush(QColor("#4b5563")))
            chart.addAxis(eje_x, Qt.AlignmentFlag.AlignBottom)
            serie.attachAxis(eje_x)
            eje_y = QValueAxis()
            eje_y.setMin(0)
            eje_y.setMax(max(1, max(int(fila.get("cantidad", 0)) for fila in filas)))
            eje_y.setLabelsBrush(QBrush(QColor("#4b5563")))
            chart.addAxis(eje_y, Qt.AlignmentFlag.AlignLeft)
            serie.attachAxis(eje_y)
        chart.legend().setVisible(bool(filas))
        chart.legend().setLabelColor(QColor("#344054"))
        chart.legend().setBackgroundVisible(False)
        self.vista_barras.setChart(chart)

    def _crear_orden(self):
        if self.on_nueva_orden and self.on_nueva_orden():
            self.actualizar()
