class Cliente:
    def __init__(self,id_cliente,ruc_dni,razon_social,direccion_predio=None,telefono=None):
        if not ruc_dni or not razon_social: raise ValueError('Documento y razon social obligatorios')
        self._id_cliente=id_cliente; self._ruc_dni=ruc_dni; self._razon_social=razon_social
        self._direccion_predio=direccion_predio; self._telefono=telefono
    @property
    def id_cliente(self): return self._id_cliente
    @property
    def ruc_dni(self): return self._ruc_dni
    @property
    def razon_social(self): return self._razon_social
    @property
    def direccion_predio(self): return self._direccion_predio
    @property
    def telefono(self): return self._telefono
