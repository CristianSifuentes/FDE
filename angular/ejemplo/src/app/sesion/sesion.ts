import { inject, Service, signal } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';

/** Sesión simulada. En un sistema real la da el servidor con una cookie HttpOnly y esto solo guarda el nombre. */
@Service()
export class Sesion {
  readonly persona = signal<string | null>(null);
}

/** Mejora la experiencia, no protege nada: el servidor comprueba cada petición. */
export const conSesion: CanActivateFn = (_ruta, estado) =>
  inject(Sesion).persona() ? true : inject(Router).createUrlTree(['/entrar'], { queryParams: { volver: estado.url } });
