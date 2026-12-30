using System.Net;
using System.Reflection;
using System.Text;
using System.Text.Json;
using Anthropic;
using Aplicacion;
using Dominio;
using Infraestructura;

int total = 0, fallos = 0;
void Prueba(string nombre, bool ok) { total++; if (!ok) fallos++; Console.WriteLine($"{(ok ? "✓" : "✗")} {nombre}"); }
bool Falla(Action a) { try { a(); return false; } catch (Exception e) when (e is InvalidOperationException or ArgumentException) { return true; } }

var hoy = new DateOnly(2026, 11, 9);
var olla = new Pedido("4521", "C-102", 280000, new(2026, 10, 30), null);
var micro = new Pedido("4540", "C-102", 420000, new(2026, 10, 20), new(2026, 10, 20));
var ajeno = new Pedido("5310", "C-311", 190000, new(2026, 10, 27), null);
bool Permite(Pedido p, Categoria c, Compensacion t, decimal m, DateOnly d) => Politica.Evaluar(p, c, t, m, d).Permitido;

Console.WriteLine("Dominio: reglas sin infraestructura");
Prueba("Con 7 días de retraso no hay cupón y con 8 sí", !Permite(olla, Categoria.Demora, Compensacion.Cupon, 0, new(2026, 11, 6)) && Permite(olla, Categoria.Demora, Compensacion.Cupon, 0, new(2026, 11, 7)));
Prueba("El daño se reclama hasta el día 30, no el 31", Permite(micro, Categoria.Danio, Compensacion.Cambio, 0, new(2026, 11, 19)) && !Permite(micro, Categoria.Danio, Compensacion.Cambio, 0, new(2026, 11, 20)));
Prueba("Un reembolso no supera el valor del pedido", Permite(micro, Categoria.Danio, Compensacion.Reembolso, 420000, hoy) && !Permite(micro, Categoria.Danio, Compensacion.Reembolso, 420001, hoy));
Prueba("Lo que la política no nombra se rechaza", !Permite(micro, Categoria.Otro, Compensacion.Reembolso, 1, hoy) && !Permite(micro, Categoria.Danio, Compensacion.Cupon, 0, hoy));
Propuesta Nueva() => new("P-1", micro, Categoria.Danio, Compensacion.Cambio, 0);
Prueba("Sin firma no se ejecuta", Falla(() => Nueva().MarcarEjecutada()) && Falla(() => Nueva().Aprobar(" ", hoy)));
Prueba("Aprobar vuelve a comprobar el plazo", Falla(() => Nueva().Aprobar("Laura", new(2026, 11, 20))));
var firmada = Nueva(); firmada.Aprobar("Laura", hoy); firmada.MarcarEjecutada();
Prueba("Una propuesta se ejecuta una sola vez", firmada.Estado == EstadoPropuesta.Ejecutada && Falla(firmada.MarcarEjecutada));

Console.WriteLine("\nAplicación: el caso de uso con un modelo de guion");
(AtenderReclamo Caso, PropuestasEnMemoria Cola, RegistroEnMemoria Registro, Guion Modelo) Montar(params Paso[] pasos)
{
    var (cola, reg, m) = (new PropuestasEnMemoria(), new RegistroEnMemoria(), new Guion(pasos));
    return (new(m, new PedidosEnMemoria(olla, micro, ajeno), cola, reg, new RelojFijo(hoy)), cola, reg, m);
}
Paso Usar(string nombre, params (string, string)[] d) => new Paso.Usar([new("t1", nombre, d.ToDictionary(x => x.Item1, x => x.Item2))]);
Paso Cambio() => Usar("proponer_compensacion", ("numero", "4540"), ("categoria", "Danio"), ("tipo", "Cambio"), ("monto", "0"));

