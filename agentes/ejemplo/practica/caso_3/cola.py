"""Las propuestas, en memoria. En una base de datos, un índice único haría esta comprobación."""


EN_CURSO = ("pendiente", "aprobada")


class Cola:
    def __init__(self):
        self.propuestas = []

    def guardar(self, propuesta):
        """Guarda la propuesta si el pedido no tiene otra en curso."""
        if any(p.pedido.numero == propuesta.pedido.numero and p.estado in EN_CURSO for p in self.propuestas):
            raise ValueError("Ese pedido ya tiene una propuesta en curso.")
        self.propuestas.append(propuesta)
        return propuesta
