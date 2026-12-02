"""Reportes de órdenes con filtros, exportación CSV e impresión."""

import csv
import html
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QDate, QTimer, Qt
from PySide6.QtGui import QColor, QBrush, QFont, QTextDocument
from PySide6.QtPrintSupport import QPrintPreviewDialog, QPrinter
from PySide6.QtWidgets import (
    QAbstractItemView, QCheckBox, QComboBox, QDateEdit, QFileDialog, QHeaderView,
    QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget,
)

from src.controllers.reporte_controller import ReporteController


class ReportesView(QWidget):
    """Consulta órdenes con filtros ejecutados en MySQL y ofrece salidas documentales."""

    ESTADOS = ("Pendiente", "Programada", "En proceso", "Finalizada", "Cancelada")
    COLUMNAS = ("Orden", "Cliente", "Fecha programada", "Estado", "Técnico", "Total cotizado")

    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        self.setObjectName("ReportesView")
        self.usuario = usuario
        self.controlador = ReporteController()
        self._filas = []
        self._construir_interfaz()
        self.temporizador = QTimer(self)
        self.temporizador.setSingleShot(True)
        self.temporizador.setInterval(450)
        self.temporizador.timeout.connect(self.cargar_reporte)
        self.txt_buscar.textChanged.connect(self.programar_busqueda)
        self.cbx_estado.currentIndexChanged.connect(self.programar_busqueda)
        self.chk_solo_activas.toggled.connect(self.programar_busqueda)
        self.chk_periodo.toggled.connect(self._cambiar_estado_fechas)
        self.desde.dateChanged.connect(self.programar_busqueda)
        self.hasta.dateChanged.connect(self.programar_busqueda)
        self.btn_limpiar.clicked.connect(self.limpiar_filtros)
        self.btn_exportar.clicked.connect(self.exportar_csv)
        self.btn_imprimir.clicked.connect(self.imprimir)
        self.tabla.itemSelectionChanged.connect(self.actualizar_detalle)
        self.cargar_reporte()

    def _construir_interfaz(self):
        raiz = QVBoxLayout(self)
        raiz.addWidget(QLabel("Reporte de órdenes de servicio"))
        filtros = QHBoxLayout()
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setObjectName("txt_buscar")
        self.txt_buscar.setPlaceholderText("Buscar orden, cliente, técnico o servicio")
        self.txt_buscar.setClearButtonEnabled(True)
        filtros.addWidget(self.txt_buscar, 2)
        self.cbx_estado = QComboBox()
        self.cbx_estado.setObjectName("cbx_estado")
        self.cbx_estado.addItem("Todos los estados", "")
        for estado in self.ESTADOS:
            self.cbx_estado.addItem(estado, estado)
        filtros.addWidget(self.cbx_estado)
        self.chk_periodo = QCheckBox("Filtrar fechas")
        self.chk_periodo.setObjectName("chk_periodo")
        filtros.addWidget(self.chk_periodo)
        self.desde = QDateEdit(QDate.currentDate().addMonths(-3))
        self.desde.setObjectName("dt_desde")
        self.desde.setCalendarPopup(True)
        self.desde.setDisplayFormat("yyyy-MM-dd")
        self.hasta = QDateEdit(QDate.currentDate())
        self.hasta.setObjectName("dt_hasta")
        self.hasta.setCalendarPopup(True)
        self.hasta.setDisplayFormat("yyyy-MM-dd")
        filtros.addWidget(QLabel("Desde"))
        filtros.addWidget(self.desde)
        filtros.addWidget(QLabel("Hasta"))
        filtros.addWidget(self.hasta)
        self.chk_solo_activas = QCheckBox("Solo abiertas")
        self.chk_solo_activas.setObjectName("chk_solo_activas")
        filtros.addWidget(self.chk_solo_activas)
        self.btn_limpiar = QPushButton("Limpiar filtros")
        self.btn_limpiar.setObjectName("btn_limpiar")
        filtros.addWidget(self.btn_limpiar)
        raiz.addLayout(filtros)

        self.tabla = QTableWidget(0, len(self.COLUMNAS))
        self.tabla.setObjectName("tbl_reportes")
        self.tabla.setHorizontalHeaderLabels(self.COLUMNAS)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSortingEnabled(True)
        self.tabla.horizontalHeader().setStretchLastSection(True)
        self.tabla.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.tabla.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)
        raiz.addWidget(self.tabla, 1)

        pie = QHBoxLayout()
        self.lbl_contador = QLabel("0 registros")
        self.lbl_contador.setObjectName("lbl_contador")
        self.lbl_detalle = QLabel("Selecciona una orden para ver sus detalles.")
        self.lbl_detalle.setObjectName("lbl_detalle")
        self.lbl_detalle.setWordWrap(True)
        pie.addWidget(self.lbl_contador)
        pie.addWidget(self.lbl_detalle, 1)
        self.btn_exportar = QPushButton("Exportar CSV")
        self.btn_exportar.setObjectName("btn_exportar")
        self.btn_imprimir = QPushButton("Imprimir")
        self.btn_imprimir.setObjectName("btn_imprimir")
        pie.addWidget(self.btn_exportar)
        pie.addWidget(self.btn_imprimir)
        raiz.addLayout(pie)
        self._cambiar_estado_fechas(self.chk_periodo.isChecked())

    def programar_busqueda(self, *_):
        self.temporizador.start()

    def _cambiar_estado_fechas(self, habilitado):
        self.desde.setEnabled(habilitado)
        self.hasta.setEnabled(habilitado)
        if hasattr(self, "temporizador"):
            self.programar_busqueda()

    def limpiar_filtros(self):
        controles = (self.txt_buscar, self.cbx_estado, self.chk_periodo,
                     self.desde, self.hasta, self.chk_solo_activas)
        for control in controles:
            control.blockSignals(True)
        self.txt_buscar.clear()
        self.cbx_estado.setCurrentIndex(0)
        self.chk_periodo.setChecked(False)
        self.desde.setDate(QDate.currentDate().addMonths(-3))
        self.hasta.setDate(QDate.currentDate())
        self.chk_solo_activas.setChecked(False)
        for control in controles:
            control.blockSignals(False)
        self.cargar_reporte()

    def cargar_reporte(self):
        try:
            estado = self.cbx_estado.currentData() or None
            desde = self.desde.date().toString("yyyy-MM-dd") if self.chk_periodo.isChecked() else None
            hasta = self.hasta.date().toString("yyyy-MM-dd") if self.chk_periodo.isChecked() else None
            self._filas = self.controlador.listar_ordenes(
                self.txt_buscar.text(), estado, desde, hasta, self.chk_solo_activas.isChecked()
            )
            self.tabla.setSortingEnabled(False)
            self.tabla.setRowCount(0)
            for fila in self._filas:
                indice = self.tabla.rowCount()
                self.tabla.insertRow(indice)
                valores = (
                    fila.get("numero_orden", ""), fila.get("cliente", ""),
                    fila.get("fecha_programada") or "Sin programar", fila.get("estado", ""),
                    fila.get("tecnico", "Sin asignar"), f"S/ {float(fila.get('total_cotizado') or 0):,.2f}",
                )
                for columna, valor in enumerate(valores):
                    item = QTableWidgetItem(str(valor))
                    if columna == 0:
                        item.setData(99, fila.get("numero_orden"))
                    if columna == 5:
                        item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                    self.tabla.setItem(indice, columna, item)
                if fila.get("estado") == "Cancelada":
                    estado_item = self.tabla.item(indice, 3)
                    estado_item.setForeground(QBrush(QColor("#6b7280")))
                    fuente = estado_item.font()
                    fuente.setItalic(True)
                    estado_item.setFont(fuente)
            self.tabla.setSortingEnabled(True)
            self.lbl_contador.setText(f"{len(self._filas)} registros")
            self.btn_exportar.setEnabled(bool(self._filas))
            self.btn_imprimir.setEnabled(bool(self._filas))
            self.actualizar_detalle()
        except Exception as error:
            QMessageBox.critical(self, "No se pudo cargar el reporte", str(error))

    def actualizar_detalle(self):
        fila_seleccionada = self.tabla.selectionModel().selectedRows()
        if not fila_seleccionada:
            self.lbl_detalle.setText("Selecciona una orden para ver sus detalles.")
            return
        fila = fila_seleccionada[0].row()
        orden = self.tabla.item(fila, 0).data(99)
        valores = [self.tabla.item(fila, columna).text() for columna in range(self.tabla.columnCount())]
        self.lbl_detalle.setText(
            f"Orden {orden} | Cliente: {valores[1]} | Estado: {valores[3]} | "
            f"Técnico: {valores[4]} | Fecha: {valores[2]} | Total: {valores[5]}"
        )

    def exportar_csv(self):
        if not self._filas:
            QMessageBox.information(self, "Sin registros", "No hay resultados para exportar.")
            return
        ruta, _ = QFileDialog.getSaveFileName(
            self, "Exportar reporte", "reporte_ordenes.csv", "CSV (*.csv)"
        )
        if not ruta:
            return
        if not ruta.lower().endswith(".csv"):
            ruta += ".csv"
        try:
            with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow(self.COLUMNAS)
                for fila in range(self.tabla.rowCount()):
                    escritor.writerow([
                        self.tabla.item(fila, columna).text()
                        if self.tabla.item(fila, columna) else ""
                        for columna in range(self.tabla.columnCount())
                    ])
            QMessageBox.information(self, "Exportación completada", f"Reporte guardado en:\n{ruta}")
        except OSError as error:
            QMessageBox.critical(self, "No se pudo exportar", str(error))

    def imprimir(self):
        if not self._filas:
            QMessageBox.information(self, "Sin registros", "No hay resultados para imprimir.")
            return
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        filtros = [f"Emitido: {fecha}", f"Estado: {self.cbx_estado.currentText()}"]
        if self.txt_buscar.text().strip():
            filtros.append(f"Búsqueda: {self.txt_buscar.text().strip()}")
        if self.chk_periodo.isChecked():
            filtros.append(f"Periodo: {self.desde.text()} a {self.hasta.text()}")
        filtros.append("Solo órdenes abiertas" if self.chk_solo_activas.isChecked() else "Todos los estados")
        cabeceras = "".join(f"<th>{html.escape(texto)}</th>" for texto in self.COLUMNAS)
        filas_html = []
        for fila in range(self.tabla.rowCount()):
            celdas = []
            for columna in range(self.tabla.columnCount()):
                item = self.tabla.item(fila, columna)
                celdas.append(f"<td>{html.escape(item.text() if item else '')}</td>")
            filas_html.append("<tr>" + "".join(celdas) + "</tr>")
        documento = QTextDocument()
        documento.setHtml(
            "<html><head><style>body{font-family:Arial}h1{color:#153e75}"
            "table{border-collapse:collapse;width:100%}th,td{border:1px solid #9ca3af;"
            "padding:6px;text-align:left}th{background:#e5edf7}"
            "</style></head><body><h1>Fumidex | Reporte de órdenes</h1>"
            f"<p>{html.escape(' | '.join(filtros))}</p><p>Registros: {len(self._filas)}</p>"
            f"<table><thead><tr>{cabeceras}</tr></thead><tbody>{''.join(filas_html)}</tbody></table>"
            "</body></html>"
        )
        impresora = QPrinter(QPrinter.PrinterMode.HighResolution)
        vista_previa = QPrintPreviewDialog(impresora, self)
        vista_previa.setWindowTitle("Vista previa del reporte")
        vista_previa.paintRequested.connect(documento.print)
        vista_previa.exec()
