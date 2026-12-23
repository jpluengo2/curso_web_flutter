# Documentación Técnica y Arquitectura — *Curso de Programación en Flutter*

> **Versión:** `1.1.0+2` · **SDK:** Flutter `3.41.4` / Dart `3.11.1` (restricción `>=3.10.0 <4.0.0`)  
> **Plataformas verificadas:** Windows Desktop (x64) y Flutter Web  
> **Repositorio GitHub:** `https://github.com/jpluengo2/curso_web_flutter`  
> **Paquete Dart interno:** `curso_web_flutter` (conservado para compatibilidad de imports `package:curso_web_flutter/...`)

---

## 1. Visión General del Proyecto y Metodología

**Curso de Programación en Flutter** es una aplicación interactiva en formato cuaderno de aprendizaje (*notebook*) que combina **30 lecciones teóricas extensas en Markdown** (~31.500 líneas en español) con **30 laboratorios ejecutables en vivo** escritos en Dart/Flutter, acompañados de un visor del código fuente del laboratorio, buscador de texto completo, zoom lógico independiente por panel (*reflow*) y modo claro/oscuro global persistente.

> **¿Quieres incorporar nuevos capítulos (`31`, `32`, ...)?** Consulta el procedimiento operativo paso a paso en [docs/GUIA_INCORPORACION_CAPITULOS.md](GUIA_INCORPORACION_CAPITULOS.md).

### 1.1 Metodología de Supervisión y Puesta a Punto

El proceso de auditoría, corrección y preparación para distribución se estructuró en **6 fases incrementales** sobre la rama dedicada `chore/auditoria-puesta-a-punto` (originada en `main`), con commits locales atómicos al cierre de cada fase verificada:

| Fase | Objetivo | Entregable / Verificación |
|---|---|---|
| **0º Metodología y Entorno** | Aislamiento en rama Git, definición de `.gitignore` (`/dist/`), verificación de SDK y permisos de herramientas (`Inno Setup`, `.venv` aislado). | Rama `chore/auditoria-puesta-a-punto` y `.gitignore` actualizado. |
| **1º Auditoría y Corrección** | Eliminación de bloqueadores de compilación Windows, limpieza de dependencias sin uso, corrección de fallos en runtime, modo oscuro global, liberación de controladores (`dispose`) y resolución de avisos del analizador. | `flutter analyze` reducido de **164 issues a 0 issues**. |
| **2º Pruebas, Compilación y Ejecución** | Creación de pruebas unitarias/widgets (`test/widget_test.dart`), compilación de producción Web y Windows Desktop, y verificación en ejecución real. | 6/6 tests en verde, `build/web` y `CursoProgramacionFlutter.exe` validados. |
| **3º Documentación del Proyecto** | Redacción de esta documentación de arquitectura y actualización del `README.md`. | `docs/ARQUITECTURA_Y_PROYECTO.md` y `README.md`. |
| **4º Libro PDF de Estudio** | Generación de un manual editorial de estudio en formato libro PDF resumiendo las 29 lecciones con código, resúmenes y autoevaluación. | `docs/Libro_Curso_Flutter.pdf`. |
| **5º Aplicación Autónoma Windows** | Generación del paquete portable (`.exe` + DLLs en `.zip`) y del instalador único `Setup.exe` mediante Inno Setup 6. | `dist/windows/` (carpeta portable, `.zip` y `CursoProgramacionFlutter_Setup_v1.0.0.exe`). |

---

## 2. Arquitectura del Aplicativo

La aplicación sigue una arquitectura **desacoplada en capas ligeras** basada en `Provider` (`ChangeNotifier`), descubrimiento dinámico de recursos mediante `AssetManifest` y un diseño *responsive* con punto de ruptura en `900 px`.

### 2.1 Diagrama de Capas y Flujo de Datos

