// Reglas del negocio en TypeScript puro: sin Angular, sin red. Las mismas que ../../arquitectura/ejemplo/Dominio.
// En pantalla solo sirven para avisar antes. Quien decide es el servidor, que las vuelve a aplicar.
export type Estado = 'Pendiente' | 'Aprobada' | 'Rechazada' | 'Ejecutada';

export interface Propuesta {
  readonly id: string;
  readonly pedido: { numero: string; cliente: string; valor: number; estimada: string; entregado: string | null };
  readonly categoria: 'Danio' | 'Demora' | 'Otro';
  readonly tipo: 'Cambio' | 'Reembolso' | 'Cupon';
  readonly monto: number;
  readonly borrador: string; // texto escrito por el modelo: se muestra, nunca se interpreta
  readonly estado: Estado;
  readonly firma: string | null;
}

export const DIAS_PARA_RECLAMAR_DANIO = 30;
export const DIAS_MINIMOS_DE_DEMORA = 7;

const dias = (desde: string, hasta: string) => Math.round((Date.parse(hasta) - Date.parse(desde)) / 86_400_000);

/** Devuelve el motivo por el que no se permite, o null si se permite. Fechas en formato AAAA-MM-DD. */
export function impedimento({ pedido, categoria, tipo, monto }: Propuesta, hoy: string): string | null {
  if (categoria === 'Danio' && tipo !== 'Cupon') {
    if (!pedido.entregado) return 'El pedido no figura como entregado.';
    if (dias(pedido.entregado, hoy) > DIAS_PARA_RECLAMAR_DANIO)
      return `Pasaron más de ${DIAS_PARA_RECLAMAR_DANIO} días desde la entrega.`;
    if (tipo === 'Reembolso')
      return monto > 0 && monto <= pedido.valor ? null : 'El monto debe ser mayor que cero y no superar el valor del pedido.';
  }
  if (tipo !== 'Reembolso' && monto !== 0) return 'Solo un reembolso lleva monto.';
  if (categoria === 'Danio' && tipo === 'Cambio') return null;
  if (categoria === 'Demora' && tipo === 'Cupon')
    return dias(pedido.estimada, pedido.entregado ?? hoy) > DIAS_MINIMOS_DE_DEMORA
      ? null
      : `El cupón exige más de ${DIAS_MINIMOS_DE_DEMORA} días de retraso.`;
  return 'La política no contempla esa compensación.';
}
