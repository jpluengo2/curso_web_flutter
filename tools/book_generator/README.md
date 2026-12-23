# Generador del Libro PDF — *Curso de Programación en Flutter*

Esta carpeta contiene el generador reproducible de [docs/Libro_Curso_Flutter.pdf](../../docs/Libro_Curso_Flutter.pdf).

## Archivos
- `build_book.py`: motor HTML5 + CSS Paged Media (`@page`) + Pygments que lee automáticamente los encabezados H1/H2 reales de `assets/markdown/*.md` y compila el PDF vectorial con Google Chrome o Microsoft Edge en modo headless.
- `book_chapters_part1.py`: definición de los módulos (`MODULES`, Módulos I al VIII) y capítulos `01` al `15`.
- `book_chapters_part2.py`: capítulos `16` al `30` (y futuros capítulos `31+`).

## Cómo añadir una nueva lección (ej. Lección 31) y regenerar el PDF

Para el procedimiento completo de punta a punta (app, tests, documentación e instalador), consulta [docs/GUIA_INCORPORACION_CAPITULOS.md](../../docs/GUIA_INCORPORACION_CAPITULOS.md).

1. Añadir el contenido de la nueva lección (`assets/markdown/31_....md` y, si aplica, su laboratorio `lib/lessons/31_....dart` + registro en `lib/models/lesson_registry.dart`).
2. Añadir `"31"` al módulo correspondiente en `MODULES` (`book_chapters_part1.py`) y su entrada `"31": { ... }` en `CHAPTERS_PART2` (`book_chapters_part2.py`).
3. Ejecutar desde la raíz del repositorio (con `pygments` instalado en un entorno virtual local):

```powershell
python -m venv .venv_book
.\.venv_book\Scripts\pip install pygments
.\.venv_book\Scripts\python tools\book_generator\build_book.py
```

El PDF actualizado se sobrescribirá automáticamente en `docs/Libro_Curso_Flutter.pdf`.
