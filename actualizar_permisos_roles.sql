-- Selecciona la base de datos para las instrucciones siguientes.
USE gestion_servicios;

-- El técnico solo recibe órdenes cuyo id_tecnico corresponde a su empleado.
DROP PROCEDURE IF EXISTS sp_buscar_usuario;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_listar_ordenes_tecnico;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_listar_ordenes;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_listar_servicios;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_listar_clientes;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_eliminar_cliente;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_eliminar_servicio;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_crear_usuario_empleado;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_listar_empleados;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_actualizar_empleado;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_eliminar_empleado;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_servicios_por_cliente;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_buscar_usuario(IN p_correo VARCHAR(100))
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
  SELECT u.id_usuario, u.nombre_completo, u.correo, u.clave_acceso, u.estado,
         e.id_empleado, e.tipo_empleado, e.nivel_prioridad,
         e.certificacion_sanitaria, e.esta_disponible
  FROM usuario AS u
  LEFT JOIN empleado AS e ON e.id_usuario = u.id_usuario
  WHERE u.correo = p_correo;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_listar_clientes(IN p_busqueda VARCHAR(150))
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
  SELECT id_cliente, ruc_dni, razon_social, direccion_predio, telefono
  FROM cliente
  WHERE p_busqueda IS NULL OR TRIM(p_busqueda) = ''
     OR ruc_dni LIKE CONCAT('%', p_busqueda, '%')
     OR razon_social LIKE CONCAT('%', p_busqueda, '%')
  ORDER BY id_cliente DESC;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_eliminar_cliente(IN p_id_cliente INT)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Elimina los registros que cumplen la condición indicada.
  DELETE FROM cliente WHERE id_cliente = p_id_cliente;
  -- Evalúa una condición dentro del procedimiento.
  IF ROW_COUNT() = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Cliente no encontrado';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_actualizar_empleado(
  IN p_id_empleado INT,
  IN p_nombre VARCHAR(150),
  IN p_correo VARCHAR(100),
  IN p_tipo VARCHAR(20),
  IN p_nivel_prioridad VARCHAR(50),
  IN p_certificacion VARCHAR(100),
  IN p_disponible BOOLEAN
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Declara una variable local del procedimiento.
  DECLARE v_id_usuario INT DEFAULT NULL;
  -- Consulta los datos requeridos de la base de datos.
  SELECT id_usuario INTO v_id_usuario
    FROM empleado WHERE id_empleado = p_id_empleado;
  -- Evalúa una condición dentro del procedimiento.
  IF v_id_usuario IS NULL THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Empleado no encontrado';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
  -- Evalúa una condición dentro del procedimiento.
  IF p_nombre IS NULL OR TRIM(p_nombre) = ''
     OR p_correo IS NULL OR TRIM(p_correo) = ''
     OR p_tipo NOT IN ('Tecnico','Supervisor','Administrativo') THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Datos de empleado no validos';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE usuario SET nombre_completo = p_nombre, correo = p_correo
    WHERE id_usuario = v_id_usuario;
  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE empleado SET tipo_empleado = p_tipo,
      nivel_prioridad = p_nivel_prioridad,
      certificacion_sanitaria = p_certificacion,
      esta_disponible = p_disponible
    WHERE id_empleado = p_id_empleado;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_eliminar_empleado(IN p_id_empleado INT)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Declara una variable local del procedimiento.
  DECLARE v_id_usuario INT DEFAULT NULL;
  -- Consulta los datos requeridos de la base de datos.
  SELECT id_usuario INTO v_id_usuario
    FROM empleado WHERE id_empleado = p_id_empleado;
  -- Evalúa una condición dentro del procedimiento.
  IF v_id_usuario IS NULL THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Empleado no encontrado';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
  -- Elimina los registros que cumplen la condición indicada.
  DELETE FROM empleado WHERE id_empleado = p_id_empleado;
  -- Elimina los registros que cumplen la condición indicada.
  DELETE FROM usuario WHERE id_usuario = v_id_usuario;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_listar_empleados(IN p_busqueda VARCHAR(150))
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
  SELECT e.id_empleado, u.nombre_completo, u.correo, e.tipo_empleado,
         e.nivel_prioridad, e.certificacion_sanitaria, e.esta_disponible
  FROM empleado AS e
  INNER JOIN usuario AS u ON u.id_usuario = e.id_usuario
  WHERE p_busqueda IS NULL OR TRIM(p_busqueda) = ''
     OR u.nombre_completo LIKE CONCAT('%', p_busqueda, '%')
     OR u.correo LIKE CONCAT('%', p_busqueda, '%')
     OR e.tipo_empleado LIKE CONCAT('%', p_busqueda, '%')
  ORDER BY e.id_empleado DESC;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_servicios_por_cliente(IN p_id_cliente INT)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
  SELECT o.numero_orden, o.fecha_programada, o.estado, s.nombre AS servicio,
         d.cantidad, d.precio_aplicado, d.subtotal, o.total_cotizado
  FROM orden_servicio AS o
  LEFT JOIN detalle_orden AS d ON d.numero_orden = o.numero_orden
  LEFT JOIN servicio AS s ON s.id_servicio = d.id_servicio
  WHERE o.id_cliente = p_id_cliente
  ORDER BY o.numero_orden, d.id_detalle_orden;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_listar_servicios(IN p_busqueda VARCHAR(150))
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
  SELECT id_servicio, nombre, tipo_servicio, precio_base, unidad_medida
  FROM servicio
  WHERE p_busqueda IS NULL OR TRIM(p_busqueda) = ''
     OR nombre LIKE CONCAT('%', p_busqueda, '%')
     OR tipo_servicio LIKE CONCAT('%', p_busqueda, '%')
  ORDER BY id_servicio DESC
  LIMIT 20;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_eliminar_servicio(IN p_id_servicio INT)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Elimina los registros que cumplen la condición indicada.
  DELETE FROM servicio WHERE id_servicio = p_id_servicio;
  -- Evalúa una condición dentro del procedimiento.
  IF ROW_COUNT() = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Servicio no encontrado';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_listar_ordenes_tecnico(IN p_id_empleado INT)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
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
-- Cierra el bloque de instrucciones indicado.
END$$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_listar_ordenes()
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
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
-- Cierra el bloque de instrucciones indicado.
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
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Declara una variable local del procedimiento.
  DECLARE v_id_usuario INT;
  -- Declara una variable local del procedimiento.
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  -- Inicia el bloque de instrucciones del procedimiento o transacción.
  BEGIN
    -- Revierte los cambios de la transacción.
    ROLLBACK;
    RESIGNAL;
  -- Cierra el bloque de instrucciones indicado.
  END;

  -- Evalúa una condición dentro del procedimiento.
  IF p_nombre IS NULL OR TRIM(p_nombre) = ''
     OR p_correo IS NULL OR TRIM(p_correo) = ''
     OR p_hash_clave IS NULL OR TRIM(p_hash_clave) = ''
     OR p_tipo NOT IN ('Tecnico','Supervisor','Administrativo') THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Datos de empleado no validos';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Inicia una transacción.
  START TRANSACTION;
  -- Agrega registros a la tabla indicada.
  INSERT INTO usuario (nombre_completo, correo, clave_acceso)
  VALUES (p_nombre, p_correo, p_hash_clave);
  -- Asigna un valor a la variable o configuración indicada.
  SET v_id_usuario = LAST_INSERT_ID();

  -- Agrega registros a la tabla indicada.
  INSERT INTO empleado (
    id_usuario, tipo_empleado, nivel_prioridad,
    certificacion_sanitaria, esta_disponible
  ) VALUES (
    v_id_usuario, p_tipo, p_nivel_prioridad, p_certificacion, TRUE
  );
  -- Confirma los cambios de la transacción.
  COMMIT;

  -- Consulta los datos requeridos de la base de datos.
  SELECT v_id_usuario AS id_usuario, LAST_INSERT_ID() AS id_empleado;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;
