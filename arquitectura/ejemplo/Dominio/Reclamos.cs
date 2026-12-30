namespace Dominio;

// Reglas del negocio. Sin base de datos, sin red, sin modelo: solo C#.
public enum Categoria { Danio, Demora, Otro }
public enum Compensacion { Cambio, Reembolso, Cupon }
public enum EstadoPropuesta { Pendiente, Aprobada, Rechazada, Ejecutada }

public sealed record Pedido(string Numero, string Cliente, decimal Valor, DateOnly Estimada, DateOnly? Entregado)
{
    /// <summary>Días sobre la fecha estimada. Si ya se entregó, cuenta hasta la entrega.</summary>
    public int DiasDeRetraso(DateOnly hoy) => Math.Max(0, (Entregado ?? hoy).DayNumber - Estimada.DayNumber);
}

public sealed record Decision(bool Permitido, string Motivo)
{
    public static readonly Decision Si = new(true, "");
    public static Decision No(string motivo) => new(false, motivo);
}

/// <summary>La política de compensaciones vive aquí y en ningún otro sitio.</summary>
public static class Politica
{
    public const int DiasParaReclamarDanio = 30, DiasMinimosDeDemora = 7;

    public static Decision Evaluar(Pedido p, Categoria categoria, Compensacion tipo, decimal monto, DateOnly hoy) => (categoria, tipo) switch
    {
        (Categoria.Danio, Compensacion.Cambio or Compensacion.Reembolso) when p.Entregado is null
            => Decision.No("El pedido no figura como entregado."),
        (Categoria.Danio, Compensacion.Cambio or Compensacion.Reembolso) when hoy.DayNumber - p.Entregado!.Value.DayNumber > DiasParaReclamarDanio
            => Decision.No($"Pasaron más de {DiasParaReclamarDanio} días desde la entrega."),
        (Categoria.Danio, Compensacion.Reembolso) when monto <= 0 || monto > p.Valor
            => Decision.No("El monto debe ser mayor que cero y no superar el valor del pedido."),
        (Categoria.Danio, Compensacion.Reembolso) => Decision.Si,
        (_, not Compensacion.Reembolso) when monto != 0 => Decision.No("Solo un reembolso lleva monto."),
        (Categoria.Danio, Compensacion.Cambio) => Decision.Si,
        (Categoria.Demora, Compensacion.Cupon) => p.DiasDeRetraso(hoy) > DiasMinimosDeDemora
            ? Decision.Si : Decision.No($"El cupón exige más de {DiasMinimosDeDemora} días de retraso."),
        _ => Decision.No("La política no contempla esa compensación."),
    };
}

/// <summary>Una propuesta solo cambia de estado por sus métodos. Nadie puede saltarse la firma.</summary>
public sealed class Propuesta(string id, Pedido pedido, Categoria categoria, Compensacion tipo, decimal monto)
{
    public string Id { get; } = id;
    public Pedido Pedido { get; } = pedido;
    public Categoria Categoria { get; } = categoria;
    public Compensacion Tipo { get; } = tipo;
    public decimal Monto { get; } = monto;
    public EstadoPropuesta Estado { get; private set; } = EstadoPropuesta.Pendiente;
    public string? Firma { get; private set; }
    public bool Viva => Estado is EstadoPropuesta.Pendiente or EstadoPropuesta.Aprobada;

    public void Aprobar(string persona, DateOnly hoy)
    {
        Exigir(EstadoPropuesta.Pendiente); ArgumentException.ThrowIfNullOrWhiteSpace(persona);
        var d = Politica.Evaluar(Pedido, Categoria, Tipo, Monto, hoy);   // el plazo pudo vencer mientras esperaba
        if (!d.Permitido) throw new InvalidOperationException(d.Motivo);
        (Estado, Firma) = (EstadoPropuesta.Aprobada, persona);
    }

    public void Rechazar(string persona)
    {
        Exigir(EstadoPropuesta.Pendiente); ArgumentException.ThrowIfNullOrWhiteSpace(persona);
        (Estado, Firma) = (EstadoPropuesta.Rechazada, persona);
    }

    public void MarcarEjecutada() { Exigir(EstadoPropuesta.Aprobada); Estado = EstadoPropuesta.Ejecutada; }

    private void Exigir(EstadoPropuesta e)
    {
        if (Estado != e) throw new InvalidOperationException($"La propuesta {Id} está {Estado}; se esperaba {e}.");
    }
}
