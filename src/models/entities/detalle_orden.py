# Define la clase `DetalleOrden`, que agrupa datos y comportamientos relacionados.
class DetalleOrden:
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self,id_detalle_orden,numero_orden,id_servicio,cantidad,precio_aplicado):
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if cantidad<=0 or precio_aplicado<0: raise ValueError('Cantidad o precio no valido')
        # Asigna a `self._id_detalle_orden` el valor calculado en esta instrucción.
        # Asigna a `self._numero_orden` el valor calculado en esta instrucción.
        # Asigna a `self._id_servicio` el valor calculado en esta instrucción.
        self._id_detalle_orden=id_detalle_orden; self._numero_orden=numero_orden; self._id_servicio=id_servicio
        # Asigna a `self._cantidad` el valor calculado en esta instrucción.
        # Asigna a `self._precio_aplicado` el valor calculado en esta instrucción.
        # Asigna a `self._subtotal` el valor calculado en esta instrucción.
        self._cantidad=float(cantidad); self._precio_aplicado=float(precio_aplicado); self._subtotal=self.calcular_subtotal()
    # Define la función o método `id_detalle_orden` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_detalle_orden(self): return self._id_detalle_orden
    # Define la función o método `numero_orden` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def numero_orden(self): return self._numero_orden
    # Define la función o método `id_servicio` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_servicio(self): return self._id_servicio
    # Define la función o método `cantidad` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def cantidad(self): return self._cantidad
    # Define la función o método `precio_aplicado` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def precio_aplicado(self): return self._precio_aplicado
    # Define la función o método `subtotal` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def subtotal(self): return self._subtotal
    # Define la función o método `calcular_subtotal` y organiza esta operación.
    # Devuelve el resultado de esta función al código que la llamó.
    def calcular_subtotal(self): return round(self.cantidad*self.precio_aplicado,2)
