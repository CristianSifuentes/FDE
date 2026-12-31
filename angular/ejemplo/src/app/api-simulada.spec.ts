import { HttpClient, provideHttpClient, withInterceptors } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { firstValueFrom } from 'rxjs';
import { apiSimulada } from './api-simulada';
import { HOY } from './reclamos/propuestas';
import { Sesion } from './sesion/sesion';

// El servidor simulado cumple lo que se le pedirá al real: no se fía de la pantalla.
describe('api simulada', () => {
  const decidir = (id: string) => firstValueFrom(TestBed.inject(HttpClient).post(`/api/propuestas/${id}/decision`, { decision: 'aprobar', motivo: '' }));
  beforeEach(() => {
    TestBed.configureTestingModule({
      providers: [provideHttpClient(withInterceptors([apiSimulada])), { provide: HOY, useValue: '2026-12-30' }],
    });
    TestBed.inject(Sesion).persona.set('Ana');
  });

  it('rechaza sin sesión', async () => {
    TestBed.inject(Sesion).persona.set(null);
    await expect(decidir('P-1')).rejects.toMatchObject({ status: 401 });
  });
  it('vuelve a aplicar la política', () => expect(decidir('P-3')).rejects.toMatchObject({ status: 409 }));
  it('no firma dos veces la misma', async () => {
    await decidir('P-1');
    await expect(decidir('P-1')).rejects.toMatchObject({ status: 409 });
  });
});
