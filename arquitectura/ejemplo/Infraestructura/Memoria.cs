using Aplicacion;
using Dominio;
namespace Infraestructura;

// Adaptadores para pruebas y prototipo. En producción serían la API de pedidos y una base de datos.
public sealed class PedidosEnMemoria(params Pedido[] pedidos) : IPedidos
{
    public Task<Pedido?> Buscar(string numero, string cliente, CancellationToken ct) =>
        Task.FromResult(pedidos.FirstOrDefault(p => p.Numero == numero && p.Cliente == cliente));
}

public sealed class PropuestasEnMemoria : IPropuestas
{
    readonly List<Propuesta> _todas = []; readonly Lock _cerrojo = new();
    public IReadOnlyList<Propuesta> Todas { get { lock (_cerrojo) return [.. _todas]; } }
    public Task<Propuesta?> CrearSiNoHayViva(Func<string, Propuesta> crear, string pedido, CancellationToken ct)
    {
        lock (_cerrojo)   // comprobar y guardar es una sola operación; en SQL, un índice único
        {
            if (_todas.Any(x => x.Pedido.Numero == pedido && x.Viva)) return Task.FromResult<Propuesta?>(null);
            var p = crear($"P-{_todas.Count + 1:000}"); _todas.Add(p);
            return Task.FromResult<Propuesta?>(p);
        }
    }
}

public sealed class RegistroEnMemoria : IRegistro
{
    public List<string> Lineas { get; } = [];
    public void Anotar(string suceso, string detalle) => Lineas.Add($"{suceso}: {detalle}");
}