```mermaid
flowchart TD
    subgraph Entry["Punto de Entrada (lib/main.dart)"]
        MAIN["main() async\n• WidgetsFlutterBinding\n• initializeDateFormatting()\n• FlutterError / PlatformDispatcher"]
        APP["FlutterNotebookApp\nMaterialApp(theme, darkTheme, themeMode,\nlocalizationsDelegates, scrollBehavior)"]
    end

    subgraph State["Gestión de Estado (lib/providers/)"]
        PROV["NotebookProvider (ChangeNotifier)\n• lessons: List<Lesson>\n• selectedLesson: Lesson?\n• markdownContent: String\n• themeMode / isDarkMode\n• Persistencia vía SharedPreferences"]
    end

    subgraph Data["Modelo y Descubrimiento (lib/models/)"]
        MODEL["Lesson.loadAllLessons()\n• Lee AssetManifest\n• Descubre assets/markdown/*.md\n• Extrae título desde # H1\n• Empareja lib/lessons/*.dart"]
        REG["lessonRegistry\nMap<String, Widget> ('01'..'30')"]
    end

    subgraph UI["Capa de Presentación (lib/ui/)"]
        HOME["NotebookHomePage\nBreakpoint 900 px"]
        DESK["Escritorio (>= 900 px)\nMultiSplitView (3 PanelCard)"]
        MOB["Móvil (< 900 px)\nDrawer + IndexedStack + BottomNav"]
        SIDE["SidebarWidget\nÍndice de 30 lecciones"]
        THEO["TheoryWidget\nMarkdown + CustomPreBuilder"]
        LAB["LabWidget\nLabCodeViewer + LiveWidget"]
        SEARCH["LessonSearchDelegate\nBúsqueda en título, ID y teoría"]
    end

    MAIN --> PROV
    MAIN --> APP
    PROV --> APP
    PROV --> MODEL
    MODEL --> REG
    APP --> HOME
    HOME --> DESK
    HOME --> MOB
    DESK --> SIDE
    DESK --> THEO
    DESK --> LAB
    MOB --> SIDE
    MOB --> THEO
    MOB --> LAB
    HOME --> SEARCH
    PROV -. "context.select / read" .-> HOME
    PROV -. "context.select" .-> SIDE
    PROV -. "context.select" .-> THEO
    PROV -. "context.select" .-> LAB
```

### 2.2 Secuencia de Carga y Selección de Lecciones

```mermaid
sequenceDiagram
    participant App as main() / FlutterNotebookApp
    participant Prov as NotebookProvider
    participant Prefs as SharedPreferences
    participant Model as Lesson.loadAllLessons()
    participant Bundle as rootBundle (AssetManifest)
    participant UI as NotebookHomePage

    App->>Prov: Crear ChangeNotifierProvider
    Prov->>Prefs: Leer preferencia 'curso_flutter_dark_mode'
    Prov->>Model: loadAllLessons()
    Model->>Bundle: AssetManifest.loadFromAssetBundle()
    Bundle-->>Model: Lista de *.md y lib/lessons/*.dart
    loop Para cada una de las 30 lecciones
        Model->>Bundle: loadString(markdownPath) + loadString(dartPath)
        Model->>Model: extractTitleFromMarkdown(# H1) + lookup lessonRegistry[id]
    end
    Model-->>Prov: List<Lesson> precargada en memoria
    Prov->>Prov: selectLesson(lessons.first)
    Prov-->>UI: notifyListeners() → Renderiza Teoría + Lab 01
    Note over UI,Prov: Al elegir otra lección, selectLesson() lee lesson.content<br/>directamente desde memoria sin releer de disco.
```

### 2.3 Decisiones Clave de Diseño de Interfaz

