# Un Mensaje Secreto para 2027

Aplicación web estática de temática onírica y fantasía diseñada para abrirse a la medianoche del **1 de enero de 2027 (00:00, hora de Chile `-03:00`)**. Incluye un candado en forma de corazón con cuenta regresiva, una carta en pergamino, una galería interactiva de 23 recuerdos ordenados cronológicamente y música ambiental.

## Dedicatoria

Esta aplicación está dedicada personalmente a mi pareja, por los años que hemos compartido y por los muchos que espero concretar a su lado, con la compañía de quienes nos aporten, sumen y nos impulsen a ser mejores.

## Estructura del repositorio

```text
.
├── index.html
├── assets/
│   ├── audio/
│   │   └── estar-contigo-alex-ubago.mp3
│   ├── css/
│   │   └── styles.css
│   ├── img/
│   │   ├── foto1.jpeg
│   │   ├── ...
│   │   └── foto23.jpeg
│   └── js/
│       ├── config.js
│       ├── canvas.js
│       └── main.js
└── README.md
```

## Características principales

* **Candado misterioso con cuenta regresiva:** Mantiene la sorpresa sellada hasta que marquen las 12 campanadas de fin de año.
* **Carta en pergamino:** Texto cálido y fluido, centrado en el «nosotros» y en afrontar los desafíos con amor, comprensión y calidez, con sello de cera y transición directa hacia la sección inferior de recuerdos.
* **Galería de 23 recuerdos:** Tarjetas 3D interactivas ordenadas cronológicamente desde **septiembre de 2024** hasta **diciembre de 2026**, conservando intactos los nombres de archivo (`foto1.jpeg` a `foto23.jpeg`), bordes por entorno y proporción completa (`object-fit: contain`).
* **Audio ambiental:** Reproducción en bucle de *"Estar contigo"* de Álex Ubago a volumen suave con controles personalizados al activar las memorias.
* **Fondo animado:** Lienzo (`<canvas>`) decorativo detrás del contenido principal.

## Ejecución local

Debido al uso de módulos ES (`<script type="module" src="assets/js/main.js" defer></script>`), se recomienda servir el directorio con un servidor HTTP local en lugar de abrir `index.html` directamente desde el sistema de archivos:

```bash
# Con Python
python -m http.server 8080

# Con Node (npx)
npx serve .
```

Después abre `http://localhost:8080` en el navegador.

## Despliegue

Es un sitio 100 % estático (sin paso de compilación), por lo que puede publicarse directamente en **GitHub Pages**, **Netlify** o **Vercel**.

## Lista de verificación antes de enviar el enlace

- [ ] **Eliminar el botón temporal de vista previa** (`btn-preview-unlock` / *"Vista previa (pruebas)"*) en `index.html`.
- [ ] Confirmar que todos los archivos `foto1.jpeg` a `foto23.jpeg` estén presentes en `assets/img/` (incluyendo `foto21.jpeg` del Reloj de Flores, `foto22.jpeg` en la playa y `foto23.jpeg` con frappuccinos).
- [ ] Verificar que `assets/audio/estar-contigo-alex-ubago.mp3` exista y se reproduzca al activar las memorias.
- [ ] Revisar la fecha y zona horaria objetivo en `assets/js/config.js`.
