USE gestion_servicios;

-- Agrega el estado de cuenta sin reiniciar los datos existentes.
SET @columna_estado_existe = (
  SELECT COUNT(*)
  FROM INFORMATION_SCHEMA.COLUMNS
  WHERE TABLE_SCHEMA = DATABASE()
    AND TABLE_NAME = 'usuario'
    AND COLUMN_NAME = 'estado'
);
SET @ddl_estado = IF(
  @columna_estado_existe = 0,
  CONCAT(
    'ALTER TABLE usuario ADD COLUMN estado ENUM(',
    QUOTE('Activo'), ',', QUOTE('Inactivo'),
    ') NOT NULL DEFAULT ', QUOTE('Activo')
  ),
  'SELECT 1'
);
PREPARE stmt_estado FROM @ddl_estado;
EXECUTE stmt_estado;
DEALLOCATE PREPARE stmt_estado;

DROP PROCEDURE IF EXISTS sp_buscar_usuario;
DROP PROCEDURE IF EXISTS sp_actualizar_hash_usuario;
DELIMITER $$
CREATE PROCEDURE sp_buscar_usuario(IN p_correo VARCHAR(100))
BEGIN
  SELECT u.id_usuario, u.nombre_completo, u.correo, u.clave_acceso, u.estado,
         e.id_empleado, e.tipo_empleado, e.nivel_prioridad,
         e.certificacion_sanitaria, e.esta_disponible
  FROM usuario AS u
  LEFT JOIN empleado AS e ON e.id_usuario = u.id_usuario
  WHERE u.correo = p_correo;
END$$

CREATE PROCEDURE sp_actualizar_hash_usuario(
  IN p_id_usuario INT,
  IN p_hash_bcrypt VARCHAR(60)
)
BEGIN
  IF p_hash_bcrypt IS NULL OR CHAR_LENGTH(p_hash_bcrypt) <> 60 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El hash bcrypt debe tener 60 caracteres';
  END IF;
  UPDATE usuario SET clave_acceso = p_hash_bcrypt WHERE id_usuario = p_id_usuario;
END$$
DELIMITER ;