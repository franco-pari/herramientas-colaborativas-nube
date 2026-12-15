# Herramientas colaborativas de almacenamiento en la nube

**Estudio comparativo de herramientas de almacenamiento compartido en la nube: Dropbox, Google Drive e iCloud Drive**

Escuela Profesional de Ingeniería de Sistemas, Universidad Nacional de Huancavelica
Curso: Herramientas Tecnológicas para Ingeniería
Docente: Ing. Enrique Huaylinos Gonzales

## Descripción

Este repositorio reúne los ejemplos prácticos del trabajo que compara tres servicios de almacenamiento compartido en la nube desde la perspectiva de un equipo de estudiantes de ingeniería. Cada integrante preparó una demo en Python, probó las funciones de colaboración de su servicio y guardó las capturas como evidencia.

## Integrantes

| Integrante | Servicio | Carpeta |
| --- | --- | --- |
| Franco Royer Pari Sedano | iCloud Drive | `icloud/` |
| vergara, tenis a Jonathan Sebastian | Google Drive | `google-drive/` |
| Flavio César Saa Romero | Dropbox | `dropbox/` |

## Estructura del repositorio

```
herramientas-colaborativas-nube/
├── icloud/
│   ├── demo_icloud.py
│   ├── requirements.txt
│   ├── README.md
│   └── capturas/
├── google-drive/
│   ├── demo_drive.py
│   ├── requirements.txt
│   ├── README.md
│   └── capturas/
├── dropbox/
│   ├── demo_dropbox.py
│   ├── requirements.txt
│   ├── README.md
│   └── capturas/
├── .gitignore
├── LICENSE
└── README.md
```

## Qué hace cada demo

| Carpeta | Qué automatiza | Requisitos principales |
| --- | --- | --- |
| `icloud/` | Copia un archivo a la carpeta local de iCloud Drive y lista su contenido | Mac con iCloud Drive activado y Python 3 (solo biblioteca estándar) |
| `google-drive/` | Sube un archivo con la API de Google Drive, lista archivos y lo comparte como lector | Proyecto en Google Cloud con la API habilitada y credenciales propias |
| `dropbox/` | Sube un archivo dos veces para generar versiones, lista la carpeta, muestra el historial y crea un enlace | Aplicación creada en Dropbox y un token de acceso propio |

## Cómo ejecutar

Cada carpeta tiene su propio `README.md` con los pasos detallados. En resumen:

**iCloud Drive** (solo macOS)
```
cd icloud
python3 demo_icloud.py
```

**Google Drive**
```
cd google-drive
pip install -r requirements.txt
python3 demo_drive.py
```

**Dropbox**
```
cd dropbox
pip install -r requirements.txt
export DROPBOX_TOKEN="su_token"
python3 demo_dropbox.py
```
En Windows se usa `py` en lugar de `python3`, y las variables de entorno se definen en PowerShell con `$env:NOMBRE="valor"`.

## Estado de las pruebas

| Prueba | iCloud Drive | Google Drive | Dropbox |
| --- | --- | --- | --- |
| Subir y listar archivos | Realizada | [Completar] | [Completar] |
| Compartir | Realizada | [Completar] | [Completar] |
| Edición simultánea | Realizada | [Completar] | [Completar] |
| Versiones | Pendiente | [Completar] | [Completar] |
| Archivos eliminados | Pendiente | No aplica | No aplica |

Los resultados detallados y las capturas están en la carpeta de cada servicio.

## Nota sobre el equipo

Un integrante trabaja con Mac y dos con Windows. Por eso las pruebas de colaboración con iCloud se hicieron abriendo los enlaces desde un navegador, sin instalar aplicaciones de Apple.

## Seguridad

- Las credenciales y los tokens nunca se suben al repositorio.
- El archivo `.gitignore` excluye `token.json`, `credentials.json`, `*.token`, `.env`, `venv/` y `.DS_Store`.
- Los enlaces de uso compartido usados en las pruebas no se publican en las capturas.

## Informe

Informe completo del trabajo: [Completar con el enlace o el nombre del archivo entregado].

## Licencia

Ver el archivo `LICENSE`.
