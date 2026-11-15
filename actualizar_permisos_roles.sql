USE gestion_servicios;

-- El técnico solo recibe órdenes cuyo id_tecnico corresponde a su empleado.
DROP PROCEDURE IF EXISTS sp_buscar_usuario;
DROP PROCEDURE IF EXISTS sp_listar_ordenes_tecnico;
DROP PROCEDURE IF EXISTS sp_listar_ordenes;
DROP PROCEDURE IF EXISTS sp_listar_servicios;
DROP PROCEDURE IF EXISTS sp_listar_clientes;
DROP PROCEDURE IF EXISTS sp_eliminar_cliente;
DROP PROCEDURE IF EXISTS sp_eliminar_servicio;
DROP PROCEDURE IF EXISTS sp_crear_usuario_empleado;
DROP PROCEDURE IF EXISTS sp_listar_empleados;
DROP PROCEDURE IF EXISTS sp_actualizar_empleado;
DROP PROCEDURE IF EXISTS sp_eliminar_empleado;
DROP PROCEDURE IF EXISTS sp_servicios_por_cliente;

DELIMITER $$

CREATE PROCEDURE sp_buscar_usuario(IN p_correo VARCHAR(100))
BEGIN
  SELECT u.id_usuario, u.nombre_completo, u.correo, u.clave_acceso,
         e.id_empleado, e.tipo_empleado, e.nivel_prioridad,
         e.certificacion_sanitaria, e.esta_disponible
  FROM usuario AS u
  LEFT JOIN empleado AS e ON e.id_usuario = u.id_usuario
  WHERE u.correo = p_correo;
END$$

CREATE PROCEDURE sp_listar_clientes(IN p_busqueda VARCHAR(150))
BEGIN
  SELECT id_cliente, ruc_dni, razon_social, direccion_predio, telefono
  FROM cliente
  WHERE p_busqueda IS NULL OR TRIM(p_busqueda) = ''
     OR ruc_dni LIKE CONCAT('%', p_busqueda, '%')
     OR razon_social LIKE CONCAT('%', p_busqueda, '%')
  ORDER BY id_cliente DESC;
END$$

CREATE PROCEDURE sp_eliminar_cliente(IN p_id_cliente INT)
BEGIN
  DELETE FROM cliente WHERE id_cliente = p_id_cliente;
  IF ROW_COUNT() = 0 THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Cliente no encontrado';
  END IF;
END$$

CREATE PROCEDURE sp_actualizar_empleado(
  IN p_id_empleado INT,
  IN p_nombre VARCHAR(150),
  IN p_correo VARCHAR(100),
  IN p_tipo VARCHAR(20),
  IN p_nivel_prioridad VARCHAR(50),
  IN p_certificacion VARCHAR(100),
  IN p_disponible BOOLEAN
)
BEGIN
  DECLARE v_id_usuario INT DEFAULT NULL;
  SELECT id_usuario INTO v_id_usuario
    FROM empleado WHERE id_empleado = p_id_empleado;
  IF v_id_usuario IS NULL THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Empleado no encontrado';
  END IF;
  IF p_nombre IS NULL OR TRIM(p_nombre) = ''
     OR p_correo IS NULL OR TRIM(p_correo) = ''
     OR p_tipo NOT IN ('Tecnico','Supervisor','Administrativo') THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Datos de empleado no validos';
  END IF;
  UPDATE usuario SET nombre_completo = p_nombre, correo = p_correo
    WHERE id_usuario = v_id_usuario;
  UPDATE empleado SET tipo_empleado = p_tipo,
      nivel_prioridad = p_nivel_prioridad,
      certificacion_sanitaria = p_certificacion,
      esta_disponible = p_disponible
    WHERE id_empleado = p_id_empleado;
END$$

CREATE PROCEDURE sp_eliminar_empleado(IN p_id_empleado INT)
BEGIN
  DECLARE v_id_usuario INT DEFAULT NULL;
  SELECT id_usuario INTO v_id_usuario
    FROM empleado WHERE id_empleado = p_id_empleado;
  IF v_id_usuario IS NULL THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Empleado no encontrado';
  END IF;
  DELETE FROM empleado WHERE id_empleado = p_id_empleado;
  DELETE FROM usuario WHERE id_usuario = v_id_usuario;
END$$

CREATE PROCEDURE sp_listar_empleados(IN p_busqueda VARCHAR(150))
BEGIN
  SELECT e.id_empleado, u.nombre_completo, u.correo, e.tipo_empleado,
         e.nivel_prioridad, e.certificacion_sanitaria, e.esta_disponible
  FROM empleado AS e
  INNER JOIN usuario AS u ON u.id_usuario = e.id_usuario
  WHERE p_busqueda IS NULL OR TRIM(p_busqueda) = ''
     OR u.nombre_completo LIKE CONCAT('%', p_busqueda, '%')
     OR u.correo LIKE CONCAT('%', p_busqueda, '%')
     OR e.tipo_empleado LIKE CONCAT('%', p_busqueda, '%')
  ORDER BY e.id_empleado DESC;
