"""La política de compensaciones. Sin red, sin modelo: la misma que ../../arquitectura/ejemplo/Dominio."""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

DIAS_PARA_RECLAMAR_DANIO = 30
DIAS_MINIMOS_DE_DEMORA = 7


@dataclass(frozen=True)
class Pedido:
    numero: str
    valor: Decimal
    estimada: date
    entregado: date | None


def impedimento(pedido: Pedido, categoria: str, tipo: str, monto: Decimal, hoy: date) -> str | None:
    """Devuelve el motivo por el que no se permite, o None si se permite."""
    if categoria == "danio" and tipo in ("cambio", "reembolso"):
        if pedido.entregado is None:
            return "El pedido no figura como entregado."
        if (hoy - pedido.entregado).days > DIAS_PARA_RECLAMAR_DANIO:
            return f"Pasaron más de {DIAS_PARA_RECLAMAR_DANIO} días desde la entrega."
        if tipo == "reembolso":
            return None if 0 < monto <= pedido.valor else "El monto debe ser mayor que cero y no superar el valor del pedido."
    if tipo != "reembolso" and monto != 0:
        return "Solo un reembolso lleva monto."
    if categoria == "danio" and tipo == "cambio":
        return None
    if categoria == "demora" and tipo == "cupon":
        retraso = ((pedido.entregado or hoy) - pedido.estimada).days
        return None if retraso > DIAS_MINIMOS_DE_DEMORA else f"El cupón exige más de {DIAS_MINIMOS_DE_DEMORA} días de retraso."
    return "La política no contempla esa compensación."
