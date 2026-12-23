# Guía Técnica Reutilizable — Incorporación de Nuevos Capítulos

> **Aplicación:** *Curso de Programación en Flutter* (`curso_web_flutter`)  
> **Vigente desde:** `v1.1.0` (30 lecciones, Módulos I–VIII)  
> **Propósito:** Procedimiento operativo estándar (SOP) paso a paso para añadir nuevos capítulos (`31`, `32`, `...`) manteniendo la coherencia técnica, pedagógica, editorial (Libro PDF) y de distribución multiplataforma (Web y Windows Desktop).

---

## 1. Arquitectura de Descubrimiento Automático

La aplicación **no mantiene listas rígidas de títulos** en la interfaz. Todo capítulo nuevo queda conectado automáticamente en el índice lateral, el visor de teoría, el buscador de texto completo, el laboratorio en vivo y el visor de código (`</>`) respetando únicamente **dos convenciones** y **un registro**:

```mermaid
flowchart LR
    MD["assets/markdown/<br/>XX_nombre_tema.md<br/>(# Título H1)"] --> AM["AssetManifest<br/>Lesson.loadAllLessons()"]
    DART["lib/lessons/<br/>XX_nombre_tema.dart<br/>(LabXXNombre)"] --> REG["lib/models/lesson_registry.dart<br/>'XX': const LabXXNombre()"]
    DART --> CODE["LabCodeViewer (&lt;/&gt;)<br/>(asset lib/lessons/)"]
    REG --> AM
    AM --> UI["Índice · Buscador · Teoría · Laboratorio"]
    MD --> BOOK["tools/book_generator/<br/>part1 + part2 + build_book.py"]
    BOOK --> PDF["docs/Libro_Curso_Flutter.pdf"]
```

### Convenciones Obligatorias de Nomenclatura
1. **Prefijo numérico de dos dígitos (`XX_`)**: `31_...`, `32_...`. Tanto el `.md` como el `.dart` deben empezar por el **mismo ID** (`31_`).
2. **Snake case sin tildes ni espacios en nombres de archivo**:
   - Teoría: `assets/markdown/31_nombre_del_capitulo.md`
   - Laboratorio: `lib/lessons/31_nombre_del_capitulo.dart`
3. **Encabezado `# H1` en el Markdown**: La primera línea `# Título del Capítulo` es extraída por `Lesson.extractTitleFromMarkdown()` (para el índice lateral y el buscador) y también por `tools/book_generator/build_book.py` (para el índice y cabecera del Libro PDF).

---

## 2. Procedimiento Paso a Paso (Checklist Operativo)

### Fase 0 · Preparación de Rama y Dependencias
1. Crea una rama dedicada desde `main`:
   ```powershell
   git checkout main
   git pull origin main
   git checkout -b feat/leccion-XX-nombre-corto
   ```
2. Si el nuevo laboratorio requiere un paquete externo de `pub.dev`:
   - Verifica primero compatibilidad con **Web** y **Windows Desktop** (preferiblemente paquetes en Dart puro o con soporte oficial para ambas plataformas).
   - Instálalo con `flutter pub add <paquete>` y ordénalo en la sección correspondiente de [pubspec.yaml](../pubspec.yaml).
3. Actualiza la versión semántica en [pubspec.yaml](../pubspec.yaml) (ej. `1.2.0+3` para un nuevo capítulo).

---

### Fase 1 · Guía Teórica en Markdown (`assets/markdown/XX_....md`)
1. Crea `assets/markdown/XX_slug.md` en UTF-8.
2. Incluye al inicio:
   - Un único encabezado `# Título legible con tildes` (sin emojis innecesarios en el H1 para mantener limpio el índice editorial del PDF).
   - `## 📚 Tabla de Contenidos` con enlaces internos.
   - Secciones `##` claras (el generador PDF extrae automáticamente hasta 8 `H2` como *chips* temáticos).
3. Asegúrate de que:
   - Todos los bloques Dart usen cercas ```` ```dart ```` (se renderizan con tipografía monoespaciada y scroll horizontal en `CustomPreBuilder`).
   - Los diagramas ASCII o avisos preformateados usen ```` ```text ```` (se renderizan como tarjetas destacadas en la app).
   - Los encabezados Markdown tengan siempre espacio tras `#` (ej. `### A. Título`, nunca `###**A.`).
   - Los ejemplos reflejen prácticas vigentes de Flutter `3.41+` / Dart `3.11+` (`withValues(alpha: ...)`, `super.key`, etc.).

---

### Fase 2 · Laboratorio Interactivo (`lib/lessons/XX_....dart`) y Registro
1. Crea `lib/lessons/XX_slug.dart` añadiendo en la primera línea `// ignore_for_file: file_names`.
2. Expón una clase pública `LabXXNombre extends StatelessWidget` (o `StatefulWidget`) que devuelva un `ListView(padding: const EdgeInsets.all(20), children: [...])` con:
   - Cabecera descriptiva del laboratorio.
   - Secciones numeradas (`_buildSectionHeader`) y tarjetas (`_buildExampleCard`) construidas con `Theme.of(context)` (`cardColor`, `colorScheme.surfaceContainerHighest`, `colorScheme.outlineVariant`) para garantizar contraste perfecto en **Modo Claro y Modo Oscuro**.
   - Claves (`Key('labXX_...')`) en botones críticos para facilitar pruebas automatizadas de widgets.
