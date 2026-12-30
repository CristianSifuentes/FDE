using System.Text.Json;
using Anthropic;
using Anthropic.Exceptions;
using Anthropic.Models.Messages;
using Aplicacion;
namespace Infraestructura;

/// <summary>El único archivo que conoce a Anthropic. Traduce en ambos sentidos y no decide nada del negocio.</summary>
public sealed class ModeloClaude(AnthropicClient cliente, string modelo = "claude-sonnet-5-6") : IModelo
{
    public IConversacion Iniciar(string instrucciones, IReadOnlyList<Herramienta> herramientas) =>
        new Conversacion(cliente, modelo, instrucciones, [.. herramientas.Select(Traducir)]);

    static ToolUnion Traducir(Herramienta h) => new Tool
    {
        Name = h.Nombre,
        Description = h.Descripcion,
        InputSchema = new()
        {
            Properties = h.Parametros.ToDictionary(p => p.Nombre, p => JsonSerializer.SerializeToElement(
                p.Valores is null ? (object)new { type = p.Tipo, description = p.Descripcion }
                                  : new { type = p.Tipo, description = p.Descripcion, @enum = p.Valores })),
            Required = [.. h.Parametros.Select(p => p.Nombre)],
        },
    };

    sealed class Conversacion(AnthropicClient cliente, string modelo, string instrucciones, List<ToolUnion> herramientas) : IConversacion
    {
        readonly List<MessageParam> _historial = [];

        public Task<Paso> Decir(string texto, CancellationToken ct)
        {
            _historial.Add(new UserMessageParam { Content = texto });
            return Pedir(ct);
        }

        public Task<Paso> Responder(IReadOnlyList<Resultado> resultados, CancellationToken ct)
        {
            List<ContentBlockParam> bloques = [.. resultados.Select(r => (ContentBlockParam)new ToolResultBlockParam
                { ToolUseID = r.Id, Content = r.Texto, IsError = r.Error })];
            _historial.Add(new UserMessageParam { Content = bloques });
            return Pedir(ct);
        }

        async Task<Paso> Pedir(CancellationToken ct)
        {
            Message r;
            try
            {
                r = await cliente.Messages.Create(new MessageCreateParams
                {
                    Model = modelo, MaxTokens = 16000, System = instrucciones, Tools = herramientas,
                    Messages = [.. _historial], OutputConfig = new() { Effort = Effort.Medium },
                    CacheControl = new(),
                }, ct);
            }
            catch (AnthropicException e) { throw new ModeloNoDisponible($"proveedor: {e.GetType().Name}", e); }

            // El contenido vuelve intacto, incluido el razonamiento: la API lo exige para continuar.
            List<ContentBlockParam> contenido = [.. r.Content.Select(b =>
                JsonSerializer.Deserialize<ContentBlockParam>(JsonSerializer.SerializeToElement(b))!)];
            _historial.Add(new AssistantMessageParam { Content = contenido });

            var texto = string.Concat(r.Content.Select(b => b.TryPickText(out var t) ? t.Text : "")).Trim();
            var llamadas = new List<Llamada>();
            foreach (var b in r.Content)
                if (b.TryPickToolUse(out var u))
                    llamadas.Add(new(u.ID, u.Name, u.Input.ToDictionary(x => x.Key, x => x.Value.ToString())));

            var motivo = r.StopReason?.Raw() ?? "sin motivo";
            return motivo switch   // primero por qué terminó; después el contenido
            {
                "tool_use" when llamadas.Count > 0 => new Paso.Usar(llamadas),
                "end_turn" when texto.Length > 0 => new Paso.Texto(texto),
                _ => new Paso.Inservible($"respuesta no utilizable: {motivo}"),
            };
        }
    }
}
