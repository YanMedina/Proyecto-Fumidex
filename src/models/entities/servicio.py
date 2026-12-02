# Define la clase `Servicio`, que agrupa datos y comportamientos relacionados.
class Servicio:
    # Asigna a `TIPOS` el valor calculado en esta instrucción.
    TIPOS={'Fumigacion','Limpieza','Mantenimiento','Otros'}
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self,id_servicio,nombre,tipo_servicio,precio_base,unidad_medida=None):
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not nombre or tipo_servicio not in self.TIPOS or precio_base<0: raise ValueError('Datos de servicio no validos')
        # Asigna a `self._id_servicio` el valor calculado en esta instrucción.
        # Asigna a `self._nombre` el valor calculado en esta instrucción.
        # Asigna a `self._tipo_servicio` el valor calculado en esta instrucción.
        self._id_servicio=id_servicio; self._nombre=nombre; self._tipo_servicio=tipo_servicio
        # Asigna a `self._precio_base` el valor calculado en esta instrucción.
        # Asigna a `self._unidad_medida` el valor calculado en esta instrucción.
        self._precio_base=float(precio_base); self._unidad_medida=unidad_medida
    # Define la función o método `id_servicio` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_servicio(self): return self._id_servicio
    # Define la función o método `nombre` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def nombre(self): return self._nombre
    # Define la función o método `tipo_servicio` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def tipo_servicio(self): return self._tipo_servicio
    # Define la función o método `precio_base` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def precio_base(self): return self._precio_base
    # Define la función o método `unidad_medida` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def unidad_medida(self): return self._unidad_medida
