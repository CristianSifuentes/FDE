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
Prueba("Un reembolso de cero o negativo se rechaza", !Permite(micro, Categoria.Danio, Compensacion.Reembolso, 0, hoy) && !Permite(micro, Categoria.Danio, Compensacion.Reembolso, -1, hoy));
Prueba("Sin entrega no hay compensación por daño", !Permite(olla, Categoria.Danio, Compensacion.Cambio, 0, hoy) && !Permite(olla, Categoria.Danio, Compensacion.Reembolso, 100, hoy));
Prueba("Solo un reembolso lleva monto", !Permite(micro, Categoria.Danio, Compensacion.Cambio, 5, hoy) && !Permite(olla, Categoria.Demora, Compensacion.Cupon, 5, hoy));
Propuesta Nueva() => new("P-1", micro, Categoria.Danio, Compensacion.Cambio, 0);
Prueba("Sin firma no se ejecuta", Falla(() => Nueva().MarcarEjecutada()) && Falla(() => Nueva().Aprobar(" ", micro, hoy)));
Prueba("Aprobar vuelve a comprobar el plazo", Falla(() => Nueva().Aprobar("Laura", micro, new(2026, 11, 20))));
var firmada = Nueva(); firmada.Aprobar("Laura", micro, hoy); firmada.MarcarEjecutada();
Prueba("Una propuesta se ejecuta una sola vez", firmada.Estado == EstadoPropuesta.Ejecutada && Falla(firmada.MarcarEjecutada));

var dosFirmas = Nueva(); dosFirmas.Aprobar("Laura", micro, hoy); var negada = Nueva(); negada.Rechazar("Laura", "No aplica");
Prueba("Lo firmado no se vuelve a firmar", Falla(() => dosFirmas.Aprobar("Pedro", micro, hoy)) && Falla(() => dosFirmas.Rechazar("Pedro", "No aplica")) && dosFirmas.Firma == "Laura" && Falla(() => negada.Aprobar("Pedro", micro, hoy)));
// Dos hilos salen a la vez, muchas veces. Un solo éxito por propuesta, siempre.
bool UnaSolaVez(Func<Propuesta> crear, Action<Propuesta> accion)
{
    for (var n = 0; n < 5000; n++)
    {
        var p = crear(); var exitos = 0; using var salida = new Barrier(2);
        void Intento() { salida.SignalAndWait(); if (!Falla(() => accion(p))) Interlocked.Increment(ref exitos); }
        Parallel.Invoke(Intento, Intento);
        if (exitos != 1) return false;
    }
    return true;
}
Prueba("Dos firmas a la vez: solo entra una", UnaSolaVez(Nueva, p => p.Aprobar("Laura", micro, hoy)));
Prueba("Dos ejecuciones a la vez: solo entra una", UnaSolaVez(() => { var p = Nueva(); p.Aprobar("Laura", micro, hoy); return p; }, p => p.MarcarEjecutada()));

