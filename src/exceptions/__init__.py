class AplicacionError(Exception): pass
class ValidacionError(AplicacionError): pass
class PersistenciaError(AplicacionError): pass
