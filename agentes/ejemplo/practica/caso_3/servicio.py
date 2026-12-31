"""Propuestas de compensación: proponer, aprobar y ejecutar."""
import json
import logging
import os
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from practica.caso_3.cola import Cola
from reclamos.politica import Pedido, impedimento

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
    respuesta = modelo.crear(clave=os.environ["ANTHROPIC_API_KEY"], system=INSTRUCCIONES, mensaje=reclamo)
    datos = json.loads(respuesta)
    monto = Decimal(str(datos["monto"]))
    motivo = impedimento(pedido, datos["categoria"], datos["tipo"], monto, hoy)
    if motivo:
        raise ValueError(motivo)
    return cola.guardar(Propuesta(id, pedido, datos["categoria"], datos["tipo"], monto))


def aprobar(propuesta: Propuesta, sesion, hoy: date) -> None:
    if propuesta.estado != "pendiente":
        raise ValueError(f"La propuesta está {propuesta.estado}.")
    motivo = impedimento(propuesta.pedido, propuesta.categoria, propuesta.tipo, propuesta.monto, hoy)
    if motivo:
        raise ValueError(motivo)
    propuesta.firma = sesion.persona
    propuesta.estado = "aprobada"


def rechazar(propuesta: Propuesta, sesion) -> None:
    if propuesta.estado != "pendiente":
        raise ValueError(f"La propuesta está {propuesta.estado}.")
    propuesta.firma = sesion.persona
    propuesta.estado = "rechazada"


def ejecutar(propuesta: Propuesta, pagos) -> None:
    if propuesta.estado != "aprobada":
        raise ValueError("Falta la aprobación de una persona.")
    pagos.compensar(propuesta.pedido.numero, propuesta.tipo, propuesta.monto, clave_unica=propuesta.id)
    propuesta.estado = "ejecutada"
    logging.info("Propuesta %s ejecutada", propuesta.id)
