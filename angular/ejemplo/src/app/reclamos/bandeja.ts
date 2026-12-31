import { CurrencyPipe } from '@angular/common';
import { Component, computed, inject, input, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Propuestas } from './propuestas';

@Component({
  selector: 'app-bandeja',
  imports: [CurrencyPipe, RouterLink],
  template: `
    <h1>Propuestas del agente</h1>
    <nav aria-label="Filtro por estado">
      @for (e of estados; track e) {
        <a [routerLink]="[]" [queryParams]="{ estado: e }" [attr.aria-current]="e === filtro() ? 'page' : null">{{ e }}</a>
      }
    </nav>
    <label>Buscar por pedido o cliente <input type="search" #q (input)="busqueda.set(q.value)" /></label>

    @if (lista.error()) {
      <p role="alert">No se pudieron cargar las propuestas. <button type="button" (click)="lista.reload()">Reintentar</button></p>
    } @else if (!lista.hasValue()) {
      <p role="status">Cargando…</p>
    } @else {
      <p role="status">{{ visibles().length }} de {{ lista.value().length }}</p>
      <ul>
        @for (p of visibles(); track p.id) {
          <li>
            <a [routerLink]="['/propuestas', p.id]">Pedido {{ p.pedido.numero }} · {{ p.pedido.cliente }}</a>
            <span>{{ p.tipo }} {{ p.monto ? (p.monto | currency: 'USD') : '' }}</span>
          </li>
        } @empty {
          <li>No hay propuestas con este filtro.</li>
        }
      </ul>
    }
  `,
})
export class Bandeja {
  /** Llega de ?estado=… El filtro vive en la URL: se puede compartir y sobrevive a recargar. */
  readonly estado = input<string>();
  protected readonly estados = ['Pendiente', 'Aprobada', 'Rechazada', 'Ejecutada'] as const;
  protected readonly lista = inject(Propuestas).lista;
  protected readonly busqueda = signal('');
  protected readonly filtro = computed(() => this.estados.find((e) => e === this.estado()) ?? 'Pendiente');
  protected readonly visibles = computed(() => {
    const texto = this.busqueda().trim().toLowerCase();
    return (this.lista.hasValue() ? this.lista.value() : []).filter(
      (p) => p.estado === this.filtro() && `${p.pedido.numero} ${p.pedido.cliente}`.toLowerCase().includes(texto),
    );
  });
}
