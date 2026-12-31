import { Propuesta } from './politica';

/** Datos para las pruebas: una propuesta válida que cada prueba cambia en lo que le importa. */
export const propuesta = (cambios: Partial<Propuesta> = {}): Propuesta => ({
  id: 'P-1',
  pedido: { numero: '1042', cliente: 'Luz Ríos', valor: 120, estimada: '2026-12-10', entregado: '2026-12-12' },
  categoria: 'Danio', tipo: 'Reembolso', monto: 80, borrador: 'Lamentamos el daño.', estado: 'Pendiente', firma: null,
  ...cambios,
});
