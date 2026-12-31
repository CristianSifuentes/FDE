import { CurrencyPipe } from '@angular/common';
import { HttpErrorResponse } from '@angular/common/http';
import { Component, computed, inject, input, signal } from '@angular/core';
import { form, FormField, FormRoot, required, validate } from '@angular/forms/signals';
import { RouterLink } from '@angular/router';
import { impedimento } from './politica';
import { Decision, HOY, Propuestas } from './propuestas';

@Component({
  selector: 'app-revision',
  imports: [CurrencyPipe, FormField, FormRoot, RouterLink],
  template: `
    <a routerLink="/propuestas">Volver</a>
    @if (propuesta(); as p) {
      <h1>Pedido {{ p.pedido.numero }}</h1>
      <p>{{ p.pedido.cliente }} · {{ p.tipo }} {{ p.monto ? (p.monto | currency: 'USD') : '' }} · <strong>{{ p.estado }}</strong></p>
      <h2>Borrador del agente</h2>
      <blockquote>{{ p.borrador }}</blockquote>

      @if (p.estado === 'Pendiente') {
        @if (impedimento(); as motivo) {
          <p role="alert">La política no permite aprobarla: {{ motivo }}</p>
        }
        <form [formRoot]="formulario">
          <fieldset>
            <legend>Tu decisión</legend>
            <label><input type="radio" value="aprobar" [formField]="formulario.decision" /> Aprobar</label>
            <label><input type="radio" value="rechazar" [formField]="formulario.decision" /> Rechazar</label>
          </fieldset>
          <label>Motivo <textarea [formField]="formulario.motivo"></textarea></label>
          @for (e of errores(); track $index) {
            <p role="alert">{{ e.message }}</p>
          }
          <button type="submit" [disabled]="formulario().submitting()">Firmar</button>
        </form>
      } @else {
        <p>Firmada por {{ p.firma }}.</p>
      }
    } @else if (lista.isLoading()) {
      <p role="status">Cargando…</p>
    } @else {
      <p role="alert">{{ lista.error() ? 'No se pudo cargar la propuesta.' : 'Esa propuesta no existe.' }}</p>
    }
  `,
})
export class Revision {
  readonly id = input.required<string>();
  private readonly propuestas = inject(Propuestas);
  private readonly hoy = inject(HOY);
  protected readonly lista = this.propuestas.lista;
  protected readonly propuesta = computed(() =>
    this.lista.hasValue() ? this.lista.value().find((p) => p.id === this.id()) : undefined,
  );
  protected readonly impedimento = computed(() => {
    const p = this.propuesta();
    return p ? impedimento(p, this.hoy) : null;
  });

  private readonly modelo = signal<{ decision: '' | Decision['decision']; motivo: string }>({ decision: '', motivo: '' });
  protected readonly formulario = form(
    this.modelo,
    (campo) => {
      required(campo.decision, { message: 'Elige aprobar o rechazar.' });
      validate(campo.decision, ({ value }) =>
        value() === 'aprobar' && this.impedimento()
          ? { kind: 'politica', message: 'No se puede aprobar algo que la política no permite.' }
          : undefined,
      );
      required(campo.motivo, {
        message: 'Explica por qué la rechazas.',
        when: ({ valueOf }) => valueOf(campo.decision) === 'rechazar',
      });
    },
    {
      submission: {
        action: async (f) => {
          try {
            // Quién firma no se envía: el servidor lo toma de la sesión.
            await this.propuestas.decidir(this.id(), f().value() as Decision);
            return undefined;
          } catch (e) {
            const conflicto = e instanceof HttpErrorResponse && e.status === 409;
            return {
              kind: 'servidor',
              message: conflicto ? String(e.error?.title ?? 'La propuesta cambió. Vuelve a cargarla.') : 'No se pudo guardar. Inténtalo de nuevo.',
            };
          }
        },
      },
    },
  );
  /** Los errores de un campo aparecen después de tocarlo o de intentar enviar. */
  protected readonly errores = computed(() => {
    const { decision, motivo } = this.formulario;
    return [...[decision(), motivo()].filter((c) => c.touched()).flatMap((c) => c.errors()), ...this.formulario().errors()];
  });
}
