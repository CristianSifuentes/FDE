import { provideHttpClientTesting, HttpTestingController } from '@angular/common/http/testing';
import { TestBed } from '@angular/core/testing';
import { provideRouter, Router, withComponentInputBinding } from '@angular/router';
import { RouterTestingHarness } from '@angular/router/testing';
import { routes } from './app.routes';
import { propuesta } from './reclamos/muestras';
import { Propuesta } from './reclamos/politica';
import { HOY } from './reclamos/propuestas';
import { Sesion } from './sesion/sesion';

// Rutas, guardián, componentes y servicio reales. Solo la red es falsa.
describe('pantallas', () => {
  let http: HttpTestingController, app: RouterTestingHarness;
  const $ = <T extends HTMLElement>(css: string) => app.fixture.nativeElement.querySelector(css) as T;
  const texto = () => (app.fixture.nativeElement as HTMLElement).textContent ?? '';
  const estable = () => app.fixture.whenStable();

  async function abrir(url: string, lista: Propuesta[] | null = [propuesta()]) {
    TestBed.inject(Sesion).persona.set('Ana');
    await app.navigateByUrl(url);
    const peticion = http.expectOne('/api/propuestas');
    if (lista) peticion.flush(lista);
    else peticion.flush('', { status: 500, statusText: 'Error' });
    await estable();
  }
  async function firmar(decision?: 'aprobar' | 'rechazar', motivo = '') {
    if (decision) $(`input[value=${decision}]`).click();
    const caja = $<HTMLTextAreaElement>('textarea');
    caja.value = motivo;
    caja.dispatchEvent(new Event('input'));
    $('button[type=submit]').click();
    await new Promise((r) => setTimeout(r));
  }

  async function recarga(lista: Propuesta[]) {
    await vi.waitFor(() => { TestBed.tick(); http.expectOne('/api/propuestas').flush(lista); });
    await estable();
  }

  beforeEach(async () => {
    TestBed.configureTestingModule({
      providers: [provideHttpClientTesting(), provideRouter(routes, withComponentInputBinding()), { provide: HOY, useValue: '2026-12-30' }],
    });
    http = TestBed.inject(HttpTestingController);
    app = await RouterTestingHarness.create();
  });
  afterEach(() => http.verify());

  it('sin sesión lleva a entrar y luego devuelve a la página pedida', async () => {
    await app.navigateByUrl('/propuestas/P-1');
    expect(TestBed.inject(Router).url).toBe('/entrar?volver=%2Fpropuestas%2FP-1');
    $('button').click();
    await vi.waitFor(() => expect(TestBed.inject(Router).url).toBe('/propuestas/P-1'));
    TestBed.tick();
    http.expectOne('/api/propuestas').flush([]);
  });

  it('muestra las pendientes y filtra por la URL', async () => {
    await abrir('/propuestas', [propuesta(), propuesta({ id: 'P-2', estado: 'Aprobada', pedido: { ...propuesta().pedido, numero: '2000' } })]);
    expect(texto()).toContain('1042');
    expect(texto()).not.toContain('2000');
    await app.navigateByUrl('/propuestas?estado=Aprobada');
    await estable();
    expect(texto()).toContain('2000');
    expect(texto()).not.toContain('1042');
  });

  it('busca sin distinguir mayúsculas', async () => {
    await abrir('/propuestas', [propuesta(), propuesta({ id: 'P-2', pedido: { ...propuesta().pedido, numero: '2000', cliente: 'Iván' } })]);
    const caja = $<HTMLInputElement>('input[type=search]');
    caja.value = 'LUZ';
    caja.dispatchEvent(new Event('input'));
    await estable();
    expect(texto()).toContain('1 de 2');
  });

  it('un fallo de la API se ve y se puede reintentar', async () => {
    await abrir('/propuestas', null);
    expect($('[role=alert]').textContent).toContain('No se pudieron cargar');
    $('[role=alert] button').click();
    TestBed.tick();
    http.expectOne('/api/propuestas').flush([propuesta()]);
    await estable();
    expect(texto()).toContain('1042');
  });

  it('el texto del modelo se muestra, no se ejecuta', async () => {
    await abrir('/propuestas/P-1', [propuesta({ borrador: '<img src=x onerror="alert(1)"> Hola' })]);
    expect($('blockquote img')).toBeNull();
    expect($('blockquote').textContent).toContain('<img');
  });

  it('sin elegir no envía nada', async () => {
    await abrir('/propuestas/P-1');
    await firmar();
    await estable();
    expect(texto()).toContain('Elige aprobar o rechazar.');
  });

  it('rechazar exige motivo', async () => {
    await abrir('/propuestas/P-1');
    await firmar('rechazar');
    await estable();
    expect(texto()).toContain('Explica por qué la rechazas.');
  });

  it('no deja aprobar lo que la política impide', async () => {
    await abrir('/propuestas/P-1', [propuesta({ monto: 500 })]);
    await firmar('aprobar');
    await estable();
    expect(texto()).toContain('No se puede aprobar algo que la política no permite.');
  });

  it('aprueba, no envía quién firma y espera al servidor para cambiar la pantalla', async () => {
    await abrir('/propuestas/P-1');
    await firmar('aprobar');
    const envio = http.expectOne({ method: 'POST', url: '/api/propuestas/P-1/decision' });
    expect(envio.request.body).toEqual({ decision: 'aprobar', motivo: '' });
    TestBed.tick();
    expect($<HTMLButtonElement>('button[type=submit]').disabled).toBe(true);
    expect(texto()).toContain('Pendiente');
    envio.flush(null);
    await recarga([propuesta({ estado: 'Aprobada', firma: 'Ana' })]);
    expect(texto()).toContain('Firmada por Ana.');
  });

  it('si el servidor dice que no, enseña su motivo y vuelve a cargar', async () => {
    await abrir('/propuestas/P-1');
    await firmar('aprobar');
    http.expectOne('/api/propuestas/P-1/decision').flush({ title: 'El plazo venció.' }, { status: 409, statusText: 'Conflict' });
    await recarga([propuesta()]);
    expect(texto()).toContain('El plazo venció.');
  });

  it('si otra persona se adelantó, muestra quién firmó', async () => {
    await abrir('/propuestas/P-1');
    await firmar('aprobar');
    http.expectOne('/api/propuestas/P-1/decision').flush({ title: 'Ya está aprobada.' }, { status: 409, statusText: 'Conflict' });
    await recarga([propuesta({ estado: 'Aprobada', firma: 'Luis' })]);
    expect(texto()).toContain('Firmada por Luis.');
  });
});