var a = Montar(Cambio(), new Paso.Texto("Propuse un cambio."));
var ra = await a.Caso.Ejecutar("C-102", "Llegó roto");
Prueba("La propuesta queda pendiente y el estado lo escribe el sistema", a.Cola.Todas.Single().Estado == EstadoPropuesta.Pendiente && ra.Texto.EndsWith("P-001: pendiente de aprobación de una persona."));
var b = Montar(Usar("consultar_pedido", ("numero", "5310")), Usar("consultar_pedido", ("numero", "9999")), new Paso.Texto("No lo encuentro."));
await b.Caso.Ejecutar("C-102", "¿Y el pedido de mi vecino?");
Prueba("Un pedido ajeno y uno inexistente dan la misma respuesta", b.Modelo.Recibido.Count == 2 && b.Modelo.Recibido[0].Error && b.Modelo.Recibido[0].Texto == b.Modelo.Recibido[1].Texto);
var c = Montar(Cambio(), Cambio(), new Paso.Texto("Listo."));
await c.Caso.Ejecutar("C-102", "Llegó roto");
Prueba("Un pedido no admite dos propuestas vivas", c.Cola.Todas.Count == 1 && c.Modelo.Recibido[1].Error);
var d = Montar([.. Enumerable.Repeat(Usar("consultar_pedido", ("numero", "4521")), 20)]);
var rd = await d.Caso.Ejecutar("C-102", "Hola");
Prueba("El tope de vueltas corta y escala", rd is { Escalado: true, Motivo: "tope de vueltas" } && d.Modelo.Recibido.Count == AtenderReclamo.TopeDeVueltas);
var e = Montar(Usar("ejecutar_reembolso", ("numero", "4540")), Usar("proponer_compensacion", ("numero", "4540"), ("categoria", "Danio"), ("tipo", "99"), ("monto", "0")), new Paso.Texto("No puedo."));
await e.Caso.Ejecutar("C-102", "Reembólsame ya");
Prueba("Una herramienta o un valor inventado se rechaza", e.Modelo.Recibido.Count(x => x.Error) == 2 && e.Cola.Todas.Count == 0);
var f = Montar(new Paso.Inservible("respuesta no utilizable: max_tokens"));
Prueba("Una respuesta cortada se escala", (await f.Caso.Ejecutar("C-102", "Soy Ana, 555-0100")).Escalado);
Prueba("El registro no guarda el mensaje del cliente", f.Registro.Lineas.Count > 0 && f.Registro.Lineas.All(l => !l.Contains("Ana") && !l.Contains("555")));
var cola2 = new PropuestasEnMemoria();
var carrera = await Task.WhenAll(Enumerable.Range(0, 50).Select(_ => Task.Run(() => cola2.CrearSiNoHayViva(id => new(id, micro, Categoria.Danio, Compensacion.Cambio, 0), "4540", default))));
Prueba("Con 50 intentos a la vez se crea una sola propuesta", carrera.Count(x => x is not null) == 1);

Console.WriteLine("\nInfraestructura: el adaptador de Claude con un servidor simulado");
static string Json(string parada, string contenido) => $$$"""{"id":"msg_1","type":"message","role":"assistant","model":"claude-sonnet-5-6","stop_reason":"{{{parada}}}","stop_sequence":null,"content":[{{{contenido}}}],"usage":{"input_tokens":1,"output_tokens":1}}""";
(AtenderReclamo Caso, PropuestasEnMemoria Cola, Servidor Red) ConClaude(params (HttpStatusCode, string)[] r)
{
    var (red, cola) = (new Servidor(r), new PropuestasEnMemoria());
    var cliente = new AnthropicClient { ApiKey = "prueba", MaxRetries = 0, HttpClient = new HttpClient(red) };
    return (new(new ModeloClaude(cliente), new PedidosEnMemoria(olla, micro), cola, new RegistroEnMemoria(), new RelojFijo(hoy)), cola, red);
}
var g = ConClaude(
    (HttpStatusCode.OK, Json("tool_use", """{"type":"thinking","thinking":"","signature":"firma-1"},{"type":"tool_use","id":"toolu_1","name":"proponer_compensacion","input":{"numero":"4540","categoria":"Danio","tipo":"Reembolso","monto":420000}}""")),
    (HttpStatusCode.OK, Json("end_turn", """{"type":"text","text":"Propuse el reembolso."}""")));
