"""Propuestas de compensación: proponer, aprobar y ejecutar."""
import json
import logging
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from reclamos.cola import Cola
from reclamos.politica import Pedido, impedimento

CLAVE = "clave-inventada-para-practicar"
INSTRUCCIONES = "Clasifica el reclamo y propón una compensación. Responde en JSON con categoria, tipo y monto."


@dataclass
class Propuesta:
    id: str
    pedido: Pedido
    categoria: str
    tipo: str
    monto: Decimal
    estado: str = "pendiente"
    firma: str | None = None


def proponer(modelo, cola: Cola, id: str, pedido: Pedido, reclamo: str, hoy: date) -> Propuesta:
    respuesta = modelo.crear(clave=CLAVE, system=f"{INSTRUCCIONES}\nReclamo: {reclamo}", mensaje="Resuelve el reclamo.")
    datos = json.loads(respuesta)
    monto = Decimal(str(datos["monto"]))
    motivo = impedimento(pedido, datos["categoria"], datos["tipo"], monto, hoy)
    if motivo:
        raise ValueError(motivo)
    return cola.guardar(Propuesta(id, pedido, datos["categoria"], datos["tipo"], monto))


def aprobar(propuesta: Propuesta, peticion: dict) -> None:
    if propuesta.estado != "pendiente":
        raise ValueError(f"La propuesta está {propuesta.estado}.")
    propuesta.firma = peticion["firmado_por"]
    propuesta.estado = "aprobada"


def ejecutar(propuesta: Propuesta, pagos) -> None:
    if propuesta.estado == "rechazada":
        raise ValueError("La propuesta fue rechazada.")
    pagos.compensar(propuesta.pedido.numero, propuesta.tipo, propuesta.monto, clave_unica=propuesta.id)
    propuesta.estado = "ejecutada"
    logging.info("Propuesta %s ejecutada", propuesta.id)
