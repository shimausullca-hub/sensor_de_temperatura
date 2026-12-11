GP08 - Panel de simulación de control térmico

ARCHIVOS:
- app.py: aplicación Streamlit completa que muestra controles de temperatura, nivel,
  presión y caudal; estados de resistencia, bomba y electroválvula; tabla de
  direccionamiento I/O; y barra inferior con temperatura y nivel actuales.
- requirements.txt: dependencias necesarias.

PARA SUBIR A GITHUB:
1. Descarga y descomprime este ZIP.
2. Copia app.py y requirements.txt en la carpeta principal de tu repositorio.
3. Si GitHub pregunta si deseas reemplazar app.py, ten presente que este archivo
   es un panel completo de demostración y reemplazará el contenido anterior.
4. En Streamlit Community Cloud, configura el archivo principal como app.py.
5. Espera la actualización de la aplicación.

NOTA IMPORTANTE:
Esta versión reproduce la distribución y los controles de las capturas enviadas.
Los valores y estados son simulados en el navegador; no existe comunicación real
con el PLC, sensores ni actuadores. Las direcciones I/O son referencias de ejemplo
y deben verificarse en TIA Portal antes de cualquier implementación física.
