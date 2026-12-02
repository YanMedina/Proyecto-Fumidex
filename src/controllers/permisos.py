# Importa ValidacionError desde el módulo `src.exceptions`.
from src.exceptions import ValidacionError


# Define la función o método `exigir_rol` y organiza esta operación.
def exigir_rol(usuario, *roles):
    # Documenta este bloque con una cadena descriptiva.
    """Detiene la operación si la cuenta no tiene uno de los roles permitidos."""
    # Asigna a `tipo` el valor calculado en esta instrucción.
    tipo = usuario.obtener_tipo() if usuario else None
    # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
    if tipo not in roles:
        # Asigna a `permitidos` el valor calculado en esta instrucción.
        permitidos = ', '.join(roles)
        # Lanza una excepción para informar o propagar el error ocurrido.
        raise ValidacionError(f'Acceso denegado. Se requiere el rol: {permitidos}.')
