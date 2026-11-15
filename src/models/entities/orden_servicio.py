class OrdenServicio:
    ESTADOS={'Pendiente','Programada','En proceso','Finalizada','Cancelada'}
    def __init__(self,numero_orden,id_cliente,id_supervisor=None,id_tecnico=None,fecha_programada=None,hora_inicio=None,tiempo_estimado_horas=None,tiempo_real_horas=None,estado='Pendiente',total_cotizado=0,firma_cliente_conforme=False):
        if not numero_orden or estado not in self.ESTADOS: raise ValueError('Numero o estado no valido')
        if any(h is not None and h<0 for h in (tiempo_estimado_horas,tiempo_real_horas)): raise ValueError('Horas no pueden ser negativas')
        self._numero_orden=numero_orden; self._id_cliente=id_cliente; self._id_supervisor=id_supervisor; self._id_tecnico=id_tecnico
        self._fecha_programada=fecha_programada; self._hora_inicio=hora_inicio; self._tiempo_estimado_horas=tiempo_estimado_horas; self._tiempo_real_horas=tiempo_real_horas
        self._estado=estado; self._total_cotizado=float(total_cotizado); self._firma_cliente_conforme=bool(firma_cliente_conforme)
    @property
    def numero_orden(self): return self._numero_orden
    @property
    def id_cliente(self): return self._id_cliente
    @property
    def id_supervisor(self): return self._id_supervisor
    @property
    def id_tecnico(self): return self._id_tecnico
    @property
    def fecha_programada(self): return self._fecha_programada
    @property
    def hora_inicio(self): return self._hora_inicio
    @property
    def tiempo_estimado_horas(self): return self._tiempo_estimado_horas
    @property
    def tiempo_real_horas(self): return self._tiempo_real_horas
    @property
    def estado(self): return self._estado
    @property
    def total_cotizado(self): return self._total_cotizado
    @property
    def firma_cliente_conforme(self): return self._firma_cliente_conforme