END$$

CREATE PROCEDURE sp_servicios_por_cliente(IN p_id_cliente INT)
BEGIN
  SELECT o.numero_orden, o.fecha_programada, o.estado, s.nombre AS servicio,
         d.cantidad, d.precio_aplicado, d.subtotal, o.total_cotizado
  FROM orden_servicio AS o
  LEFT JOIN detalle_orden AS d ON d.numero_orden = o.numero_orden
  LEFT JOIN servicio AS s ON s.id_servicio = d.id_servicio
  WHERE o.id_cliente = p_id_cliente
  ORDER BY o.numero_orden, d.id_detalle_orden;
END$$

CREATE PROCEDURE sp_listar_servicios(IN p_busqueda VARCHAR(150))
BEGIN
  SELECT id_servicio, nombre, tipo_servicio, precio_base, unidad_medida
  FROM servicio
  WHERE p_busqueda IS NULL OR TRIM(p_busqueda) = ''
     OR nombre LIKE CONCAT('%', p_busqueda, '%')
     OR tipo_servicio LIKE CONCAT('%', p_busqueda, '%')
  ORDER BY id_servicio DESC
  LIMIT 20;
END$$

CREATE PROCEDURE sp_eliminar_servicio(IN p_id_servicio INT)
BEGIN
  DELETE FROM servicio WHERE id_servicio = p_id_servicio;
  IF ROW_COUNT() = 0 THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Servicio no encontrado';
  END IF;
END$$

CREATE PROCEDURE sp_listar_ordenes_tecnico(IN p_id_empleado INT)
BEGIN
  SELECT o.numero_orden, c.razon_social AS cliente, o.fecha_programada,
         o.estado, o.total_cotizado, e.tipo_empleado AS tipo_tecnico,
         u.nombre_completo AS tecnico, s.nombre AS servicio,
         d.cantidad, d.precio_aplicado, d.subtotal
  FROM orden_servicio AS o
  INNER JOIN cliente AS c ON c.id_cliente = o.id_cliente
  LEFT JOIN empleado AS e ON e.id_empleado = o.id_tecnico
  LEFT JOIN usuario AS u ON u.id_usuario = e.id_usuario
  LEFT JOIN detalle_orden AS d ON d.numero_orden = o.numero_orden
  LEFT JOIN servicio AS s ON s.id_servicio = d.id_servicio
  WHERE o.id_tecnico = p_id_empleado
  ORDER BY o.fecha_programada, o.numero_orden;
END$$

CREATE PROCEDURE sp_listar_ordenes()
BEGIN
  SELECT o.numero_orden, c.razon_social AS cliente, o.fecha_programada,
         o.estado, o.total_cotizado, e.tipo_empleado AS tipo_tecnico,
         u.nombre_completo AS tecnico, s.nombre AS servicio,
         d.cantidad, d.precio_aplicado, d.subtotal
  FROM orden_servicio AS o
  INNER JOIN cliente AS c ON c.id_cliente = o.id_cliente
  LEFT JOIN empleado AS e ON e.id_empleado = o.id_tecnico
  LEFT JOIN usuario AS u ON u.id_usuario = e.id_usuario
  LEFT JOIN detalle_orden AS d ON d.numero_orden = o.numero_orden
  LEFT JOIN servicio AS s ON s.id_servicio = d.id_servicio
  ORDER BY o.fecha_programada, o.numero_orden;
END$$

-- Crea la cuenta y su empleado en una sola transacción (solo para Administración).
CREATE PROCEDURE sp_crear_usuario_empleado(
  IN p_nombre VARCHAR(150),
  IN p_correo VARCHAR(100),
  IN p_hash_clave VARCHAR(255),
  IN p_tipo VARCHAR(20),
  IN p_nivel_prioridad VARCHAR(50),
  IN p_certificacion VARCHAR(100)
)
BEGIN
  DECLARE v_id_usuario INT;
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  BEGIN
    ROLLBACK;
    RESIGNAL;
  END;

  IF p_nombre IS NULL OR TRIM(p_nombre) = ''
     OR p_correo IS NULL OR TRIM(p_correo) = ''
     OR p_hash_clave IS NULL OR TRIM(p_hash_clave) = ''
     OR p_tipo NOT IN ('Tecnico','Supervisor','Administrativo') THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Datos de empleado no validos';
  END IF;

  START TRANSACTION;
  INSERT INTO usuario (nombre_completo, correo, clave_acceso)
  VALUES (p_nombre, p_correo, p_hash_clave);
  SET v_id_usuario = LAST_INSERT_ID();

  INSERT INTO empleado (
    id_usuario, tipo_empleado, nivel_prioridad,
    certificacion_sanitaria, esta_disponible
  ) VALUES (
    v_id_usuario, p_tipo, p_nivel_prioridad, p_certificacion, TRUE
  );
  COMMIT;

  SELECT v_id_usuario AS id_usuario, LAST_INSERT_ID() AS id_empleado;
END$$

DELIMITER ;