- **Zoom lógico independiente (`PanelCard`)**: En lugar de escalar con `Transform.scale` (que recorta texto y produce pixelado), cada panel envuelve a su hijo en `MediaQuery(textScaler: TextScaler.linear(_scale))` y escala `IconThemeData.size` entre `50%` y `250%`. Esto provoca un *reflow* real y mantiene el texto nítido.
- **Renderizado diferenciado de bloques Markdown (`CustomPreBuilder`)**: Distingue bloques ` ```dart ` (caja de código con tipografía monoespaciada y scroll horizontal) frente a otros bloques preformateados (paneles informativos destacados con borde lateral ámbar).
- **Visor de código en vivo (`LabCodeViewer`)**: Dado que `pubspec.yaml` declara `lib/lessons/` como carpeta de *assets*, cada lección carga su propio código `.dart` en `Lesson.labCode` y lo muestra bajo demanda desde el botón flotante `</>` en el panel de laboratorio.
- **Modo oscuro global**: Controlado en `NotebookProvider.themeMode` e inyectado directamente en `MaterialApp.themeMode`, lo que garantiza que `AlertDialog`, `LabCodeViewer`, `LessonSearchDelegate` y las tarjetas (`_buildExampleCard`) de los 30 laboratorios compartan un contraste coherente.
- **Scroll compatible con ratón y tacto (`MyCustomScrollBehavior`)**: Habilita `PointerDeviceKind.mouse` además de `touch` para permitir arrastrar listas y `PageView` en navegadores web y escritorio Windows.

---

## 3. Estructura de Carpetas y Catálogo de Archivos

```text
curso_web_flutter/
├── assets/
│   ├── animations/                 # Directorio reservado para animaciones futuras
│   ├── fonts/                      # Directorio reservado para fuentes personalizadas
│   ├── icons/                      # Directorio reservado para iconos propios
│   ├── images/                     # Directorio reservado para imágenes locales
│   └── markdown/                   # 30 archivos fuente de teoría del curso (01..30_*.md)
├── docs/                           # Documentación versionada del proyecto
│   ├── ARQUITECTURA_Y_PROYECTO.md  # Este documento técnico de arquitectura
│   ├── GUIA_INCORPORACION_CAPITULOS.md # SOP reutilizable para añadir capítulos 31+
│   └── Libro_Curso_Flutter.pdf     # Manual completo de estudio en formato libro PDF (v1.1.0)
├── dist/                           # (Excluido de Git) Entregables compilados Windows
│   └── windows/
│       ├── portable/               # Carpeta lista para ejecutar CursoProgramacionFlutter.exe
│       ├── CursoProgramacionFlutter_v1.1.0_Windows_Portable.zip
│       └── CursoProgramacionFlutter_Setup_v1.1.0.exe
├── lib/
│   ├── main.dart                   # Arranque, intl, error handlers y MaterialApp global
│   ├── config/
│   │   ├── app_scroll_behavior.dart # Scroll con ratón y pantalla táctil
│   │   └── app_theme.dart          # Temas claro y oscuro Material 3 (ColorScheme.fromSeed)
│   ├── models/
│   │   ├── lesson_model.dart       # Entidad Lesson, carga AssetManifest y extracción de H1
│   │   └── lesson_registry.dart    # Mapa estático ID ('01'..'30') -> Widget de laboratorio
│   ├── providers/
│   │   └── notebook_provider.dart  # Estado global (lecciones, selección y ThemeMode persistente)
│   ├── ui/
│   │   ├── delegates/
│   │   │   └── lesson_search_delegate.dart # Buscador full-text en títulos, IDs y contenido MD
│   │   ├── pages/
│   │   │   └── home_page.dart      # Pantalla principal responsive (MultiSplitView / Drawer+Tabs)
│   │   └── widgets/
│   │       ├── lab_code_viewer.dart # FAB + diálogo modal con código fuente .dart del lab
│   │       └── panel_card.dart     # Tarjeta contenedora con barra de título y zoom 50%-250%
│   └── lessons/                    # 30 laboratorios interactivos (01..30_*.dart)
├── test/
│   ├── widget_test.dart            # Pruebas unitarias, de estado y regresión de widgets
│   └── lesson_30_state_management_test.dart # Suite 3 A (Provider, GetX, Riverpod, Cubit, BLoC) y Lab 30
├── tools/
│   └── book_generator/             # Generador portable del Libro PDF (build_book.py + part1/part2)
├── web/
│   ├── index.html                  # Entrada Web moderna con flutter_bootstrap.js
│   ├── manifest.json               # Manifiesto PWA («Curso de Programación en Flutter»)
│   ├── favicon.png
│   └── icons/                      # Iconos PWA 192/512 (estándar y maskable)
├── windows/
│   ├── CMakeLists.txt              # Proyecto CMake y BINARY_NAME = CursoProgramacionFlutter
│   ├── flutter/                    # Integración gestionada por Flutter y plugins Windows
│   ├── installer/
│   │   └── curso_flutter.iss       # Script Inno Setup 6 para generar Setup.exe
│   └── runner/
│       ├── CMakeLists.txt          # Target ejecutable Win32
│       ├── main.cpp                # Punto de entrada Win32 y título de ventana
│       ├── flutter_window.cpp/.h   # Contenedor de vista Flutter en Win32
│       ├── win32_window.cpp/.h     # Gestión de ventana nativa DPI-aware
│       ├── Runner.rc               # Metadatos del binario (.exe) e icono de aplicación
│       ├── runner.exe.manifest     # Manifiesto DPI PerMonitorV2 y compatibilidad Win10/11
│       └── resources/app_icon.ico  # Icono de la aplicación Windows
├── android/, ios/, linux/, macos/  # Plantillas multiplataforma estándar de Flutter
├── analysis_options.yaml           # Reglas flutter_lints y exclusiones (build/**, dist/**)
├── pubspec.yaml                    # Manifiesto del paquete, versión 1.1.0+2, deps y assets
├── .gitignore                      # Exclusiones de compilación y /dist/
└── README.md                       # Guía de entrada del repositorio
```

---

## 4. Catálogo de las 30 Lecciones y Laboratorios

| ID | Título Extraído (`# H1`) | Teoría (`assets/markdown/`) | Laboratorio (`lib/lessons/`) | Widget en `lessonRegistry` | Naturaleza del Lab |
|---|---|---|---|---|---|
| 01 | Introducción a Widgets Básicos en Flutter | `01_fundamentos_widgets_basicos.md` | `01_fundamentos_widgets_basicos.dart` | `Lab01FundamentosWidgets` | Interactivo local (+ imagen red) |
| 02 | StatefulWidget vs StatelessWidget: Ciclo de Vida en Flutter | `02_stateful_stateless_lifecycle.md` | `02_stateful_stateless_lifecycle.dart` | `Lab02StatefulStateless` | Interactivo local |
| 03 | Widgets Avanzados: Builder, Stream, Future y Más | `03_advanced_builders_streams_future.md` | `03_advanced_builders_streams_future.dart` | `Lab03AdvancedBuilders` | Interactivo asíncrono |
| 04 | ListView en Flutter - Guía Completa | `04_listview_scrollview.md` | `04_listview_scrollview.dart` | `Lab04ListViews` | Interactivo local |
| 05 | Rutas (Routing) en Flutter - Guía Completa | `05_rutas_routing.md` | `05_rutas_routing.dart` | `Lab05Rutas` | Navegación real |
| 06 | Scaffold en Flutter - Guía Completa | `06_scaffold_navegacion.md` | `06_scaffold_navegacion.dart` | `Lab06Scaffold` | Interactivo local |
| 07 | Formularios en Flutter - Guía Completa | `07_formularios.md` | `07_formularios.dart` | `Lab07Formularios` | Formularios + `RadioGroup` |
| 08 | Temas (Themes) en Flutter - Guía completa | `08_temas_themes.md` | `08_temas_themes.dart` | `Lab08Themes` | Paletas Material 3 en vivo |
| 09 | Diseño Responsive y Safe Area en Flutter - Guía Completa | `09_responsive_design.md` | `09_responsive_design.dart` | `Lab09Responsive` | Layout adaptativo |
| 10 | Animaciones en Flutter - Guía Completa | `10_animaciones.md` | `10_animaciones.dart` | `Lab10Animaciones` | Animaciones implícitas/explícitas |
| 11 | Gestures y Eventos en Flutter: Guía Completa | `11_gestures_eventos.md` | `11_gestures_eventos.dart` | `Lab11Gestures` | Gestos y Drag & Drop |
| 12 | Gestión de Estado en Flutter - Guía Completa | `12_gestion_estado.md` | `12_gestion_estado.dart` | `Lab12GestionEstado` | `Provider` y `BLoC`/`Cubit` reales |
| 13 | Persistencia de Datos en Flutter - Guía Completa | `13_persistencia_datos.md` | `13_persistencia_datos.dart` | `Lab13Persistencia` | `SharedPreferences` + `SecureStorage` reales + sims |
| 14 | Consumo de APIs en Flutter - Guía Completa | `14_consumo_apis.md` | `14_consumo_apis.dart` | `Lab14ConsumoApis` | Peticiones reales (`http` y `dio`) |
| 15 | Firebase en Flutter: Guía Completa | `15_firebase.md` | `15_firebase.dart` | `Lab15Firebase` | Simulación interactiva en Dart |
| 16 | Testing en Flutter: Guía Completa | `16_testing.md` | `16_testing.dart` | `Lab16Testing` | Simulador de suite de pruebas |
| 17 | Manejo de Errores en Flutter: Guía Completa | `17_manejo_errores.md` | `17_manejo_errores.dart` | `Lab17ManejoErrores` | Excepciones, `ErrorWidget` y retry |
| 18 | Widgets Avanzados en Flutter: Guía Completa | `18_widgets_avanzados.md` | `18_widgets_avanzados.dart` | `Lab18WidgetsAvanzados` | `PageView`, `Slivers`, `DataTable`, Sheet |
| 19 | Performance Optimization en Flutter: Guía Completa | `19_performance_optimization.md` | `19_performance_optimization.dart` | `Lab19PerformanceOptimization` | Monitor `const`, `RepaintBoundary` |
| 20 | Riverpod: State Management Moderno en Flutter | `20_riverpod_state_management.md` | `20_riverpod_state_management.dart` | `Lab20Riverpod` | `ProviderScope` / `flutter_riverpod` real |
| 21 | Internacionalización (i18n) en Flutter: Guía Completa | `21_internacionalizacion.md` | `21_internacionalizacion.dart` | `Lab21Internacionalizacion` | `intl` real (`DateFormat`, `NumberFormat`, plurales) |
| 22 | Clean Architecture en Flutter: Guía Profesional | `22_clean_architecture.md` | `22_clean_architecture.dart` | `Lab22CleanArch` | Simulador de capas Domain/Data/UI |
| 23 | Device Access en Flutter: Cámara, Sensores, Ubicación | `23_device_access.md` | `23_device_access.dart` | `Lab23DeviceAccess` | Simulación multiplataforma de hardware |
| 24 | Monetización y App Stores en Flutter | `24_monetizacion_appstore.md` | `24_monetizacion_appstore.dart` | `Lab24Monetizacion` | Simulador de IAP/suscripciones |
| 25 | Flutter Web y Desktop: Guía Completa | `25_web_desktop.md` | `25_web_desktop.dart` | `Lab25WebDesktop` | `MouseRegion`, `Focus`, atajos `Ctrl+I` |
| 26 | Cambiar Icono y Branding de la App | `26_cambiar_icono_branding.md` | `26_cambiar_icono_branding.dart` | `Lab26Branding` | Previsualizador de iconos, splash y flavors |
| 27 | Organización de Carpetas en Proyectos Flutter | `27_organizacion_carpetas.md` | `27_organizacion_carpetas.dart` | `Lab27Estructura` | Explorador interactivo de arquitecturas |
| 28 | Paquetes Populares de pub.dev - Guía Completa | `28_paquetes_pub_dev_expanded.md` | `28_paquetes_pub_dev_expanded.dart` | `Lab28Paquetes` | Catálogo interactivo ampliado |
| 29 | Paquetes Populares de pub.dev | `29_paquetes_pub_dev.md` | `29_paquetes_pub_dev.dart` | `Lab29GestionDependencias` | Gestión de dependencias y `pubspec` |
| 30 | Anexo: Gestión de Estados y Testing | `30_gestion_de_estados_y_testing.md` | `30_gestion_de_estados_y_testing.dart` | `Lab30GestionEstadosTesting` | 7 técnicas reales (`setState`, `InheritedWidget`, `Provider`, `GetX`, `Riverpod`, `Cubit`, `BLoC`) + Runner 3 A |

