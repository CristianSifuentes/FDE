import { HttpClient, httpResource } from '@angular/common/http';
import { inject, InjectionToken, Service } from '@angular/core';
import { firstValueFrom } from 'rxjs';
import { Propuesta } from './politica';

/** La fecha entra por aquí para poder fijarla en las pruebas. */
export const HOY = new InjectionToken<string>('HOY', { factory: () => new Date().toLocaleDateString('sv') });

export interface Decision {
  decision: 'aprobar' | 'rechazar';
  motivo: string;
}

@Service()
export class Propuestas {
  private readonly http = inject(HttpClient);
  readonly lista = httpResource<Propuesta[]>(() => '/api/propuestas');

  /** Sin actualización optimista: hay dinero de por medio, la pantalla espera la respuesta del servidor. */
  async decidir(id: string, decision: Decision): Promise<void> {
    try {
      await firstValueFrom(this.http.post(`/api/propuestas/${encodeURIComponent(id)}/decision`, decision));
    } finally {
      this.lista.reload(); // también si falla: otra persona pudo adelantarse, o la respuesta perderse después de guardar
    }
  }
}
