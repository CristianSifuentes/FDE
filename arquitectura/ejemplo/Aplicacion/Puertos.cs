using Dominio;
namespace Aplicacion;

// Puertos: lo que la aplicación necesita del exterior, dicho con sus palabras.
public interface IPedidos { Task<Pedido?> Buscar(string numero, string cliente, CancellationToken ct); }
public interface IPropuestas
{
    /// <summary>Guarda la propuesta si ninguna otra ocupa el pedido. Devuelve null si ya la hay.</summary>
    Task<Propuesta?> CrearSiElPedidoEstaLibre(Func<string, Propuesta> crear, string pedido, CancellationToken ct);
    Task<Propuesta?> Buscar(string id, CancellationToken ct);
    /// <summary>Lee, cambia y guarda como una sola operación. Devuelve false si no existe; si el cambio falla, no guarda nada.</summary>
    Task<bool> Cambiar(string id, Action<Propuesta> cambio, CancellationToken ct);
}

/// <summary>Quien entrega el dinero, el cambio o el cupón.</summary>
public interface ICompensaciones
{
    /// <summary>Con la misma clave entrega una sola vez, aunque se llame varias. Devuelve null si se entregó, o el motivo del rechazo.
    /// El rechazo es definitivo para esa clave: repetirla nunca acaba en una entrega.</summary>
    /// <exception cref="EntregaSinConfirmar">No se sabe si llegó a entregarse.</exception>
    Task<string?> Entregar(string clave, string pedido, Compensacion tipo, decimal monto, CancellationToken ct);
}
public sealed class EntregaSinConfirmar(Exception? causa = null) : Exception("Entrega sin confirmar.", causa);

/// <summary>El día de hoy en la zona de la tienda. Los plazos se cuentan con el calendario del cliente, no con el del servidor.</summary>
public sealed class Calendario(TimeProvider reloj, TimeZoneInfo zona)
{
    public DateOnly Hoy => DateOnly.FromDateTime(TimeZoneInfo.ConvertTime(reloj.GetUtcNow(), zona).DateTime);
}

public interface IRegistro { void Anotar(string suceso, string detalle); }

/// <summary>Un modelo de lenguaje, sin nombrar proveedor. Cada conversación guarda su propio historial.</summary>
public interface IModelo { IConversacion Iniciar(string instrucciones, IReadOnlyList<Herramienta> herramientas); }
public interface IConversacion
{
    Task<Paso> Decir(string texto, CancellationToken ct);
    Task<Paso> Responder(IReadOnlyList<Resultado> resultados, CancellationToken ct);
}

public sealed record Parametro(string Nombre, string Tipo, string Descripcion, string[]? Valores = null);
public sealed record Herramienta(string Nombre, string Descripcion, Parametro[] Parametros);
public sealed record Llamada(string Id, string Nombre, IReadOnlyDictionary<string, string> Datos);
public sealed record Resultado(string Id, string Texto, bool Error = false);

public abstract record Paso
{
    public sealed record Texto(string Contenido) : Paso;
    public sealed record Usar(IReadOnlyList<Llamada> Llamadas) : Paso;
    public sealed record Inservible(string Motivo) : Paso;   // cortada, rechazada o vacía
}

public sealed class ModeloNoDisponible(string motivo, Exception? causa = null) : Exception(motivo, causa);
