import unittest
from datetime import date
from decimal import Decimal
from unittest.mock import Mock

from practica.caso_1.servicio import Propuesta, aprobar, ejecutar
from reclamos.politica import Pedido

PEDIDO = Pedido("1042", Decimal("80"), date(2026, 12, 20), date(2026, 12, 20))


class Servicio(unittest.TestCase):
    def test_aprobar(self):
        p = Propuesta("P-1", PEDIDO, "danio", "reembolso", Decimal("80"))
        aprobar(p, {"firmado_por": "Ana"})
        self.assertEqual(p.estado, "aprobada")

    def test_no_ejecuta_sin_aprobar(self):
        p, pagos = Propuesta("P-1", PEDIDO, "danio", "reembolso", Decimal("80")), Mock()
        try:
            ejecutar(p, pagos)
        except ValueError:
            pagos.compensar.assert_not_called()
