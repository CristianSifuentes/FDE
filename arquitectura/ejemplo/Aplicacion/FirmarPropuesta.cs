using Dominio;
namespace Aplicacion;

/// <summary>Quien usa el sistema. La crea la capa web a partir de la sesión; nunca se lee de la petición.</summary>
public sealed record Persona(string Id, bool PuedeFirmar)
{
    public bool EsFirmante => PuedeFirmar && !string.IsNullOrWhiteSpace(Id);
}

/// <param name="Reintentar">Cierto si no se sabe cómo terminó: repetir es seguro.</param>
public sealed record Operacion(bool Hecha, string Motivo = "", bool Reintentar = false);

/// <summary>Caso de uso: una persona aprueba o rechaza lo que propuso el agente.</summary>
public sealed class FirmarPropuesta(IPropuestas propuestas, IPedidos pedidos, IRegistro registro, Calendario calendario)
{
    public async Task<Operacion> Aprobar(Persona persona, string id, CancellationToken ct = default)
    {
        if (!persona.EsFirmante) return SinPermiso(persona, id);
        if (await propuestas.Buscar(id, ct) is not { } p) return new(false, "No existe esa propuesta.");
        // Se vuelve a consultar: el pedido pudo cambiar mientras esperaba la firma.
        if (await pedidos.Buscar(p.Pedido.Numero, p.Pedido.Cliente, ct) is not { } actual) return new(false, "El pedido ya no está disponible.");
        return await Cambiar(persona, id, "aprobada", x => x.Aprobar(persona.Id, actual, calendario.Hoy), ct);
    }

    public async Task<Operacion> Rechazar(Persona persona, string id, string motivo, CancellationToken ct = default)
    {
        if (!persona.EsFirmante) return SinPermiso(persona, id);
        if (string.IsNullOrWhiteSpace(motivo)) return new(false, "Explica por qué la rechazas.");
        return await Cambiar(persona, id, "rechazada", x => x.Rechazar(persona.Id, motivo), ct);
    }

    async Task<Operacion> Cambiar(Persona persona, string id, string suceso, Action<Propuesta> cambio, CancellationToken ct)
    {
        try { if (!await propuestas.Cambiar(id, cambio, ct)) return new(false, "No existe esa propuesta."); }
        catch (ReglaIncumplida e) { return new(false, e.Message); }
        registro.Anotar(suceso, $"{id} por {persona.Id}");   // el motivo queda en la propuesta, no en el registro
        return new(true);
    }

    Operacion SinPermiso(Persona persona, string id) { registro.Anotar("firma sin permiso", $"{id} por {persona.Id}"); return new(false, "No tienes permiso para firmar."); }
}
