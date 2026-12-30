using Dominio;
namespace Aplicacion;

// Puertos: lo que la aplicación necesita del exterior, dicho con sus palabras.
public interface IPedidos { Task<Pedido?> Buscar(string numero, string cliente, CancellationToken ct); }
public interface IPropuestas
{
    /// <summary>Guarda la propuesta si el pedido no tiene otra viva. Devuelve null si ya la hay.</summary>
    Task<Propuesta?> CrearSiNoHayViva(Func<string, Propuesta> crear, string pedido, CancellationToken ct);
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
