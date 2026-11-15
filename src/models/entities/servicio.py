class Servicio:
    TIPOS={'Fumigacion','Limpieza','Mantenimiento','Otros'}
    def __init__(self,id_servicio,nombre,tipo_servicio,precio_base,unidad_medida=None):
        if not nombre or tipo_servicio not in self.TIPOS or precio_base<0: raise ValueError('Datos de servicio no validos')
        self._id_servicio=id_servicio; self._nombre=nombre; self._tipo_servicio=tipo_servicio
        self._precio_base=float(precio_base); self._unidad_medida=unidad_medida
    @property
    def id_servicio(self): return self._id_servicio
    @property
    def nombre(self): return self._nombre
    @property
    def tipo_servicio(self): return self._tipo_servicio
    @property
    def precio_base(self): return self._precio_base
    @property
    def unidad_medida(self): return self._unidad_medida
