using Dominio;
namespace Aplicacion;

/// <summary>Caso de uso: entrega una compensación ya firmada. Lo llama el sistema, no el modelo.</summary>
/// <remarks>Primero se entrega y después se marca. Si algo se corta en medio, la propuesta sigue aprobada y se
/// repite con la misma clave: quien paga reconoce la clave y no entrega dos veces.</remarks>
public sealed class EjecutarPropuesta(IPropuestas propuestas, ICompensaciones compensaciones, IRegistro registro)
{
    public async Task<Operacion> Ejecutar(string id, CancellationToken ct = default)
    {
        if (await propuestas.Buscar(id, ct) is not { Estado: var estado } p) return new(false, "No existe esa propuesta.");   // el estado se lee una vez: otro proceso puede cambiarlo
        if (estado is EstadoPropuesta.Ejecutada) return new(true);
        if (estado is EstadoPropuesta.NoEntregada) return new(false, p.MotivoDeNoEntrega!);
        if (estado is not EstadoPropuesta.Aprobada) return new(false, "Falta la aprobación de una persona.");

        try
        {
            if (await compensaciones.Entregar($"compensacion-{p.Id}", p.Pedido.Numero, p.Tipo, p.Monto, ct) is { } rechazo)
            {
                await propuestas.Cambiar(id, x => { if (x.Estado is EstadoPropuesta.Aprobada) x.MarcarNoEntregada(rechazo); }, CancellationToken.None);
                registro.Anotar("entrega rechazada", p.Id);
                return new(false, rechazo);   // una persona la rechaza, y el pedido admite otra propuesta
            }
        }
        catch (EntregaSinConfirmar)
        {
            registro.Anotar("entrega sin confirmar", p.Id);
            return new(false, "No se sabe si se entregó. Repetir es seguro.", Reintentar: true);
        }

        // Ya se entregó: anotarlo no se cancela. Otro proceso pudo marcarla antes, y está bien.
        await propuestas.Cambiar(id, x => { if (x.Estado is not EstadoPropuesta.Ejecutada) x.MarcarEjecutada(); }, CancellationToken.None);
        registro.Anotar("ejecutada", p.Id);
        return new(true);
    }
}
