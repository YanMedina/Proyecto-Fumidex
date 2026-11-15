USE gestion_servicios;
DROP PROCEDURE sp_buscar_usuario;
DELIMITER $$
CREATE PROCEDURE sp_buscar_usuario(IN p_correo VARCHAR(100))
BEGIN
  SELECT u.id_usuario,u.nombre_completo,u.correo,u.clave_acceso,
         e.id_empleado,e.tipo_empleado,e.nivel_prioridad,
         e.certificacion_sanitaria,e.esta_disponible
  FROM usuario AS u
  LEFT JOIN empleado AS e ON e.id_usuario=u.id_usuario
  WHERE u.correo=p_correo;
END$$
DELIMITER ;
