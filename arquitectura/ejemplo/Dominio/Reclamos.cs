namespace Dominio;

// Reglas del negocio. Sin base de datos, sin red, sin modelo: solo C#.
public enum Categoria { Danio, Demora, Otro }
public enum Compensacion { Cambio, Reembolso, Cupon }
public enum EstadoPropuesta { Pendiente, Aprobada, Rechazada, Ejecutada, NoEntregada }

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

/// <summary>El negocio no permite la operación. El mensaje se puede enseñar a quien firma.</summary>
public sealed class ReglaIncumplida(string motivo) : InvalidOperationException(motivo);

/// <summary>Una propuesta solo cambia de estado por sus métodos. Nadie puede saltarse la firma.</summary>
public sealed class Propuesta(string id, Pedido pedido, Categoria categoria, Compensacion tipo, decimal monto)
{
    public string Id { get; } = id;
    public Pedido Pedido { get; private set; } = pedido;
    public Categoria Categoria { get; } = categoria;
    public Compensacion Tipo { get; } = tipo;
    public decimal Monto { get; } = monto;
    public EstadoPropuesta Estado { get; private set; } = EstadoPropuesta.Pendiente;
    public string? Firma { get; private set; }
    public string? RechazadaPor { get; private set; }
    public string? MotivoDeRechazo { get; private set; }
    public string? MotivoDeNoEntrega { get; private set; }
    /// <summary>Un pedido se compensa una sola vez. Solo una propuesta rechazada deja sitio a otra.</summary>
    public bool OcupaElPedido => Estado is not EstadoPropuesta.Rechazada;

    // Comprobar el estado y cambiarlo es una sola operación. Entre servidores, este cerrojo no basta:
    // en SQL, UPDATE … WHERE id = @id AND estado = @esperado, y seguir solo si cambió una fila.
    readonly Lock _cerrojo = new();

    /// <param name="actual">El pedido consultado ahora, no el que se guardó al proponer.</param>
    public void Aprobar(string persona, Pedido actual, DateOnly hoy)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(persona);
        lock (_cerrojo)
        {
            Exigir(EstadoPropuesta.Pendiente);
            if ((actual.Numero, actual.Cliente) != (Pedido.Numero, Pedido.Cliente)) throw new ReglaIncumplida("El pedido no es el de la propuesta.");
            var d = Politica.Evaluar(actual, Categoria, Tipo, Monto, hoy);   // el plazo pudo vencer mientras esperaba
            if (!d.Permitido) throw new ReglaIncumplida(d.Motivo);
            (Estado, Firma, Pedido) = (EstadoPropuesta.Aprobada, persona, actual);
        }
    }

    public void Rechazar(string persona, string motivo)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(persona); ArgumentException.ThrowIfNullOrWhiteSpace(motivo);
        lock (_cerrojo)
        {
            // Una aprobada no se rechaza: quizá ya se pagó. Una no entregada sí, y así el pedido queda libre.
            if (Estado is not EstadoPropuesta.NoEntregada) Exigir(EstadoPropuesta.Pendiente);
            (Estado, RechazadaPor, MotivoDeRechazo) = (EstadoPropuesta.Rechazada, persona, motivo);
        }
    }

    /// <summary>Quien paga dijo que no, de forma definitiva. Falta que una persona cierre el caso.</summary>
    public void MarcarNoEntregada(string motivo) { lock (_cerrojo) { Exigir(EstadoPropuesta.Aprobada); (Estado, MotivoDeNoEntrega) = (EstadoPropuesta.NoEntregada, motivo); } }

    public void MarcarEjecutada() { lock (_cerrojo) { Exigir(EstadoPropuesta.Aprobada); Estado = EstadoPropuesta.Ejecutada; } }

    private void Exigir(EstadoPropuesta e)
    {
        if (Estado != e) throw new ReglaIncumplida($"La propuesta {Id} está {Estado}; se esperaba {e}.");
    }
}
