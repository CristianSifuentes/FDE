import unittest
from datetime import date, timedelta
from decimal import Decimal

from reclamos.politica import Pedido, impedimento

HOY = date(2026, 12, 30)


def pedido(dias_entregado=5, estimada=HOY):
    entregado = None if dias_entregado is None else HOY - timedelta(days=dias_entregado)
    return Pedido("1042", Decimal("80"), estimada, entregado)


class Politica(unittest.TestCase):
    def test_reglas(self):
        casos = [
            ("día 30 entra", pedido(30), "danio", "cambio", "0", True),
            ("día 31 no", pedido(31), "danio", "cambio", "0", False),
            ("sin entregar", pedido(None), "danio", "reembolso", "10", False),
            ("todo el valor", pedido(), "danio", "reembolso", "80", True),
            ("un céntimo de más", pedido(), "danio", "reembolso", "80.01", False),
            ("cero", pedido(), "danio", "reembolso", "0", False),
            ("negativo", pedido(), "danio", "reembolso", "-1", False),
            ("cambio con monto", pedido(), "danio", "cambio", "5", False),
            ("7 días de demora", pedido(None, HOY - timedelta(days=7)), "demora", "cupon", "0", False),
            ("8 días de demora", pedido(None, HOY - timedelta(days=8)), "demora", "cupon", "0", True),
            ("no contemplada", pedido(), "demora", "reembolso", "10", False),
        ]
        for nombre, p, categoria, tipo, monto, esperado in casos:
            with self.subTest(nombre):
                self.assertEqual(impedimento(p, categoria, tipo, Decimal(monto), HOY) is None, esperado)
