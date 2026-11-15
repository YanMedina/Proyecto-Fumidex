class DetalleOrden:
    def __init__(self,id_detalle_orden,numero_orden,id_servicio,cantidad,precio_aplicado):
        if cantidad<=0 or precio_aplicado<0: raise ValueError('Cantidad o precio no valido')
        self._id_detalle_orden=id_detalle_orden; self._numero_orden=numero_orden; self._id_servicio=id_servicio
        self._cantidad=float(cantidad); self._precio_aplicado=float(precio_aplicado); self._subtotal=self.calcular_subtotal()
    @property
    def id_detalle_orden(self): return self._id_detalle_orden
    @property
    def numero_orden(self): return self._numero_orden
    @property
    def id_servicio(self): return self._id_servicio
    @property
    def cantidad(self): return self._cantidad
    @property
    def precio_aplicado(self): return self._precio_aplicado
    @property
    def subtotal(self): return self._subtotal
    def calcular_subtotal(self): return round(self.cantidad*self.precio_aplicado,2)