---

## 5. Dependencias y Soporte Multiplataforma

### 5.1 Dependencias Activas (`pubspec.yaml`)

| Paquete | Versión | Uso principal | Web | Windows |
|---|---|---|---|---|
| `provider` | `^6.1.1` | Estado global (`NotebookProvider`), Lab 12 y Lab 30 | Sí | Sí |
| `flutter_markdown` + `markdown` | `^0.7.1` / `^7.3.0` | Renderizado de teoría Markdown y `CustomPreBuilder` | Sí | Sí |
| `multi_split_view` | `^3.6.1` | 3 paneles redimensionables en escritorio | Sí | Sí |
| `shared_preferences` | `^2.2.2` | Persistencia del modo oscuro y Lab 13 | Sí | Sí |
| `flutter_secure_storage` | `^9.0.0` | Almacenamiento cifrado en Lab 13 (Win32 DPAPI en Windows) | Sí | Sí (plugin C++) |
| `flutter_riverpod` | `^2.4.9` | Laboratorio 20 y Laboratorio 30 (`ProviderScope` aislado) | Sí | Sí |
| `flutter_bloc` + `equatable` | `^8.1.3` / `^2.0.5` | Laboratorio 12 y Laboratorio 30 (BLoC/Cubit) | Sí | Sí |
| `get` | `^4.7.3` | Laboratorio 30 (GetX con `RxInt`, `Obx` y limpieza en `dispose`) | Sí | Sí |
| `http` + `dio` | `^1.2.0` / `^5.4.0` | Laboratorio 14 (peticiones REST reales) | Sí | Sí |
| `flutter_localizations` + `intl` | SDK / `0.20.2` | Localización global y Laboratorio 21 | Sí | Sí |
| `cupertino_icons` | `^1.0.8` | Iconografía complementaria | Sí | Sí |

