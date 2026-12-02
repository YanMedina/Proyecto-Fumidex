# Define la clase `Cliente`, que agrupa datos y comportamientos relacionados.
class Cliente:
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self,id_cliente,ruc_dni,razon_social,direccion_predio=None,telefono=None):
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not ruc_dni or not razon_social: raise ValueError('Documento y razon social obligatorios')
        # Asigna a `self._id_cliente` el valor calculado en esta instrucción.
        # Asigna a `self._ruc_dni` el valor calculado en esta instrucción.
        # Asigna a `self._razon_social` el valor calculado en esta instrucción.
        self._id_cliente=id_cliente; self._ruc_dni=ruc_dni; self._razon_social=razon_social
        # Asigna a `self._direccion_predio` el valor calculado en esta instrucción.
        # Asigna a `self._telefono` el valor calculado en esta instrucción.
        self._direccion_predio=direccion_predio; self._telefono=telefono
    # Define la función o método `id_cliente` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_cliente(self): return self._id_cliente
    # Define la función o método `ruc_dni` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def ruc_dni(self): return self._ruc_dni
    # Define la función o método `razon_social` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def razon_social(self): return self._razon_social
    # Define la función o método `direccion_predio` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def direccion_predio(self): return self._direccion_predio
    # Define la función o método `telefono` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def telefono(self): return self._telefono
