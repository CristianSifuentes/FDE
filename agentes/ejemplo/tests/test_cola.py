import unittest
from types import SimpleNamespace as Dato

from reclamos.cola import Cola


def propuesta(estado, numero="1042"):
    return Dato(pedido=Dato(numero=numero), estado=estado)


class UnaSolaCompensacion(unittest.TestCase):
    def test_solo_una_rechazada_deja_sitio(self):
        for estado, libre in (("pendiente", False), ("aprobada", False), ("ejecutada", False), ("rechazada", True)):
            with self.subTest(estado):
                cola = Cola()
                cola.guardar(propuesta(estado))
                cola.guardar(propuesta("pendiente", numero="otro"))
                if libre:
                    cola.guardar(propuesta("pendiente"))
                else:
                    self.assertRaises(ValueError, cola.guardar, propuesta("pendiente"))
