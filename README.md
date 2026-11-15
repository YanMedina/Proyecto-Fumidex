# Sistema de gestión Fumidex

Aplicación de escritorio y consola para gestionar clientes, servicios, órdenes de servicio y personal. La estructura sigue el patrón MVC de la carpeta de referencia `proyecto python`: las vistas reciben eventos, los controladores validan y coordinan, los modelos consultan MySQL y `models/entities` representa los objetos del dominio.

## Estructura principal

- `src/main.py`: acceso por consola y menús según el rol.
- `src/gui_main.py`: acceso gráfico con PyQt6.
- `src/controllers/`: autenticación, reglas de negocio y permisos.
- `src/models/`: persistencia y entidades de la aplicación.
- `src/database/`: conexión MySQL y ejecución de procedimientos almacenados.
- `src/views/` y `src/views/ui/`: ventanas y formularios gráficos.
- `src/` es la única carpeta de código de la aplicación; contiene la consola, la interfaz gráfica y las capas MVC.

## Preparación

1. Si aún no existe la base, ejecuta `script_bd_proyecto.sql` en MySQL Workbench. Si ya existe, no vuelvas a ejecutar ese script.
2. Para una base existente, ejecuta una sola vez `actualizar_permisos_roles.sql` en MySQL Workbench. La migración instala los procedimientos usados por la aplicación.
3. Crea un entorno e instala las dependencias:

   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

4. Copia `.env.example` a `.env` y completa la contraseña de MySQL en `.env`. El archivo `.env` se mantiene fuera del control de versiones.
5. Ejecuta `Iniciar_Vista_Servicios.bat` para abrir la aplicación gráfica, o `Iniciar_Fumidex.bat` para usar la consola. También puedes iniciar desde esta carpeta con `python -m src.gui_main` o `python -m src.main`.

Los accesos directos reconocen tanto el entorno existente `venv` como `.venv`.

## Roles y permisos

- **Supervisor:** registra clientes y servicios, crea y cotiza órdenes, asigna personal, programa órdenes y actualiza sus estados.
- **Técnico:** consulta las órdenes asignadas a su `id_empleado`; la consulta se filtra en MySQL.
- **Administrativo:** gestiona operaciones y crea cuentas de empleados.
- **Usuario básico:** puede autenticarse, pero necesita que Administración le asigne un rol operativo.

Para habilitar la primera cuenta **Administrativo**, confirma el `id_usuario` correcto y ejecuta una vez en Workbench:

```sql
CALL sp_crear_empleado(<ID_USUARIO>, 'Administrativo', NULL, NULL, TRUE);
```

Después, el Administrativo puede crear cuentas para supervisores y técnicos desde la aplicación. El Factory determina el perfil a partir de los datos devueltos por los procedimientos de usuario.

## Vista gráfica de servicios

La ventana de servicios carga sus formularios desde `src/views/ui/`, conecta las acciones con `ServicioController` y persiste mediante `ServicioModel` y procedimientos almacenados. Para una base ya creada, aplica primero `actualizar_permisos_roles.sql`; esta migración incluye los procedimientos de consulta y eliminación del catálogo.

