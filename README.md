# GP08 – Explorador interactivo de arquitectura I/O

Esta versión recupera la interfaz del explorador interactivo y agrega la supervisión simulada de temperatura y nivel.

## Archivos principales
- `app.py`: punto de entrada para Streamlit Community Cloud.
- `index.html`: estructura visual del explorador.
- `styles.css`: diseño visual.
- `data.js`: datos de los componentes.
- `app.js`: selección, filtros, fichas técnicas, tabla I/O y simulación.
- `requirements.txt`: dependencia de Streamlit.
- `assets/`: carpeta para fotografías propias.

## Publicar en Streamlit Community Cloud
1. Sube todos los archivos y la carpeta `assets` al directorio raíz del repositorio.
2. En Streamlit Community Cloud, configura `app.py` como Main file path.
3. Espera a que se reconstruya la aplicación.

No subas solamente `app.py`: también necesita `index.html`, `styles.css`, `data.js` y `app.js`.

## Funciones
- Esquema del tanque con sensores y actuadores seleccionables.
- Lista de componentes con búsqueda por TAG/nombre.
- Filtros por DI, DO, AI, AO, HSC, alimentación y control.
- Ficha técnica con imagen vectorial referencial, modelo, señal, alimentación, rango, dirección, módulo, conexión, precauciones y fuente.
- Tabla general de I/O.
- Simulación de temperatura, nivel, presión y caudal.
- Indicadores del estado de resistencia, bomba y electroválvula.

## Nota
Los valores de temperatura, nivel, presión y caudal son simulados. No existe comunicación física con el PLC. Las direcciones y los datos marcados como propuestos o por confirmar deben verificarse con el equipo exacto y TIA Portal.
