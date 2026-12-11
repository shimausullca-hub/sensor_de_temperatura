# GP08 – Sistema de control térmico (versión corregida)

## Corrección realizada
- Se corrigió el error `FileNotFoundError` al mostrar la imagen del entorno industrial.
- La aplicación busca las imágenes usando la ruta del propio archivo `app.py`.
- Si falta una imagen, muestra un aviso en pantalla en lugar de detener toda la aplicación.
- Se incluye `industrial_room.png` tanto en la raíz del proyecto como en `assets/` para facilitar su carga.

## MUY IMPORTANTE: subir todos los archivos
En GitHub, sube el contenido completo de esta carpeta, manteniendo esta estructura:

```text
GP08_Explorador_IO_Python/
├── app.py
├── dispositivos.json
├── requirements.txt
├── README.md
├── industrial_room.png
└── assets/
    ├── industrial_room.png
    ├── pt100.png
    ├── ultrasonic.png
    ├── flowmeter.png
    ├── float.png
    └── ... (resto de imágenes)
```

No subas únicamente `app.py`: si falta `assets/`, no se verán las fotografías locales ni el fondo industrial.

## Publicación
En Streamlit Community Cloud, el archivo principal debe ser `app.py` y la rama `main`.
Al subir cambios al repositorio, Streamlit reconstruirá la aplicación.

## Ejecución local
```bash
pip install -r requirements.txt
streamlit run app.py
```

La aplicación es educativa y no controla un PLC físico.
