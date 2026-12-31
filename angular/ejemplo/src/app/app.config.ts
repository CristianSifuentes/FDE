import { provideHttpClient, withInterceptors } from '@angular/common/http';
import { ApplicationConfig, provideBrowserGlobalErrorListeners } from '@angular/core';
import { provideRouter, withComponentInputBinding } from '@angular/router';
import { apiSimulada } from './api-simulada';
import { routes } from './app.routes';
import { HOY } from './reclamos/propuestas';

export const appConfig: ApplicationConfig = {
  providers: [
    provideBrowserGlobalErrorListeners(),
    provideRouter(routes, withComponentInputBinding()),
    provideHttpClient(withInterceptors([apiSimulada])),
    { provide: HOY, useValue: '2026-12-30' }, // fija la fecha de los datos de muestra; quítala con la API real
  ],
};
