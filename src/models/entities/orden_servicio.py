# Define la clase `OrdenServicio`, que agrupa datos y comportamientos relacionados.
class OrdenServicio:
    # Asigna a `ESTADOS` el valor calculado en esta instrucción.
    ESTADOS={'Pendiente','Programada','En proceso','Finalizada','Cancelada'}
    # Define la función o método `__init__` y organiza esta operación.
    def __init__(self,numero_orden,id_cliente,id_supervisor=None,id_tecnico=None,fecha_programada=None,hora_inicio=None,tiempo_estimado_horas=None,tiempo_real_horas=None,estado='Pendiente',total_cotizado=0,firma_cliente_conforme=False):
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if not numero_orden or estado not in self.ESTADOS: raise ValueError('Numero o estado no valido')
        # Evalúa una condición y ejecuta el bloque correspondiente según su resultado.
        # Lanza una excepción para informar o propagar el error ocurrido.
        if any(h is not None and h<0 for h in (tiempo_estimado_horas,tiempo_real_horas)): raise ValueError('Horas no pueden ser negativas')
        # Asigna a `self._numero_orden` el valor calculado en esta instrucción.
        # Asigna a `self._id_cliente` el valor calculado en esta instrucción.
        # Asigna a `self._id_supervisor` el valor calculado en esta instrucción.
        # Asigna a `self._id_tecnico` el valor calculado en esta instrucción.
        self._numero_orden=numero_orden; self._id_cliente=id_cliente; self._id_supervisor=id_supervisor; self._id_tecnico=id_tecnico
        # Asigna a `self._fecha_programada` el valor calculado en esta instrucción.
        # Asigna a `self._hora_inicio` el valor calculado en esta instrucción.
        # Asigna a `self._tiempo_estimado_horas` el valor calculado en esta instrucción.
        # Asigna a `self._tiempo_real_horas` el valor calculado en esta instrucción.
        self._fecha_programada=fecha_programada; self._hora_inicio=hora_inicio; self._tiempo_estimado_horas=tiempo_estimado_horas; self._tiempo_real_horas=tiempo_real_horas
        # Asigna a `self._estado` el valor calculado en esta instrucción.
        # Asigna a `self._total_cotizado` el valor calculado en esta instrucción.
        # Asigna a `self._firma_cliente_conforme` el valor calculado en esta instrucción.
        self._estado=estado; self._total_cotizado=float(total_cotizado); self._firma_cliente_conforme=bool(firma_cliente_conforme)
    # Define la función o método `numero_orden` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def numero_orden(self): return self._numero_orden
    # Define la función o método `id_cliente` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_cliente(self): return self._id_cliente
    # Define la función o método `id_supervisor` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_supervisor(self): return self._id_supervisor
    # Define la función o método `id_tecnico` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def id_tecnico(self): return self._id_tecnico
    # Define la función o método `fecha_programada` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def fecha_programada(self): return self._fecha_programada
    # Define la función o método `hora_inicio` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def hora_inicio(self): return self._hora_inicio
    # Define la función o método `tiempo_estimado_horas` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def tiempo_estimado_horas(self): return self._tiempo_estimado_horas
    # Define la función o método `tiempo_real_horas` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def tiempo_real_horas(self): return self._tiempo_real_horas
    # Define la función o método `estado` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def estado(self): return self._estado
    # Define la función o método `total_cotizado` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def total_cotizado(self): return self._total_cotizado
    # Define la función o método `firma_cliente_conforme` y organiza esta operación.
    @property
    # Devuelve el resultado de esta función al código que la llamó.
    def firma_cliente_conforme(self): return self._firma_cliente_conforme
