-- Crea el objeto de base de datos indicado.
CREATE DATABASE gestion_servicios
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

-- Selecciona la base de datos para las instrucciones siguientes.
USE gestion_servicios;

-- TABLAS

CREATE TABLE usuario (
  id_usuario INT NOT NULL AUTO_INCREMENT,
  nombre_completo VARCHAR(150) NOT NULL,
  correo VARCHAR(100) NOT NULL,
  clave_acceso VARCHAR(255) NOT NULL,
  estado ENUM('Activo','Inactivo') NOT NULL DEFAULT 'Activo',
  PRIMARY KEY (id_usuario),
  UNIQUE KEY uq_usuario_correo (correo)
) ENGINE=InnoDB;

-- Crea el objeto de base de datos indicado.
CREATE TABLE cliente (
  id_cliente INT NOT NULL AUTO_INCREMENT,
  ruc_dni VARCHAR(20) NOT NULL,
  razon_social VARCHAR(150) NOT NULL,
  direccion_predio VARCHAR(200),
  telefono VARCHAR(20),
  PRIMARY KEY (id_cliente),
  UNIQUE KEY uq_cliente_documento (ruc_dni)
) ENGINE=InnoDB;

-- Crea el objeto de base de datos indicado.
CREATE TABLE empleado (
  id_empleado INT NOT NULL AUTO_INCREMENT,
  id_usuario INT NOT NULL,
  tipo_empleado ENUM('Tecnico','Supervisor','Administrativo') NOT NULL,
  nivel_prioridad VARCHAR(50),
  certificacion_sanitaria VARCHAR(100),
  esta_disponible BOOLEAN NOT NULL DEFAULT TRUE,
  PRIMARY KEY (id_empleado),
  UNIQUE KEY uq_empleado_usuario (id_usuario),
  CONSTRAINT fk_empleado_usuario
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario)
    ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

-- Crea el objeto de base de datos indicado.
CREATE TABLE servicio (
  id_servicio INT NOT NULL AUTO_INCREMENT,
  nombre VARCHAR(150) NOT NULL,
  tipo_servicio ENUM('Fumigacion','Limpieza','Mantenimiento','Otros') NOT NULL,
  precio_base DECIMAL(10,2) NOT NULL,
  unidad_medida VARCHAR(50),
  PRIMARY KEY (id_servicio),
  CONSTRAINT chk_servicio_precio CHECK (precio_base >= 0)
) ENGINE=InnoDB;

-- Crea el objeto de base de datos indicado.
CREATE TABLE orden_servicio (
  numero_orden VARCHAR(50) NOT NULL,
  id_cliente INT NOT NULL,
  id_supervisor INT NULL,
  id_tecnico INT NULL,
  fecha_programada DATE NULL,
  hora_inicio TIME NULL,
  tiempo_estimado_horas DECIMAL(6,2) NULL,
  tiempo_real_horas DECIMAL(6,2) NULL,
  estado ENUM('Pendiente','Programada','En proceso','Finalizada','Cancelada')
    NOT NULL DEFAULT 'Pendiente',
  total_cotizado DECIMAL(10,2) NOT NULL DEFAULT 0,
  firma_cliente_conforme BOOLEAN NOT NULL DEFAULT FALSE,
  PRIMARY KEY (numero_orden),
  KEY ix_orden_cliente (id_cliente),
  KEY ix_orden_supervisor (id_supervisor),
  KEY ix_orden_tecnico (id_tecnico),
  CONSTRAINT fk_orden_cliente
    FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente)
    ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT fk_orden_supervisor
    FOREIGN KEY (id_supervisor) REFERENCES empleado(id_empleado)
    ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT fk_orden_tecnico
    FOREIGN KEY (id_tecnico) REFERENCES empleado(id_empleado)
    ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT chk_orden_tiempos CHECK (
    (tiempo_estimado_horas IS NULL OR tiempo_estimado_horas >= 0)
    AND (tiempo_real_horas IS NULL OR tiempo_real_horas >= 0)
  ),
  CONSTRAINT chk_orden_total CHECK (total_cotizado >= 0)
) ENGINE=InnoDB;

