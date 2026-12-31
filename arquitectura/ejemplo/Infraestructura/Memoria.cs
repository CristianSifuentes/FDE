using Aplicacion;
using Dominio;
namespace Infraestructura;

// Adaptadores para pruebas y prototipo. En producción serían la API de pedidos y una base de datos.
public static class Tienda
{
    /// <summary>Zona de la tienda. Con ella se cuentan los plazos; si la tienda opera en otra, se cambia aquí.</summary>
    public static TimeZoneInfo Zona { get; } = TimeZoneInfo.FindSystemTimeZoneById("America/Mexico_City");
}

public sealed class PedidosEnMemoria(params Pedido[] pedidos) : IPedidos
{
    public Task<Pedido?> Buscar(string numero, string cliente, CancellationToken ct) =>
        Task.FromResult(pedidos.FirstOrDefault(p => p.Numero == numero && p.Cliente == cliente));
}

public sealed class PropuestasEnMemoria : IPropuestas
{
    readonly List<Propuesta> _todas = []; readonly Lock _cerrojo = new();
    public IReadOnlyList<Propuesta> Todas { get { lock (_cerrojo) return [.. _todas]; } }
    public Task<Propuesta?> CrearSiElPedidoEstaLibre(Func<string, Propuesta> crear, string pedido, CancellationToken ct)
    {
        lock (_cerrojo)   // comprobar y guardar es una sola operación; en SQL, un índice único que excluya las rechazadas
        {
            if (_todas.Any(x => x.Pedido.Numero == pedido && x.OcupaElPedido)) return Task.FromResult<Propuesta?>(null);
            var p = crear($"P-{_todas.Count + 1:000}"); _todas.Add(p);
            return Task.FromResult<Propuesta?>(p);
        }
    }
    public Task<Propuesta?> Buscar(string id, CancellationToken ct) { lock (_cerrojo) return Task.FromResult(_todas.Find(x => x.Id == id)); }
    public Task<bool> Cambiar(string id, Action<Propuesta> cambio, CancellationToken ct)
    {
        ct.ThrowIfCancellationRequested();
        lock (_cerrojo)   // en SQL, una transacción con la fila bloqueada
        {
            if (_todas.Find(x => x.Id == id) is not { } p) return Task.FromResult(false);
            cambio(p); return Task.FromResult(true);
        }
    }
}

/// <summary>Simula a quien paga. No mueve dinero. Recuerda cada clave, como debe hacer el proveedor real.</summary>
public sealed class CompensacionesEnMemoria : ICompensaciones
{
    readonly Dictionary<string, decimal> _entregas = []; readonly Lock _cerrojo = new();
    public IReadOnlyDictionary<string, decimal> Entregas { get { lock (_cerrojo) return new Dictionary<string, decimal>(_entregas); } }
    public Task<string?> Entregar(string clave, string pedido, Compensacion tipo, decimal monto, CancellationToken ct)
    {
        lock (_cerrojo) _entregas.TryAdd(clave, monto);
        return Task.FromResult<string?>(null);
    }
}

public sealed class RegistroEnMemoria : IRegistro
{
    public List<string> Lineas { get; } = [];
    public void Anotar(string suceso, string detalle) => Lineas.Add($"{suceso}: {detalle}");
}
