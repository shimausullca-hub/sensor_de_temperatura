# GP08 – Sistema de control térmico

Aplicación educativa Streamlit para explorar la arquitectura I/O de un tanque industrial de agua.

## Interacción principal
La pantalla principal muestra un entorno industrial ilustrativo y botones por componente. Al pulsar un TAG, se actualizan la fotografía referencial (cuando hay URL disponible), la información técnica resumida y los datos de conexión.

## Ejecutar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicar/actualizar en Streamlit Community Cloud
Sube el contenido de esta carpeta al repositorio GitHub conectado a Streamlit. La ruta del archivo principal debe ser `app.py`. Al confirmar cambios en la rama desplegada, Streamlit reconstruirá la aplicación.

## Notas
- La imagen principal es un entorno industrial ilustrativo generado para la interfaz; no documenta una planta real.
- Las fotografías externas son referencias de producto enlazadas desde fabricantes/distribuidores y pueden no cargar si el servidor de origen bloquea el acceso.
- Los componentes sin fotografía externa usan una ilustración esquemática local, claramente identificada.
- No existe comunicación con un PLC físico ni control de maquinaria.