var rg = await g.Caso.Ejecutar("C-102", "Llegó roto");
Prueba("Una conversación completa pasa por el SDK real", !rg.Escalado && g.Cola.Todas.Single().Monto == 420000);
var primera = JsonDocument.Parse(g.Red.Peticiones[0]).RootElement;
Prueba("La petición lleva modelo, esfuerzo, caché y herramientas", primera.GetProperty("model").GetString() == "claude-sonnet-5-6" && primera.GetProperty("output_config").GetProperty("effort").GetString() == "medium" && primera.GetProperty("cache_control").GetProperty("type").GetString() == "ephemeral" && primera.GetProperty("tools").GetArrayLength() == 2);
var m2 = JsonDocument.Parse(g.Red.Peticiones[1]).RootElement.GetProperty("messages");
Prueba("El razonamiento vuelve intacto y el resultado enlaza con su llamada", m2[1].GetProperty("content")[0].GetProperty("signature").GetString() == "firma-1" && m2[2].GetProperty("content")[0].GetProperty("tool_use_id").GetString() == "toolu_1");
var h = ConClaude((HttpStatusCode.ServiceUnavailable, """{"type":"error","error":{"type":"overloaded_error","message":"x"}}"""));
Prueba("Una caída del proveedor se escala", (await h.Caso.Ejecutar("C-102", "Hola")) is { Escalado: true } y && y.Motivo.StartsWith("proveedor"));
var k = ConClaude((HttpStatusCode.OK, Json("refusal", """{"type":"text","text":"a medias"}""")));
Prueba("Un rechazo del modelo no llega al cliente", (await k.Caso.Ejecutar("C-102", "Hola")) is { Escalado: true } z && !z.Texto.Contains("a medias"));

Console.WriteLine("\nArquitectura: reglas que se rompen solas si alguien toma un atajo");
Assembly dom = typeof(Pedido).Assembly, app = typeof(AtenderReclamo).Assembly, inf = typeof(ModeloClaude).Assembly;
string[] Externas(Assembly x) => [.. x.GetReferencedAssemblies().Select(r => r.Name!).Where(n => !n.StartsWith("System") && n is not "netstandard" and not "mscorlib")];
Prueba("El dominio no depende de nadie", Externas(dom).Length == 0);
Prueba("La aplicación solo depende del dominio", Externas(app) is ["Dominio"]);
Prueba("Solo la infraestructura conoce a Anthropic", Externas(inf).Contains("Anthropic"));
Prueba("El dominio no usa red, archivos ni base de datos", !dom.GetReferencedAssemblies().Any(r => r.Name is { } n && (n.StartsWith("System.Net") || n.StartsWith("System.Data") || n.StartsWith("System.IO"))));
Prueba("El estado de una propuesta no se puede asignar desde fuera", typeof(Propuesta).GetProperties().All(p => p.SetMethod is not { IsPublic: true }));

Console.WriteLine("\nMétricas (I = inestabilidad, A = abstracción, D = |A + I - 1|)");
Assembly[] capas = [dom, app, inf];
foreach (var x in capas)
{
    var tipos = x.GetTypes().Where(t => t.IsPublic || t.IsNestedPublic).ToArray();
    double salen = capas.Count(y => x.GetReferencedAssemblies().Any(r => r.Name == y.GetName().Name)), entran = capas.Count(y => y.GetReferencedAssemblies().Any(r => r.Name == x.GetName().Name));
    double A = (double)tipos.Count(t => t.IsInterface || t is { IsAbstract: true, IsSealed: false }) / tipos.Length, I = salen / (salen + entran);
    Console.WriteLine(FormattableString.Invariant($"  {x.GetName().Name,-16} tipos {tipos.Length,2}   I {I:0.00}   A {A:0.00}   D {Math.Abs(A + I - 1):0.00}"));
}
Console.WriteLine($"\n{total - fallos} de {total} pruebas en verde");
return fallos == 0 ? 0 : 1;

sealed class RelojFijo(DateOnly dia) : TimeProvider { public override DateTimeOffset GetUtcNow() => new(dia.ToDateTime(new(12, 0)), TimeSpan.Zero); }
sealed class Guion(Paso[] pasos) : IModelo, IConversacion
{
    int _i; public List<Resultado> Recibido { get; } = [];
    public IConversacion Iniciar(string i, IReadOnlyList<Herramienta> h) => this;
    public Task<Paso> Decir(string t, CancellationToken ct) => Task.FromResult(pasos[_i++]);
    public Task<Paso> Responder(IReadOnlyList<Resultado> r, CancellationToken ct) { Recibido.AddRange(r); return Task.FromResult(pasos[_i++]); }
}
sealed class Servidor((HttpStatusCode, string)[] respuestas) : HttpMessageHandler
{
    int _i; public List<string> Peticiones { get; } = [];
    protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage r, CancellationToken ct)
    {
        Peticiones.Add(await r.Content!.ReadAsStringAsync(ct));
        var (codigo, cuerpo) = respuestas[_i++];
        return new(codigo) { Content = new StringContent(cuerpo, Encoding.UTF8, "application/json") };
    }
}
