import { Routes } from '@angular/router';
import { conSesion } from './sesion/sesion';

export const routes: Routes = [
  { path: '', pathMatch: 'full', redirectTo: 'propuestas' },
  { path: 'entrar', title: 'Entrar', loadComponent: () => import('./sesion/entrar').then((m) => m.Entrar) },
  {
    path: 'propuestas',
    canActivate: [conSesion],
    children: [
      { path: '', title: 'Propuestas', loadComponent: () => import('./reclamos/bandeja').then((m) => m.Bandeja) },
      { path: ':id', title: 'Revisión', loadComponent: () => import('./reclamos/revision').then((m) => m.Revision) },
    ],
  },
  { path: '**', redirectTo: 'propuestas' },
];
