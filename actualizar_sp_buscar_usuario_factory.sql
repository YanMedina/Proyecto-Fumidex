-- Selecciona la base de datos para las instrucciones siguientes.
USE gestion_servicios;
-- Elimina el objeto de base de datos indicado.
DROP PROCEDURE sp_buscar_usuario;
-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER $$
-- Crea el objeto de base de datos indicado.
CREATE PROCEDURE sp_buscar_usuario(IN p_correo VARCHAR(100))
-- Inicia el bloque de instrucciones del procedimiento o transacción.
BEGIN
  -- Consulta los datos requeridos de la base de datos.
  SELECT u.id_usuario,u.nombre_completo,u.correo,u.clave_acceso,u.estado,
         e.id_empleado,e.tipo_empleado,e.nivel_prioridad,
         e.certificacion_sanitaria,e.esta_disponible
  FROM usuario AS u
  LEFT JOIN empleado AS e ON e.id_usuario=u.id_usuario
  WHERE u.correo=p_correo;
-- Cierra el bloque de instrucciones indicado.
END$$
-- Establece el delimitador que permite definir procedimientos con varias instrucciones.
DELIMITER ;
