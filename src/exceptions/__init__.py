# Define la clase `AplicacionError`, que agrupa datos y comportamientos relacionados.
# Deja este bloque intencionalmente sin acciones.
class AplicacionError(Exception): pass
# Define la clase `ValidacionError`, que agrupa datos y comportamientos relacionados.
# Deja este bloque intencionalmente sin acciones.
class ValidacionError(AplicacionError): pass
# Define la clase `PersistenciaError`, que agrupa datos y comportamientos relacionados.
# Deja este bloque intencionalmente sin acciones.
class PersistenciaError(AplicacionError): pass
