# Personal Blog — Python puro

Blog personal estático hecho con Python estándar (WSGI), HTML, CSS y JavaScript. No utiliza Flask, Django ni base de datos.

## Ejecutar localmente

Requiere Python 3.10 o superior.

```powershell
py main.py
```

Abre http://127.0.0.1:8080

## Desplegar en Google App Engine

1. Instala Google Cloud CLI e inicia sesión:
   ```powershell
   gcloud auth login
   gcloud config set project ID_DE_TU_PROYECTO
   ```
2. Asegúrate de que App Engine esté inicializado en el proyecto y en la región deseada:
   ```powershell
   gcloud app create --region=REGION
   ```
   Este paso se realiza una sola vez por proyecto.
3. Despliega desde esta carpeta:
   ```powershell
   gcloud app deploy
   ```
4. Abre la aplicación:
   ```powershell
   gcloud app browse
   ```

## Personalización

- Cambia el texto y los enlaces en los archivos de `pages/`.
- Cambia colores y estilos en `static/css/style.css`.
- Actualiza proyectos y habilidades directamente en sus páginas HTML.
- Sustituye `static/images/avatar.svg` por tu propia imagen si lo deseas.

## Nota técnica

La aplicación es una callable WSGI implementada con módulos estándar de Python. En local se ejecuta con `wsgiref`; en App Engine, Gunicorn actúa como servidor WSGI de producción. Gunicorn no es un framework web.
