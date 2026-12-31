import { Component, inject, input } from '@angular/core';
import { Router } from '@angular/router';
import { Sesion } from './sesion';

@Component({
  selector: 'app-entrar',
  template: `
    <h1>Entrar</h1>
    <p>Sesión de demostración: no pide contraseña ni comprueba nada.</p>
    <button type="button" (click)="entrar()">Entrar como Ana</button>
  `,
})
export class Entrar {
  readonly volver = input<string>();
  private readonly sesion = inject(Sesion);
  private readonly router = inject(Router);

  protected entrar() {
    this.sesion.persona.set('Ana');
    void this.router.navigateByUrl(this.volver() ?? '/propuestas');
  }
}
