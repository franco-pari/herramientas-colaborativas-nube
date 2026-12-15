# Demo iCloud Drive

Parte del trabajo **Estudio comparativo de herramientas de almacenamiento compartido en la nube: Dropbox, Google Drive e iCloud Drive**.
Escuela Profesional de Ingeniería de Sistemas, Universidad Nacional de Huancavelica.
Curso: Herramientas Tecnológicas para Ingeniería.

## Objetivo

Copiar un archivo a iCloud Drive desde Python, listar el contenido de la carpeta de destino y probar las funciones de colaboración de iCloud (compartir, edición simultánea, versiones y archivos eliminados).

## Qué hace el script

`demo_icloud.py`:

1. Crea la carpeta `Proyecto UNH` dentro de iCloud Drive, si no existe.
2. Crea un archivo local `ejemplo.txt` con un texto de prueba.
3. Copia el archivo a la carpeta `Proyecto UNH`.
4. Lista los archivos de esa carpeta con su tamaño en bytes.

El script no usa la API de iCloud: trabaja sobre la carpeta local que macOS sincroniza con iCloud Drive. Es el sistema el que sube el archivo a la nube.

## Requisitos

- Una Mac con macOS e iCloud Drive activado (Ajustes del Sistema > tu nombre > iCloud).
- Python 3. Solo usa la biblioteca estándar (`shutil` y `pathlib`), no hay que instalar nada.
- Permiso de acceso a archivos si macOS lo solicita.

**Limitación:** el script solo funciona en macOS, porque la ruta de iCloud Drive (`Library/Mobile Documents/com~apple~CloudDocs`) no existe en Windows.

## Cómo ejecutar

```bash
cd icloud
python3 demo_icloud.py
```

Resultado esperado en la terminal:

```
- ejemplo.txt 19 bytes
```

## Contenido de la carpeta

| Archivo o carpeta | Descripción |
| --- | --- |
| `demo_icloud.py` | Script de la demo |
| `requirements.txt` | Indica que solo se usa la biblioteca estándar |
| `ejemplo.txt` | Archivo de prueba |
| `capturas/` | Evidencias de las pruebas |

## Capturas

| Archivo | Qué muestra |
| --- | --- |
| `01_ejecucion_terminal.png` | Ejecución del script y salida del listado |
| `02_listado_icloud.png` | Carpeta Proyecto UNH en Finder con ejemplo.txt |
| `03_compartir_carpeta.png` | Opción Compartir enlace aplicada a la carpeta |
| `04a_edicion_pages.png` | Edición simultánea en Pages para iCloud, vista del integrante con Mac |
| `04b_edicion_pages.png` | Edición simultánea desde un navegador en