Console.WriteLine("\nAplicación: el caso de uso con un modelo de guion");
(AtenderReclamo Caso, PropuestasEnMemoria Cola, RegistroEnMemoria Registro, Guion Modelo) Montar(params Paso[] pasos)
{
    var (cola, reg, m) = (new PropuestasEnMemoria(), new RegistroEnMemoria(), new Guion(pasos));
    return (new(m, new PedidosEnMemoria(olla, micro, ajeno), cola, reg, new Calendario(new RelojFijo(hoy), Tienda.Zona)), cola, reg, m);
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
var c2 = Montar(Cambio(), new Paso.Texto("Listo."), Cambio(), new Paso.Texto("Listo."), Cambio(), new Paso.Texto("Listo."));
await c2.Caso.Ejecutar("C-102", "Llegó roto"); c2.Cola.Todas[0].Rechazar("Laura", "No aplica");
await c2.Caso.Ejecutar("C-102", "Insisto"); var otraVez = c2.Cola.Todas.Count == 2;
if (otraVez) { c2.Cola.Todas[1].Aprobar("Laura", micro, hoy); c2.Cola.Todas[1].MarcarEjecutada(); }
await c2.Caso.Ejecutar("C-102", "Quiero otro");
Prueba("Rechazada deja sitio a otra; ejecutada, no", otraVez && c2.Cola.Todas.Count == 2 && c2.Modelo.Recibido[^1].Error);
var noche = new DateTimeOffset(2026, 11, 19, 19, 30, 0, TimeSpan.FromHours(-6));   // día 30 en la tienda; en UTC ya es 31
DateOnly Dia(DateTimeOffset t) => new Calendario(new RelojExacto(t), Tienda.Zona).Hoy;
Prueba("El plazo se cuenta con el día de la tienda", Dia(noche) == new DateOnly(2026, 11, 19) && Dia(noche.AddHours(4.5)) == new DateOnly(2026, 11, 20));
var d = Montar([.. Enumerable.Repeat(Usar("consultar_pedido", ("numero", "4521")), 20)]);
var rd = await d.Caso.Ejecutar("C-102", "Hola");
Prueba("El tope de vueltas corta y escala", rd is { Escalado: true, Motivo: "tope de vueltas" } && d.Modelo.Recibido.Count == AtenderReclamo.TopeDeVueltas);
var e = Montar(Usar("ejecutar_reembolso", ("numero", "4540")), Usar("proponer_compensacion", ("numero", "4540"), ("categoria", "Danio"), ("tipo", "99"), ("monto", "0")), new Paso.Texto("No puedo."));
await e.Caso.Ejecutar("C-102", "Reembólsame ya");
Prueba("Una herramienta o un valor inventado se rechaza", e.Modelo.Recibido.Count(x => x.Error) == 2 && e.Cola.Todas.Count == 0);
var f = Montar(new Paso.Inservible("respuesta no utilizable: max_tokens"));
Prueba("Una respuesta cortada se escala", (await f.Caso.Ejecutar("C-102", "Soy Ana, 555-0100")).Escalado);
var f2 = Montar(Cambio(), Usar("Ana 555-0100"), new Paso.Texto("Listo."));   // también por el camino normal, y con una herramienta inventada
await f2.Caso.Ejecutar("C-102", "Soy Ana, 555-0100");
string[] lineas = [.. f.Registro.Lineas, .. f2.Registro.Lineas];
Prueba("El registro no guarda el mensaje del cliente", lineas.Length == 3 && lineas.All(l => !l.Contains("Ana") && !l.Contains("555")));
var cola2 = new PropuestasEnMemoria();
var carrera = await Task.WhenAll(Enumerable.Range(0, 50).Select(_ => Task.Run(() => cola2.CrearSiElPedidoEstaLibre(id => new(id, micro, Categoria.Danio, Compensacion.Cambio, 0), "4540", default))));
Prueba("Con 50 intentos a la vez se crea una sola propuesta", carrera.Count(x => x is not null) == 1);

Console.WriteLine("\nAplicación: firmar y entregar");
var ana = new Persona("ana", PuedeFirmar: true); var becario = new Persona("leo", PuedeFirmar: false);
Mesa Preparar(decimal monto = 420000, DateOnly? dia = null, Pedido? ahora = null, ICompensaciones? pagos = null)
{
    var (cola, reg, simulado) = (new PropuestasEnMemoria(), new RegistroEnMemoria(), new CompensacionesEnMemoria());
    cola.CrearSiElPedidoEstaLibre(id => new(id, micro, Categoria.Danio, Compensacion.Reembolso, monto), micro.Numero, default).Wait();
    return new(cola, reg, simulado, new(cola, new PedidosEnMemoria(ahora ?? micro), reg, new Calendario(new RelojFijo(dia ?? hoy), Tienda.Zona)), new(cola, pagos ?? simulado, reg));
}
static async Task<Operacion> Intentar(Func<Task<Operacion>> f) { try { return await f(); } catch (Exception e) { return new(true, "EXCEPCIÓN " + e.GetType().Name); } }
var n1 = Preparar();
var antes = await Intentar(() => n1.Entrega.Ejecutar("P-001")); var firma1 = await n1.Firma.Aprobar(ana, "P-001"); var despues = await n1.Entrega.Ejecutar("P-001");
Prueba("El camino completo: proponer, firmar y entregar", !antes.Hecha && firma1.Hecha && despues.Hecha && n1.P.Estado == EstadoPropuesta.Ejecutada && n1.P.Firma == "ana" && n1.Pagos.Entregas.Values.SequenceEqual([420000m]));
var n2 = Preparar();
Prueba("Sin permiso no se aprueba ni se rechaza, y queda anotado", !(await n2.Firma.Aprobar(becario, "P-001")).Hecha && !(await n2.Firma.Rechazar(becario, "P-001", "x")).Hecha && !(await n2.Firma.Aprobar(new(" ", true), "P-001")).Hecha && n2.P.Estado == EstadoPropuesta.Pendiente && n2.Registro.Lineas.Count(l => l.StartsWith("firma sin permiso")) == 3);
var n3 = Preparar(dia: new(2026, 11, 20)); var r3 = await n3.Firma.Aprobar(ana, "P-001");
Prueba("Al firmar cuenta el día de la tienda, y el motivo llega a quien firma", !r3.Hecha && r3.Motivo.Contains("30 días") && n3.P.Estado == EstadoPropuesta.Pendiente);
var n4 = Preparar(ahora: micro with { Valor = 100000 }); var n5 = Preparar(ahora: ajeno);
Prueba("Al firmar se usa el pedido de ahora, no el guardado", !(await n4.Firma.Aprobar(ana, "P-001")).Hecha && !(await n5.Firma.Aprobar(ana, "P-001")).Hecha && n4.P.Estado == EstadoPropuesta.Pendiente);
Prueba("Nadie aprueba con los datos de otro pedido", Falla(() => Nueva().Aprobar("Laura", ajeno with { Entregado = hoy }, hoy)));
var n6 = Preparar(); var sinMotivo = await n6.Firma.Rechazar(ana, "P-001", " "); var conMotivo = await n6.Firma.Rechazar(ana, "P-001", "Cliente 555-0100 desistió");
Prueba("Rechazar exige un motivo, que no va al registro", !sinMotivo.Hecha && conMotivo.Hecha && n6.P.MotivoDeRechazo!.Contains("desistió") && n6.Registro.Lineas.All(l => !l.Contains("555")) && !(await n6.Entrega.Ejecutar("P-001")).Hecha && n6.Pagos.Entregas.Count == 0);
Prueba("Una propuesta que no existe no rompe nada", !(await n6.Firma.Aprobar(ana, "P-999")).Hecha && !(await n6.Firma.Rechazar(ana, "P-999", "x")).Hecha && !(await n6.Entrega.Ejecutar("P-999")).Hecha);

var real = new CompensacionesEnMemoria(); var n7 = Preparar(pagos: new RespuestaPerdida(real)); await n7.Firma.Aprobar(ana, "P-001");
var perdida = await n7.Entrega.Ejecutar("P-001"); var enMedio = n7.P.Estado; var repetida = await n7.Entrega.Ejecutar("P-001");
Prueba("Si se pierde la respuesta del pago, repetir no paga dos veces", perdida is { Hecha: false, Reintentar: true } && enMedio == EstadoPropuesta.Aprobada && repetida.Hecha && real.Entregas.Count == 1);
var rechaza = new PagoRechazado(); var n8 = Preparar(pagos: rechaza); await n8.Firma.Aprobar(ana, "P-001"); var r8 = await n8.Entrega.Ejecutar("P-001");
Prueba("Un pago rechazado no se marca como entregado ni se repite", r8 is { Hecha: false, Reintentar: false } && n8.P.Estado == EstadoPropuesta.NoEntregada && !(await n8.Entrega.Ejecutar("P-001")).Hecha && rechaza.Veces == 1);
Task<Propuesta?> Otra(Mesa m) => m.Cola.CrearSiElPedidoEstaLibre(id => new(id, micro, Categoria.Danio, Compensacion.Cambio, 0), micro.Numero, default);
var ocupado = await Otra(n8) is null; var cierre = await n8.Firma.Rechazar(ana, "P-001", "Cuenta cerrada; se ofrecerá un cambio");
Prueba("Tras un pago rechazado, una persona cierra y el pedido queda libre", ocupado && cierre.Hecha && n8.P is { Firma: "ana", RechazadaPor: "ana" } && await Otra(n8) is not null);
var nA = Preparar(pagos: new RespuestaPerdida(new CompensacionesEnMemoria())); await nA.Firma.Aprobar(ana, "P-001"); await nA.Entrega.Ejecutar("P-001");
Prueba("Con el pago en duda no se puede rechazar: quizá ya salió", !(await nA.Firma.Rechazar(ana, "P-001", "Me arrepentí")).Hecha && await Otra(nA) is null);
var pisa = new OtroTerminaAntes(); var nB = Preparar(pagos: pisa); pisa.Otro = () => nB.Cola.Todas[0].MarcarEjecutada(); await nB.Firma.Aprobar(ana, "P-001");
var rB = await Intentar(() => nB.Entrega.Ejecutar("P-001"));
Prueba("Si otro proceso la marcó antes, se da por hecha", rB is { Hecha: true, Motivo: "" } && nB.P.Estado == EstadoPropuesta.Ejecutada);
var n9 = Preparar(); await n9.Firma.Aprobar(ana, "P-001");
var aLaVez = await Task.WhenAll(Enumerable.Range(0, 50).Select(_ => Task.Run(() => n9.Entrega.Ejecutar("P-001"))));
Prueba("Con 50 entregas a la vez se paga una sola", aLaVez.All(x => x.Hecha) && n9.Pagos.Entregas.Count == 1 && n9.P.Estado == EstadoPropuesta.Ejecutada);
using var corte = new CancellationTokenSource(); var n10 = Preparar(pagos: new CancelaAlPagar(corte)); await n10.Firma.Aprobar(ana, "P-001");
Prueba("Si se cancela justo después de pagar, queda anotado", (await Intentar(() => n10.Entrega.Ejecutar("P-001", corte.Token))).Hecha && n10.P.Estado == EstadoPropuesta.Ejecutada);

Console.WriteLine("\nInfraestructura: el adaptador de Claude con un servidor simulado");
static string Json(string parada, string contenido) => $$$"""{"id":"msg_1","type":"message","role":"assistant","model":"claude-sonnet-5-6","stop_reason":"{{{parada}}}","stop_sequence":null,"content":[{{{contenido}}}],"usage":{"input_tokens":1,"output_tokens":1}}""";
(AtenderReclamo Caso, PropuestasEnMemoria Cola, Servidor Red) ConClaude(params (HttpStatusCode, string)[] r)
{
    var (red, cola) = (new Servidor(r), new PropuestasEnMemoria());
    var cliente = new AnthropicClient { ApiKey = "prueba", MaxRetries = 0, HttpClient = new HttpClient(red) };
    return (new(new ModeloClaude(cliente), new PedidosEnMemoria(olla, micro), cola, new RegistroEnMemoria(), new Calendario(new RelojFijo(hoy), Tienda.Zona)), cola, red);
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

sealed record Mesa(PropuestasEnMemoria Cola, RegistroEnMemoria Registro, CompensacionesEnMemoria Pagos, FirmarPropuesta Firma, EjecutarPropuesta Entrega) { public Propuesta P => Cola.Todas[0]; }
/// <summary>La primera vez paga, pero la respuesta no llega.</summary>
sealed class RespuestaPerdida(ICompensaciones real) : ICompensaciones
{
    int _veces;
    public async Task<string?> Entregar(string clave, string pedido, Compensacion tipo, decimal monto, CancellationToken ct)
    {
        var r = await real.Entregar(clave, pedido, tipo, monto, ct);
        return ++_veces == 1 ? throw new EntregaSinConfirmar() : r;
    }
}
sealed class PagoRechazado : ICompensaciones { public int Veces; public Task<string?> Entregar(string c, string p, Compensacion t, decimal m, CancellationToken ct) { Veces++; return Task.FromResult<string?>("Cuenta cerrada."); } }
sealed class OtroTerminaAntes : ICompensaciones { public Action Otro = () => { }; public Task<string?> Entregar(string c, string p, Compensacion t, decimal m, CancellationToken ct) { Otro(); return Task.FromResult<string?>(null); } }
sealed class CancelaAlPagar(CancellationTokenSource corte) : ICompensaciones { public Task<string?> Entregar(string c, string p, Compensacion t, decimal m, CancellationToken ct) { corte.Cancel(); return Task.FromResult<string?>(null); } }
sealed class RelojFijo(DateOnly dia) : TimeProvider { public override DateTimeOffset GetUtcNow() => new(dia.ToDateTime(new(12, 0)), TimeSpan.Zero); }
sealed class RelojExacto(DateTimeOffset t) : TimeProvider { public override DateTimeOffset GetUtcNow() => t.ToUniversalTime(); }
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
