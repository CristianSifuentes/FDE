import { HttpErrorResponse, HttpInterceptorFn, HttpResponse } from '@angular/common/http';
import { inject, Service } from '@angular/core';
import { of, throwError } from 'rxjs';
import { impedimento, Propuesta } from './reclamos/politica';
import { Decision, HOY } from './reclamos/propuestas';
import { Sesion } from './sesion/sesion';

const base = { estado: 'Pendiente', firma: null } as const;

/** Hace de servidor mientras no haya uno. Bórrala al conectar la API real; las pantallas no cambian. */
@Service()
export class BaseSimulada {
  propuestas: Propuesta[] = [
    { ...base, id: 'P-1', categoria: 'Danio', tipo: 'Reembolso', monto: 80, borrador: 'Lamentamos el golpe en la lámpara. Proponemos devolverte 80 USD.',
      pedido: { numero: '1042', cliente: 'Luz Ríos', valor: 120, estimada: '2026-12-10', entregado: '2026-12-12' } },
    { ...base, id: 'P-2', categoria: 'Demora', tipo: 'Cupon', monto: 0, borrador: 'Tu pedido lleva doce días de retraso. Te ofrecemos un cupón.',
      pedido: { numero: '1077', cliente: 'Iván Soto', valor: 60, estimada: '2026-12-18', entregado: null } },
    { ...base, id: 'P-3', categoria: 'Danio', tipo: 'Cambio', monto: 0, borrador: 'Podemos cambiar la pieza dañada.',
      pedido: { numero: '0951', cliente: 'Mar Vega', valor: 200, estimada: '2026-10-30', entregado: '2026-11-02' } },
  ];
}

const falla = (status: number, title: string) => throwError(() => new HttpErrorResponse({ status, error: { title } }));

export const apiSimulada: HttpInterceptorFn = (peticion, seguir) => {
  if (!peticion.url.startsWith('/api/propuestas')) return seguir(peticion);
  const db = inject(BaseSimulada), hoy = inject(HOY), firma = inject(Sesion).persona();
  if (!firma) return falla(401, 'Sin sesión.');
  if (peticion.method === 'GET') return of(new HttpResponse({ status: 200, body: db.propuestas }));

  const p = db.propuestas.find((x) => x.id === decodeURIComponent(peticion.url.split('/')[3]));
  if (!p) return falla(404, 'No existe.');
  if (p.estado !== 'Pendiente') return falla(409, `La propuesta ya está ${p.estado.toLowerCase()}.`);
  const { decision } = peticion.body as Decision;
  const motivo = decision === 'aprobar' ? impedimento(p, hoy) : null;
  if (motivo) return falla(409, motivo);
  db.propuestas = db.propuestas.map((x) => (x === p ? { ...p, firma, estado: decision === 'aprobar' ? 'Aprobada' : 'Rechazada' } : x));
  return of(new HttpResponse({ status: 204 }));
};