3. **Reglas críticas de aislamiento y limpieza**:
   - No utilices `MaterialApp` dentro de un laboratorio (ya existe en `lib/main.dart`).
   - Si usas `Riverpod`, envuelve solo el bloque necesario en un `ProviderScope` local.
   - Si usas `GetX`, registra controladores con un `tag` único por instancia y libéralos con `Get.delete<T>(tag: _tag)` en `dispose()`.
   - Libera siempre `TextEditingController`, `AnimationController`, `StreamSubscription`, `ChangeNotifier`, `Cubit` y `Bloc` en `dispose()`.
4. Registra el laboratorio en [lib/models/lesson_registry.dart](../lib/models/lesson_registry.dart):
   ```dart
   import '../lessons/XX_slug.dart';
   // Dentro de lessonRegistry:
   "XX": const LabXXNombre(),
   ```
   *(No hace falta editar `pubspec.yaml` para declarar los archivos nuevos, porque `assets/markdown/` y `lib/lessons/` ya están incluidos a nivel de carpeta).*

---

### Fase 3 · Pruebas Automatizadas y Verificación de Calidad
1. Actualiza el conteo esperado en [test/widget_test.dart](../test/widget_test.dart):
   - Cambia `expect(lessonRegistry.length, 30)` y el bucle `for (int i = 1; i <= 30; i++)` al nuevo total.
2. Crea un archivo de pruebas específico `test/lesson_XX_slug_test.dart` cubriendo:
   - **Unit tests** de la lógica de negocio (patrón **Arrange · Act · Assert**).
   - **Widget tests** de renderizado e interacción del nuevo `LabXXNombre`.
3. Ejecuta y exige **0 issues y 100% de tests en verde**:
   ```powershell
   flutter pub get
   flutter analyze
   flutter test -r expanded
   ```

---

### Fase 4 · Actualización del Manual Completo de Estudio (Libro PDF)
El diseño editorial completo está versionado en [tools/book_generator/](../tools/book_generator/README.md):
1. En [tools/book_generator/book_chapters_part1.py](../tools/book_generator/book_chapters_part1.py):
   - Añade `"XX"` al módulo existente correspondiente en `MODULES`, o crea un nuevo módulo (`IX`, `X`, ...) si inaugura un bloque temático o anexo.
2. En [tools/book_generator/book_chapters_part2.py](../tools/book_generator/book_chapters_part2.py):
   - Añade la clave `"XX"` dentro de `CHAPTERS_PART2` con las claves obligatorias:
     - `objectives` (lista de 3–4 objetivos)
     - `concepts` (lista de 4 tuplas `(título, explicación)`)
     - `code_title` y `code` (fragmento esencial limpio)
     - `best_practices` (lista de 3–4 buenas prácticas)
     - `summary` (párrafo de repaso rápido)
     - `questions` (lista de 3–4 tuplas `(pregunta, [4 opciones], índice_correcto, justificación)`)
3. En [tools/book_generator/build_book.py](../tools/book_generator/build_book.py):
   - Actualiza la etiqueta de edición/versión (cabecera `@top-right`, portada, tabla de metadatos y colofón) si el nuevo capítulo inaugura una nueva versión (ej. `v1.2.0`).
   - El motor usa un perfil temporal aislado (`--user-data-dir`), de modo que funciona incluso si Chrome/Edge ya está abierto en escritorio.
4. Regenera el PDF:
   ```powershell
   python -m venv .venv_book
   .\.venv_book\Scripts\pip install pygments
   .\.venv_book\Scripts\python tools\book_generator\build_book.py
   ```
5. **Inspección visual obligatoria** de `docs/Libro_Curso_Flutter.pdf`:
   - Portada (módulos, capítulos, total de preguntas y versión).
   - Índice General (verificar que no haya cortes abruptos ni superposiciones).
   - Nuevo Capítulo `XX` y cierre del Anexo A (Solucionario).

---

### Fase 5 · Documentación, Compilación Multiplataforma y Release en GitHub
1. Actualiza el número total de lecciones y versión en:
   - [README.md](../README.md)
   - [docs/ARQUITECTURA_Y_PROYECTO.md](ARQUITECTURA_Y_PROYECTO.md)
   - [tools/book_generator/README.md](../tools/book_generator/README.md)
   - [windows/installer/curso_flutter.iss](../windows/installer/curso_flutter.iss) (`#define MyAppVersion "X.Y.Z"`)
2. Compila y verifica ambas plataformas + instalador Windows:
   ```powershell
   flutter build web --release
   flutter build windows --release
   & "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe" "windows\installer\curso_flutter.iss"
   ```
3. Genera el paquete portable `.zip` en `dist/windows/` (carpeta ignorada por Git) si se distribuye versión autónoma.
4. Cierre Git y GitHub:
   ```powershell
   git status
   git checkout main
   git merge --no-ff feat/leccion-XX-nombre-corto
   git tag -a vX.Y.Z -m "Release vX.Y.Z: Incorporación de la Lección XX"
   git push origin main --tags
   ```

---

## 3. Plantilla Rápida de Solicitud para Futuros Capítulos

Puedes reutilizar este esquema al abrir una nueva conversación para añadir el capítulo `XX`:

```text
Incorporar la Lección XX titulada "<Título exacto>" a curso_web_flutter (release vX.Y.Z)
siguiendo el procedimiento de docs/GUIA_INCORPORACION_CAPITULOS.md:
- Teoría fuente: <archivo.md>
- Ejemplos fuente: <ejemplos.zip / archivos .dart>
- Ubicación en el Libro PDF: <Módulo existente o nuevo Módulo>
- Alcance: App Web/Windows + Tests + Libro PDF + Instalador Inno Setup + Tag vX.Y.Z en GitHub.
```
