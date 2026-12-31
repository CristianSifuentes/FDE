"""Las propuestas, en memoria. En una base de datos, un índice único haría esta comprobación."""


class Cola:
    def __init__(self):
        self.propuestas = []

    def guardar(self, propuesta):
        """Guarda la propuesta si el pedido está libre."""
        if any(p.pedido.numero == propuesta.pedido.numero and p.estado != "rechazada" for p in self.propuestas):
            raise ValueError("Ese pedido ya tiene una compensación propuesta o entregada.")
        self.propuestas.append(propuesta)
        return propuesta
