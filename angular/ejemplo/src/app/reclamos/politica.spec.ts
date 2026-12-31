import { impedimento, Propuesta } from './politica';
import { propuesta } from './muestras';

const hoy = '2026-12-30';
const pedido = propuesta().pedido;

describe('política de compensaciones', () => {
  const casos: [string, Partial<Propuesta>, RegExp | null][] = [
    ['daño dentro de plazo', {}, null],
    ['daño justo en el día 30', { pedido: { ...pedido, entregado: '2026-11-30' } }, null],
    ['daño en el día 31', { pedido: { ...pedido, entregado: '2026-11-29' } }, /30 días/],
    ['daño sin entregar', { pedido: { ...pedido, entregado: null } }, /entregado/],
    ['reembolso mayor que el pedido', { monto: 120.01 }, /monto/],
    ['reembolso de cero', { monto: 0 }, /monto/],
    ['cambio con monto', { tipo: 'Cambio', monto: 5 }, /Solo un reembolso/],
    ['cambio sin monto', { tipo: 'Cambio', monto: 0 }, null],
    ['demora de 7 días', { categoria: 'Demora', tipo: 'Cupon', monto: 0, pedido: { ...pedido, estimada: '2026-12-05' } }, /7 días/],
    ['demora de 8 días', { categoria: 'Demora', tipo: 'Cupon', monto: 0, pedido: { ...pedido, estimada: '2026-12-04' } }, null],
    ['demora con reembolso', { categoria: 'Demora' }, /no contempla/],
    ['otro motivo', { categoria: 'Otro', tipo: 'Cupon', monto: 0 }, /no contempla/],
  ];
  it.each(casos)('%s', (_nombre, cambios, esperado) => {
    const motivo = impedimento(propuesta(cambios), hoy);
    if (esperado) expect(motivo).toMatch(esperado);
    else expect(motivo).toBeNull();
  });
});