### 5.2 Dependencias Retiradas en la Auditoría

Se eliminaron de `pubspec.yaml` 8 paquetes sin ningún `import` en `lib/`: `firebase_core`, `firebase_auth`, `cloud_firestore`, `firebase_storage`, `firebase_messaging`, `google_sign_in`, `url_launcher` y `flutter_adaptive_scaffold`.  
**Impacto directo:** `windows/flutter/generated_plugins.cmake` pasó de registrar 6 plugins nativos (incluyendo la descarga/compilación del SDK C++ de Firebase para Windows) a registrar únicamente `flutter_secure_storage_windows`, reduciendo tiempos de compilación, dependencias nativas y tamaño final del paquete distribuible.

---

## 6. Registro de Auditoría y Correcciones Aplicadas

1. **Bloqueador de compilación Windows (`runner.exe.manifest`)**: Se renombró `windows/runner/runner.exe.manifest.xml` a `windows/runner/runner.exe.manifest` para coincidir con `windows/runner/CMakeLists.txt`.
2. **Identidad unificada multiplataforma**: Se actualizó `windows/CMakeLists.txt`, `windows/runner/main.cpp`, `windows/runner/Runner.rc`, `web/index.html`, `web/manifest.json`, `lib/main.dart` y `lib/ui/pages/home_page.dart` al nombre **«Curso de Programación en Flutter»**, versión **`1.0.0+1`** y binario **`CursoProgramacionFlutter.exe`**.
3. **Crash en tiempo de ejecución en el Lab 21**: Se añadió `await initializeDateFormatting()` en `main()` y `localizationsDelegates` / `supportedLocales` en `MaterialApp`, evitando `LocaleDataException` al formatear fechas con `DateFormat.yMMMMd('es_ES')`.
4. **Modo oscuro global y contraste en 29 laboratorios**: Se elevó `ThemeMode` a `NotebookProvider` con persistencia en `SharedPreferences`, eliminando el `Theme` local de `NotebookHomePage` (que dejaba diálogos y buscador en modo claro) y migrando las tarjetas `_buildExampleCard` y banners de los 29 laboratorios a colores semánticos de `Theme.of(context).colorScheme`.
5. **Títulos de lecciones con tildes**: `Lesson.extractTitleFromMarkdown()` lee ahora el `# H1` real de cada Markdown con fallback al nombre de archivo.
6. **Rendimiento en cambio de lección**: `NotebookProvider.selectLesson()` consume `lesson.content` ya precargado en memoria en lugar de releer `rootBundle.loadString()` en cada pulsación.
7. **Fugas de memoria y seguridad asíncrona**: Se añadió `dispose()` a `_splitController` (`home_page.dart`) y a los controladores/nodos de foco de los laboratorios `01`, `13`, `14`, `15`, `17`, `18` y `25`, además de guardas `if (!mounted) return;` tras operaciones `await` en los laboratorios `05`, `13`, `14`, `15`, `17` y `23`.
8. **Cargador Web moderno**: `web/index.html` migrado de `serviceWorkerVersion`/`flutter.js` a `<script src="flutter_bootstrap.js" async></script>`.
9. **Limpieza del analizador (164 → 0 issues)**: Excluido `build/**` y `dist/**` en `analysis_options.yaml`; eliminados archivos muertos (`assets/.DS_Store`, `markdown_viewer.dart`, `topic_list_tile.dart`); actualizadas APIs deprecadas (`.withValues(alpha: ...)`, `surfaceContainerHighest`, `RadioGroup`, `onWillAcceptWithDetails`/`onAcceptWithDetails`, `Color.toARGB32()`, `UnsupportedError`).
10. **Evolución `v1.1.0` (Lección 30 y Documentación Reutilizable)**: Incorporada la lección 30 (*Anexo: Gestión de Estados y Testing*) en Markdown y laboratorio unificado con las 7 técnicas reales (añadiendo `get: ^4.7.3`) + runner visual de Unit Testing (3 "A"), ampliada la suite a 12 tests automatizados (`test/lesson_30_state_management_test.dart`), añadido el **Módulo VIII** al Manual PDF (`v1.1.0`) y creada la guía operativa [docs/GUIA_INCORPORACION_CAPITULOS.md](GUIA_INCORPORACION_CAPITULOS.md).

---

## 7. Guía de Desarrollo, Pruebas y Distribución

### Requisitos del Entorno
- **Flutter SDK** `>= 3.41` (canal `stable`) y **Dart SDK** `>= 3.10`.
- **Para Windows Desktop**: Visual Studio 2022 con la carga *Desarrollo para el escritorio con C++*.
- **Para instalador Windows**: Inno Setup 6 (`ISCC.exe`).
- **Para Web**: Google Chrome o Microsoft Edge.

### Comandos Principales

```powershell
# Instalar dependencias
flutter pub get

# Verificar análisis estático (meta: 0 issues)
flutter analyze

# Ejecutar pruebas unitarias y de widgets
flutter test

# Ejecutar en desarrollo (Windows o Chrome)
flutter run -d windows
flutter run -d chrome

# Compilar versión de producción Web
flutter build web --release

# Compilar versión de producción Windows x64
flutter build windows --release

# Compilar instalador único de Windows (Inno Setup 6)
& "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe" "windows\installer\curso_flutter.iss"
```
