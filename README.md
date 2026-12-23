# Curso de Programación en Flutter

Aplicación interactiva multiplataforma (**Windows Desktop** y **Web**) diseñada como cuaderno de aprendizaje y referencia práctica para el desarrollo de aplicaciones con **Flutter y Dart**.

Combina **29 lecciones teóricas en Markdown** con **29 laboratorios interactivos ejecutables en vivo**, visor de código fuente integrado, buscador de texto completo, zoom independiente por panel y modo claro/oscuro global persistente.

---

## Características Principales

- **3 paneles redimensionables en escritorio** (*Índice de Lecciones*, *Conceptos Teóricos* y *Laboratorio en Vivo*) y navegación adaptativa (*Drawer* + barra inferior) en pantallas estrechas.
- **29 lecciones completas** desde fundamentos de widgets y ciclo de vida hasta `Provider`, `BLoC`, `Riverpod`, persistencia, APIs REST, internacionalización (`intl`), Clean Architecture, rendimiento y publicación.
- **Visor de código en vivo (`</>`)**: permite consultar el código Dart exacto de cada laboratorio directamente desde la interfaz.
- **Buscador profundo**: busca simultáneamente en números de lección, títulos y todo el texto teórico de las 29 guías.
- **Zoom lógico independiente (50% – 250%)** en cada panel con *reflow* real de texto e iconos.
- **Modo Claro y Modo Oscuro global** sincronizado en pantallas, diálogos, buscador y los 29 laboratorios, con preferencia guardada en disco.

---

## Documentación y Recursos de Estudio

- **Documentación Técnica y Arquitectura del Proyecto:** [docs/ARQUITECTURA_Y_PROYECTO.md](docs/ARQUITECTURA_Y_PROYECTO.md)
- **Manual Completo de Estudio (Libro PDF):** [docs/Libro_Curso_Flutter.pdf](docs/Libro_Curso_Flutter.pdf)

---

## Inicio Rápido

### Requisitos
- Flutter SDK `3.41+` (Dart `>= 3.10.0 < 4.0.0`).
- Para compilación en **Windows Desktop**: Visual Studio 2022 con carga de trabajo C++ para escritorio.
- Para generar el instalador `Setup.exe`: Inno Setup 6 (`ISCC.exe`).

### Instalación y Ejecución

```powershell
# 1. Clonar el repositorio
git clone https://github.com/jpluengo2/curso_web_flutter.git
cd curso_web_flutter

# 2. Instalar dependencias
flutter pub get

# 3. Verificar análisis y pruebas
flutter analyze
flutter test

# 4. Ejecutar en Windows Desktop o en Chrome (Web)
flutter run -d windows
flutter run -d chrome
```

### Compilación de Producción y Distribución Windows

```powershell
# Build de producción Web (salida en build/web/)
flutter build web --release

# Build de producción Windows x64 (salida en build/windows/x64/runner/Release/CursoProgramacionFlutter.exe)
flutter build windows --release

# Compilar instalador Windows Setup.exe (salida en dist/windows/)
& "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe" "windows\installer\curso_flutter.iss"
```

---

## Estructura Resumida

```text
├── assets/markdown/         # 29 guías teóricas del curso (01..29_*.md)
├── docs/                    # Documentación de arquitectura y Libro PDF de estudio
├── lib/
│   ├── config/              # Temas Material 3 y comportamiento de scroll
│   ├── lessons/             # 29 laboratorios interactivos (01..29_*.dart)
│   ├── models/              # Descubrimiento dinámico (AssetManifest) y registro de labs
│   ├── providers/           # Estado global (NotebookProvider) y tema persistente
│   └── ui/                  # Pantalla principal, buscador, PanelCard y LabCodeViewer
├── test/                    # Pruebas unitarias y de widgets
├── web/                     # Configuración moderna Flutter Web (flutter_bootstrap.js)
└── windows/                 # Runner Win32 (CursoProgramacionFlutter.exe) y script Inno Setup
```

---

**Versión:** `1.0.0` · **Curso de Programación en Flutter**
