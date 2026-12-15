import shutil
from pathlib import Path

CARPETA = (Path.home() / "Library/Mobile Documents"
           / "com~apple~CloudDocs" / "Proyecto UNH")

CARPETA.mkdir(parents=True, exist_ok=True)
Path("ejemplo.txt").write_text("Prueba iCloud - UNH", encoding="utf-8")
shutil.copy2("ejemplo.txt", CARPETA / "ejemplo.txt")
for a in CARPETA.iterdir():
    print("-", a.name, a.stat().st_size, "bytes")