-- Crea el objeto de base de datos indicado.
CREATE TABLE detalle_orden (
  id_detalle_orden INT NOT NULL AUTO_INCREMENT,
  numero_orden VARCHAR(50) NOT NULL,
  id_servicio INT NOT NULL,
  cantidad DECIMAL(10,2) NOT NULL,
  precio_aplicado DECIMAL(10,2) NOT NULL,
  subtotal DECIMAL(10,2) NOT NULL,
  PRIMARY KEY (id_detalle_orden),
  UNIQUE KEY uq_detalle_orden_servicio (numero_orden, id_servicio),
  CONSTRAINT fk_detalle_orden
    FOREIGN KEY (numero_orden) REFERENCES orden_servicio(numero_orden)
    ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_detalle_servicio
    FOREIGN KEY (id_servicio) REFERENCES servicio(id_servicio)
    ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT chk_detalle_orden_valores CHECK (
    cantidad > 0 AND precio_aplicado >= 0 AND subtotal >= 0
  )
) ENGINE=InnoDB;

-- PROCEDIMIENTOS ALMACENADOS

USE gestion_servicios;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_buscar_usuario(IN p_correo VARCHAR(100))
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
  SELECT id_usuario, nombre_completo, correo, clave_acceso
  FROM usuario
  WHERE correo = p_correo;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_crear_usuario(
  IN p_nombre VARCHAR(150),
  IN p_correo VARCHAR(100),
  IN p_hash_clave VARCHAR(255)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_nombre IS NULL OR TRIM(p_nombre) = ''
     OR p_correo IS NULL OR TRIM(p_correo) = ''
     OR p_hash_clave IS NULL OR TRIM(p_hash_clave) = '' THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Complete los datos del usuario';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Agrega registros a la tabla indicada.
  INSERT INTO usuario (nombre_completo, correo, clave_acceso)
  VALUES (p_nombre, p_correo, p_hash_clave);

  -- Consulta los datos requeridos de la base de datos.
  SELECT LAST_INSERT_ID() AS id_usuario;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_crear_empleado(
  IN p_id_usuario INT,
  IN p_tipo VARCHAR(20),
  IN p_nivel_prioridad VARCHAR(50),
  IN p_certificacion VARCHAR(100),
  IN p_disponible BOOLEAN
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_tipo IS NULL
     OR p_tipo NOT IN ('Tecnico','Supervisor','Administrativo') THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Tipo de empleado no valido';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Agrega registros a la tabla indicada.
  INSERT INTO empleado (
    id_usuario,
    tipo_empleado,
    nivel_prioridad,
    certificacion_sanitaria,
    esta_disponible
  )
  VALUES (
    p_id_usuario,
    p_tipo,
    p_nivel_prioridad,
    p_certificacion,
    COALESCE(p_disponible, TRUE)
  );

  -- Consulta los datos requeridos de la base de datos.
  SELECT LAST_INSERT_ID() AS id_empleado;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_crear_cliente(
  IN p_ruc_dni VARCHAR(20),
  IN p_razon_social VARCHAR(150),
  IN p_direccion VARCHAR(200),
  IN p_telefono VARCHAR(20)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_ruc_dni IS NULL OR TRIM(p_ruc_dni) = ''
     OR p_razon_social IS NULL OR TRIM(p_razon_social) = '' THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Documento y razon social son obligatorios';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Agrega registros a la tabla indicada.
  INSERT INTO cliente (
    ruc_dni, razon_social, direccion_predio, telefono
  )
  VALUES (
    p_ruc_dni, p_razon_social, p_direccion, p_telefono
  );

  -- Consulta los datos requeridos de la base de datos.
  SELECT LAST_INSERT_ID() AS id_cliente;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_actualizar_cliente(
  IN p_id_cliente INT,
  IN p_ruc_dni VARCHAR(20),
  IN p_razon_social VARCHAR(150),
  IN p_direccion VARCHAR(200),
  IN p_telefono VARCHAR(20)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE cliente
  -- Asigna un valor a la variable o configuración indicada.
  SET ruc_dni = p_ruc_dni,
      razon_social = p_razon_social,
      direccion_predio = p_direccion,
      telefono = p_telefono
  WHERE id_cliente = p_id_cliente;

  -- Evalúa una condición dentro del procedimiento.
  IF ROW_COUNT() = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Cliente no encontrado o sin cambios';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_crear_servicio(
  IN p_nombre VARCHAR(150),
  IN p_tipo VARCHAR(30),
  IN p_precio DECIMAL(10,2),
  IN p_unidad VARCHAR(50)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_tipo IS NULL
     OR p_tipo NOT IN ('Fumigacion','Limpieza','Mantenimiento','Otros')
     OR p_nombre IS NULL OR TRIM(p_nombre) = ''
     OR p_precio IS NULL OR p_precio < 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Datos del servicio no validos';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Agrega registros a la tabla indicada.
  INSERT INTO servicio (nombre, tipo_servicio, precio_base, unidad_medida)
  VALUES (p_nombre, p_tipo, p_precio, p_unidad);

  -- Consulta los datos requeridos de la base de datos.
  SELECT LAST_INSERT_ID() AS id_servicio;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_actualizar_servicio(
  IN p_id_servicio INT,
  IN p_nombre VARCHAR(150),
  IN p_tipo VARCHAR(30),
  IN p_precio DECIMAL(10,2),
  IN p_unidad VARCHAR(50)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_nombre IS NULL OR TRIM(p_nombre) = ''
     OR p_tipo IS NULL
     OR p_tipo NOT IN ('Fumigacion','Limpieza','Mantenimiento','Otros')
     OR p_precio IS NULL OR p_precio < 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Datos del servicio no validos';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE servicio
  -- Asigna un valor a la variable o configuración indicada.
  SET nombre = p_nombre,
      tipo_servicio = p_tipo,
      precio_base = p_precio,
      unidad_medida = p_unidad
  WHERE id_servicio = p_id_servicio;

  -- Evalúa una condición dentro del procedimiento.
  IF ROW_COUNT() = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Servicio no encontrado o sin cambios';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_crear_orden(
  IN p_numero_orden VARCHAR(50),
  IN p_id_cliente INT,
  IN p_id_supervisor INT,
  IN p_id_tecnico INT
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_numero_orden IS NULL OR TRIM(p_numero_orden) = '' THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Numero de orden obligatorio';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Evalúa una condición dentro del procedimiento.
  IF p_id_supervisor IS NOT NULL
     AND (SELECT COUNT(*) FROM empleado
          WHERE id_empleado = p_id_supervisor
            AND tipo_empleado = 'Supervisor') = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'El empleado no es supervisor';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Evalúa una condición dentro del procedimiento.
  IF p_id_tecnico IS NOT NULL
     AND (SELECT COUNT(*) FROM empleado
          WHERE id_empleado = p_id_tecnico
            AND tipo_empleado = 'Tecnico') = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'El empleado no es tecnico';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Agrega registros a la tabla indicada.
  INSERT INTO orden_servicio (
    numero_orden, id_cliente, id_supervisor, id_tecnico
  )
  VALUES (
    p_numero_orden, p_id_cliente, p_id_supervisor, p_id_tecnico
  );
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_asignar_personal_orden(
  IN p_numero_orden VARCHAR(50),
  IN p_id_supervisor INT,
  IN p_id_tecnico INT
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_id_supervisor IS NOT NULL
     AND (SELECT COUNT(*) FROM empleado
          WHERE id_empleado = p_id_supervisor
            AND tipo_empleado = 'Supervisor') = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'El empleado no es supervisor';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Evalúa una condición dentro del procedimiento.
  IF p_id_tecnico IS NOT NULL
     AND (SELECT COUNT(*) FROM empleado
          WHERE id_empleado = p_id_tecnico
            AND tipo_empleado = 'Tecnico') = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'El empleado no es tecnico';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE orden_servicio
  -- Asigna un valor a la variable o configuración indicada.
  SET id_supervisor = p_id_supervisor,
      id_tecnico = p_id_tecnico
  WHERE numero_orden = p_numero_orden;

  -- Evalúa una condición dentro del procedimiento.
  IF ROW_COUNT() = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Orden no encontrada o sin cambios';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_programar_orden(
  IN p_numero_orden VARCHAR(50),
  IN p_fecha DATE,
  IN p_hora TIME,
  IN p_horas_estimadas DECIMAL(6,2)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_fecha IS NULL OR p_hora IS NULL
     OR p_horas_estimadas IS NULL OR p_horas_estimadas < 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Fecha, hora o duracion no validas';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE orden_servicio
  -- Asigna un valor a la variable o configuración indicada.
  SET fecha_programada = p_fecha,
      hora_inicio = p_hora,
      tiempo_estimado_horas = p_horas_estimadas,
      estado = 'Programada'
  WHERE numero_orden = p_numero_orden;

  -- Evalúa una condición dentro del procedimiento.
  IF ROW_COUNT() = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Orden no encontrada o sin cambios';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_cambiar_estado_orden(
  IN p_numero_orden VARCHAR(50),
  IN p_estado VARCHAR(20)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Evalúa una condición dentro del procedimiento.
  IF p_estado IS NULL
     OR p_estado NOT IN (
       'Pendiente','Programada','En proceso','Finalizada','Cancelada'
     ) THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Estado de orden no valido';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE orden_servicio
  -- Asigna un valor a la variable o configuración indicada.
  SET estado = p_estado
  WHERE numero_orden = p_numero_orden;

  -- Evalúa una condición dentro del procedimiento.
  IF ROW_COUNT() = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Orden no encontrada o sin cambios';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_agregar_detalle(
  IN p_numero_orden VARCHAR(50),
  IN p_id_servicio INT,
  IN p_cantidad DECIMAL(10,2),
  IN p_precio DECIMAL(10,2)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Declara una variable local del procedimiento.
  DECLARE v_subtotal DECIMAL(10,2);
  -- Declara una variable local del procedimiento.
  DECLARE v_orden_existe INT DEFAULT 0;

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
  IF p_cantidad IS NULL OR p_cantidad <= 0
     OR p_precio IS NULL OR p_precio < 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Cantidad o precio no validos';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Consulta los datos requeridos de la base de datos.
  SELECT COUNT(*) INTO v_orden_existe
  FROM orden_servicio
  WHERE numero_orden = p_numero_orden;

  -- Evalúa una condición dentro del procedimiento.
  IF v_orden_existe = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Orden no encontrada';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Asigna un valor a la variable o configuración indicada.
  SET v_subtotal = ROUND(p_cantidad * p_precio, 2);

  -- Inicia una transacción.
  START TRANSACTION;

  -- Agrega registros a la tabla indicada.
  INSERT INTO detalle_orden (
    numero_orden, id_servicio, cantidad, precio_aplicado, subtotal
  )
  VALUES (
    p_numero_orden, p_id_servicio, p_cantidad, p_precio, v_subtotal
  );

  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE orden_servicio
  -- Asigna un valor a la variable o configuración indicada.
  SET total_cotizado = (
    -- Consulta los datos requeridos de la base de datos.
    SELECT COALESCE(SUM(subtotal), 0)
    FROM detalle_orden
    WHERE numero_orden = p_numero_orden
  )
  WHERE numero_orden = p_numero_orden;

  -- Confirma los cambios de la transacción.
  COMMIT;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_eliminar_detalle(
  IN p_id_detalle_orden INT
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Declara una variable local del procedimiento.
  DECLARE v_numero_orden VARCHAR(50);
  -- Declara una variable local del procedimiento.
  DECLARE v_detalle_existe INT DEFAULT 0;

  -- Declara una variable local del procedimiento.
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  -- Inicia el bloque de instrucciones del procedimiento o transacción.
  BEGIN
    -- Revierte los cambios de la transacción.
    ROLLBACK;
    RESIGNAL;
  -- Cierra el bloque de instrucciones indicado.
  END;

  -- Consulta los datos requeridos de la base de datos.
  SELECT COUNT(*) INTO v_detalle_existe
  FROM detalle_orden
  WHERE id_detalle_orden = p_id_detalle_orden;

  -- Evalúa una condición dentro del procedimiento.
  IF v_detalle_existe = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Detalle no encontrado';
  -- Cierra el bloque de instrucciones indicado.
  END IF;

  -- Consulta los datos requeridos de la base de datos.
  SELECT numero_orden INTO v_numero_orden
  FROM detalle_orden
  WHERE id_detalle_orden = p_id_detalle_orden;

  -- Inicia una transacción.
  START TRANSACTION;

  -- Elimina los registros que cumplen la condición indicada.
  DELETE FROM detalle_orden
  WHERE id_detalle_orden = p_id_detalle_orden;

  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE orden_servicio
  -- Asigna un valor a la variable o configuración indicada.
  SET total_cotizado = (
    -- Consulta los datos requeridos de la base de datos.
    SELECT COALESCE(SUM(subtotal), 0)
    FROM detalle_orden
    WHERE numero_orden = v_numero_orden
  )
  WHERE numero_orden = v_numero_orden;

  -- Confirma los cambios de la transacción.
  COMMIT;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_confirmar_conformidad(
  IN p_numero_orden VARCHAR(50)
)
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Actualiza los registros que cumplen la condición indicada.
  UPDATE orden_servicio
  -- Asigna un valor a la variable o configuración indicada.
  SET firma_cliente_conforme = TRUE
  WHERE numero_orden = p_numero_orden;

  -- Evalúa una condición dentro del procedimiento.
  IF ROW_COUNT() = 0 THEN
    -- Genera una condición de error controlada en MySQL.
    SIGNAL SQLSTATE '45000'
      -- Asigna un valor a la variable o configuración indicada.
      SET MESSAGE_TEXT = 'Orden no encontrada o ya estaba confirmada';
  -- Cierra el bloque de instrucciones indicado.
  END IF;
-- Cierra el bloque de instrucciones indicado.
END$$

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;

-- Selecciona la base de datos para las instrucciones siguientes.
USE gestion_servicios;
SHOW TABLES;
SHOW PROCEDURE STATUS WHERE Db = 'gestion_servicios';
-- Procedimientos adicionales para los permisos por rol.
USE gestion_servicios;

-- El técnico solo recibe órdenes cuyo id_tecnico corresponde a su empleado.
DROP PROCEDURE IF EXISTS sp_listar_ordenes_tecnico;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_listar_ordenes;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_crear_usuario_empleado;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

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

-- Procedimientos para la vista PyQt6 de Servicios (M03).
DROP PROCEDURE IF EXISTS sp_listar_servicios;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_eliminar_servicio;

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$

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

-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;


-- Version final de los procedimientos de Factory y permisos por rol.
USE gestion_servicios;

-- El técnico solo recibe órdenes cuyo id_tecnico corresponde a su empleado.
DROP PROCEDURE IF EXISTS sp_buscar_usuario;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_listar_ordenes_tecnico;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_listar_ordenes;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE IF EXISTS sp_crear_usuario_empleado;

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

