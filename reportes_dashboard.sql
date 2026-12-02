USE gestion_servicios;
DELIMITER $$

DROP PROCEDURE IF EXISTS sp_reporte_ordenes$$
CREATE PROCEDURE sp_reporte_ordenes(
  IN p_busqueda VARCHAR(120),
  IN p_estado VARCHAR(30),
  IN p_desde DATE,
  IN p_hasta DATE,
  IN p_solo_activas BOOLEAN
)
BEGIN
  SELECT o.numero_orden, c.razon_social AS cliente, o.fecha_programada,
         o.estado, COALESCE(u.nombre_completo, 'Sin asignar') AS tecnico,
         o.total_cotizado
  FROM orden_servicio AS o
  INNER JOIN cliente AS c ON c.id_cliente = o.id_cliente
  LEFT JOIN empleado AS e ON e.id_empleado = o.id_tecnico
  LEFT JOIN usuario AS u ON u.id_usuario = e.id_usuario
  WHERE (p_busqueda IS NULL OR TRIM(p_busqueda) = ''
         OR o.numero_orden LIKE CONCAT('%', p_busqueda, '%')
         OR c.razon_social LIKE CONCAT('%', p_busqueda, '%')
         OR u.nombre_completo LIKE CONCAT('%', p_busqueda, '%')
         OR EXISTS (
           SELECT 1 FROM detalle_orden AS d
           INNER JOIN servicio AS s ON s.id_servicio = d.id_servicio
           WHERE d.numero_orden = o.numero_orden
             AND s.nombre LIKE CONCAT('%', p_busqueda, '%')
         ))
    AND (p_estado IS NULL OR p_estado = '' OR o.estado = p_estado)
    AND (p_desde IS NULL OR o.fecha_programada >= p_desde)
    AND (p_hasta IS NULL OR o.fecha_programada <= p_hasta)
    AND (p_solo_activas = FALSE OR o.estado NOT IN ('Finalizada', 'Cancelada'))
  ORDER BY o.fecha_programada DESC, o.numero_orden DESC;
END$$

DROP PROCEDURE IF EXISTS sp_dashboard_kpis$$
CREATE PROCEDURE sp_dashboard_kpis(
  IN p_anio INT,
  IN p_estado VARCHAR(30),
  IN p_solo_activas BOOLEAN
)
BEGIN
  SELECT COUNT(*) AS total_ordenes,
         IFNULL(SUM(CASE WHEN estado NOT IN ('Finalizada', 'Cancelada') THEN 1 ELSE 0 END), 0) AS ordenes_activas,
         IFNULL(SUM(CASE WHEN estado IN ('Finalizada', 'Cancelada') THEN 1 ELSE 0 END), 0) AS ordenes_cerradas,
         IFNULL(SUM(total_cotizado), 0) AS total_cotizado
  FROM orden_servicio
  WHERE (p_anio IS NULL OR YEAR(fecha_programada) = p_anio)
    AND (p_estado IS NULL OR p_estado = '' OR estado = p_estado)
    AND (p_solo_activas = FALSE OR estado NOT IN ('Finalizada', 'Cancelada'));
END$$

DROP PROCEDURE IF EXISTS sp_dashboard_por_estado$$
CREATE PROCEDURE sp_dashboard_por_estado(
  IN p_anio INT,
  IN p_estado VARCHAR(30),
  IN p_solo_activas BOOLEAN
)
BEGIN
  SELECT estado, COUNT(*) AS cantidad
  FROM orden_servicio
  WHERE (p_anio IS NULL OR YEAR(fecha_programada) = p_anio)
    AND (p_estado IS NULL OR p_estado = '' OR estado = p_estado)
    AND (p_solo_activas = FALSE OR estado NOT IN ('Finalizada', 'Cancelada'))
  GROUP BY estado
  ORDER BY cantidad DESC, estado;
END$$

DROP PROCEDURE IF EXISTS sp_dashboard_por_mes$$
CREATE PROCEDURE sp_dashboard_por_mes(
  IN p_anio INT,
  IN p_estado VARCHAR(30),
  IN p_solo_activas BOOLEAN
)
BEGIN
  SELECT DATE_FORMAT(fecha_programada, '%b') AS mes,
         MONTH(fecha_programada) AS numero_mes,
         COUNT(*) AS cantidad
  FROM orden_servicio
  WHERE (p_anio IS NULL OR YEAR(fecha_programada) = p_anio)
    AND (p_estado IS NULL OR p_estado = '' OR estado = p_estado)
    AND (p_solo_activas = FALSE OR estado NOT IN ('Finalizada', 'Cancelada'))
    AND fecha_programada IS NOT NULL
  GROUP BY MONTH(fecha_programada), DATE_FORMAT(fecha_programada, '%b')
  ORDER BY numero_mes;
END$$
DELIMITER ;