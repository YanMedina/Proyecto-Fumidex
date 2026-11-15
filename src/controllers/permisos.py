from src.exceptions import ValidacionError


def exigir_rol(usuario, *roles):
    """Detiene la operación si la cuenta no tiene uno de los roles permitidos."""
    tipo = usuario.obtener_tipo() if usuario else None
    if tipo not in roles:
        permitidos = ', '.join(roles)
        raise ValidacionError(f'Acceso denegado. Se requiere el rol: {permitidos}.')
