# -*- coding: utf-8 -*-
"""
Contenido pedagógico estructurado para el Manual de Estudio:
"Curso de Programación en Flutter" (Módulos V al VII, Capítulos 16 al 29).
"""

CHAPTERS_PART2 = {
    "16": {
        "objectives": [
            "Dominar la pirámide de testing en Flutter: Unit Tests, Widget Tests e Integration Tests.",
            "Escribir pruebas fiables con `flutter_test`, `WidgetTester`, `find`, `expect` y mocks (`mockito`/`mocktail`).",
            "Medir cobertura de código (`flutter test --coverage`) y prevenir regresiones automáticamente.",
        ],
        "concepts": [
            ("Unit Tests (Pruebas Unitarias)", "Validan funciones puras, modelos, validadores y lógica de negocio sin levantar interfaz gráfica. Son ultrarrápidas (milisegundos) y deben formar la base de la pirámide."),
            ("Widget Tests (Pruebas de Componentes)", "Usan `testWidgets` y `WidgetTester` (`pumpWidget`, `tap`, `enterText`, `pumpAndSettle`) para verificar renderizado, interacciones y estados de widgets en un entorno simulado rápido."),
            ("Integration Tests (End-to-End)", "Ejecutan la aplicación completa en un dispositivo o escritorio real (`integration_test`) para validar flujos críticos de principio a fin."),
            ("Dobles de prueba y aislamiento", "`SharedPreferences.setMockInitialValues({})`, `mockito` o `mocktail` sustituyen red y disco para que las pruebas sean deterministas y reproducibles sin internet."),
        ],
        "code_title": "Unit Test y Widget Test reales con flutter_test",
        "code": """void main() {
  test('extractTitleFromMarkdown extrae el H1 correctamente', () {
    const md = '# Temas en Flutter\\nContenido...';
    expect(Lesson.extractTitleFromMarkdown(md, 'Fallback'), 'Temas en Flutter');
  });

  testWidgets('Incrementa el contador al pulsar +1', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: Scaffold(body: CounterCard())));
    expect(find.text('Contador: 0'), findsOneWidget);

    await tester.tap(find.text('+1'));
    await tester.pump();
    expect(find.text('Contador: 1'), findsOneWidget);
  });
}""",
        "best_practices": [
            "Sigue el patrón **AAA** (*Arrange, Act, Assert*) en cada prueba para máxima legibilidad.",
            "Añade siempre un test de regresión cuando corrijas un bug crítico (por ejemplo, el test del Lab 21 con `initializeDateFormatting`).",
            "Evita `pumpAndSettle()` si el widget tiene una animación infinita (`CircularProgressIndicator` o `.repeat()`); usa `pump(Duration(...))`.",
        ],
        "summary": "Un conjunto equilibrado de pruebas unitarias y de widgets protege contra regresiones, documenta el comportamiento esperado y permite refactorizar con confianza antes de compilar cada release.",
        "questions": [
            ("¿Qué tipo de prueba en Flutter verifica la UI y las interacciones de usuario sin necesidad de un emulador físico?", ["Integration Test", "Widget Test", "Smoke Build", "Benchmark"], 1, "Los `Widget Tests` renderizan widgets en memoria con `WidgetTester` en fracciones de segundo."),
            ("¿Qué método de `WidgetTester` provoca un nuevo frame tras simular un toque?", ["tester.refresh()", "tester.pump()", "tester.build()", "tester.render()"], 1, "`tester.pump()` avanza el reloj y ejecuta el siguiente frame de renderizado."),
            ("¿Qué patrón estructura una prueba en Preparación, Acción y Verificación?", ["MVC", "AAA (Arrange-Act-Assert)", "FIFO", "SOLID"], 1, "AAA separa claramente el contexto inicial, la operación probada y las aserciones `expect`."),
        ],
    },
    "17": {
        "objectives": [
            "Capturar excepciones síncronas (`try/on/catch/finally`) y errores asíncronos con tipos modernos de Dart.",
            "Configurar manejadores globales (`FlutterError.onError`, `PlatformDispatcher.instance.onError`) y personalizar `ErrorWidget.builder`.",
            "Aplicar el patrón Result/Either y estrategias de reintento (*retry*) para construir apps resilientes.",
        ],
        "concepts": [
            ("Excepciones tipadas (`on`)", "Usa cláusulas `on FormatException`, `on UnsupportedError` (que reemplaza al deprecado `IntegerDivisionByZeroException`) antes de un `catch (e, stackTrace)` genérico para reaccionar con precisión."),
            ("Captura global en `main()`", "`FlutterError.onError` intercepta errores del framework (layout/build) y `PlatformDispatcher.instance.onError` captura excepciones asíncronas no manejadas en Futures/Streams, evitando cierres silenciosos."),
            ("ErrorWidget personalizado", "Sobrescribir `ErrorWidget.builder` en producción sustituye la temida pantalla roja/gris de error por un componente amigable con opción de reintentar."),
            ("Patrón Result y Retry", "Devolver un tipo sellado `sealed class Result<T>` (`Success` / `Failure`) obliga en compilación a tratar el caso de error; las políticas de reintento con *backoff* exponencial absorben microcortes de red."),
        ],
        "code_title": "Manejo tipado moderno con UnsupportedError y captura global",
        "code": """// 1. Captura específica moderna en Dart 3
try {
  final divisor = int.parse(input);
  final calc = 100 ~/ divisor;
  return 'Resultado: $calc';
} on UnsupportedError {
  return 'No se puede dividir por cero';
} on FormatException {
  return 'Ingresa un número entero válido';
}

// 2. Registro global en main()
FlutterError.onError = (details) {
  FlutterError.presentError(details);
  debugPrint('FlutterError: ${details.exception}');
};
PlatformDispatcher.instance.onError = (error, stack) {
  debugPrint('Async error: $error');
  return true;
};""",
        "best_practices": [
            "No dejes bloques `catch (e) {}` vacíos: como mínimo registra el error y su `StackTrace`.",
            "Usa `sealed class` de Dart 3 para modelar resultados `Success<T>` / `Failure` con `switch` exhaustivo.",
            "En reintentos automáticos, fija siempre un límite máximo de intentos y verifica `mounted` en cada iteración.",
        ],
        "summary": "La resiliencia se diseña en tres niveles: capturas tipadas locales (`on`/`Result`), reintentos controlados para fallos transitorios y manejadores globales (`FlutterError.onError` + `PlatformDispatcher`) como red de seguridad.",
        "questions": [
            ("En Dart 3 moderno, ¿qué excepción sustituye a la deprecada `IntegerDivisionByZeroException`?", ["ZeroException", "UnsupportedError", "RangeError", "StateError"], 1, "La división entera por cero (`~/ 0`) lanza `UnsupportedError`."),
            ("¿Qué manejador captura errores asíncronos no atrapados fuera del ciclo `build()` de Flutter?", ["WidgetError.handler", "PlatformDispatcher.instance.onError", "Navigator.onError", "Theme.onError"], 1, "`PlatformDispatcher.instance.onError` atrapa errores de zona raíz en Dart moderno."),
            ("¿Qué ventaja aporta modelar errores con una `sealed class Result<T>` en Dart 3?", ["Elimina la necesidad de async", "El compilador exige cubrir tanto el éxito como el fallo en un `switch`", "Evita compilar tests", "Acelera las animaciones"], 1, "Las clases selladas garantizan comprobación exhaustiva en tiempo de compilación."),
        ],
    },
    "18": {
        "objectives": [
            "Implementar carruseles y tutoriales paginados con `PageView` y `PageController`.",
            "Crear efectos de scroll coordinados mediante `CustomScrollView`, `SliverAppBar` y `SliverList`.",
            "Presentar datos estructurados y paneles emergentes con `DataTable`, `ExpansionTile` y `DraggableScrollableSheet`.",
        ],
        "concepts": [
            ("PageView y PageController", "Permite deslizar páginas completas horizontal o verticalmente (onboarding, galerías). Recuerda liberar siempre el `PageController` en `dispose()`."),
            ("Slivers (`CustomScrollView`)", "Los *Slivers* son porciones de área desplazable que coordinan animaciones de cabecera (`SliverAppBar` expandible/fijada), listas (`SliverList`) y cuadrículas (`SliverGrid`) dentro de un único viewport eficiente."),
            ("DataTable y ExpansionTile", "`DataTable` muestra tablas ordenables con columnas/filas (envuélvela en `SingleChildScrollView(scrollDirection: Axis.horizontal)` en pantallas estrechas); `ExpansionTile` crea acordeones nativos de Material."),
            ("DraggableScrollableSheet y PopScope", "`DraggableScrollableSheet` implementa paneles inferiores arrastrables tipo mapas; `PopScope` (reemplazo moderno del deprecado `WillPopScope`) intercepta el botón Atrás con soporte para gestos predictivos."),
        ],
        "code_title": "CustomScrollView con SliverAppBar y SliverList",
        "code": """CustomScrollView(
  slivers: [
    const SliverAppBar(
      expandedHeight: 140,
      floating: true,
      pinned: true,
      flexibleSpace: FlexibleSpaceBar(title: Text('Catálogo Sliver')),
    ),
    SliverList.builder(
      itemCount: 30,
      itemBuilder: (context, index) => ListTile(
        leading: const Icon(Icons.label_outline),
        title: Text('Elemento Sliver #$index'),
      ),
    ),
  ],
)""",
        "best_practices": [
            "Usa `PopScope` en lugar del obsoleto `WillPopScope` en Flutter 3.16+.",
            "Cuando uses `DraggableScrollableSheet`, pasa el `scrollController` del builder a tu `ListView` interior para que el arrastre de la hoja y el scroll de la lista se coordinen.",
            "Adapta siempre el fondo de `DraggableScrollableSheet` con `Theme.of(context).colorScheme.surface` para compatibilidad con modo oscuro.",
        ],
        "summary": "Los widgets avanzados (`PageView`, `Slivers`, `DataTable`, `ExpansionTile`, `DraggableScrollableSheet`) permiten construir interfaces complejas de calidad profesional sin recurrir a paquetes externos innecesarios.",
        "questions": [
            ("¿Dentro de qué widget contenedor deben colocarse `SliverAppBar` y `SliverList`?", ["ListView", "Column", "CustomScrollView", "Stack"], 2, "`CustomScrollView` orquesta múltiples slivers dentro de un único viewport desplazable."),
            ("¿Qué widget moderno reemplaza al obsoleto `WillPopScope` para controlar el botón Atrás?", ["BackGuard", "PopScope", "RouteLock", "ExitBoundary"], 1, "`PopScope` soporta navegación predictiva en Android y API declarativa `canPop`."),
            ("Al usar un `PageController` en un `StatefulWidget`, ¿qué debes hacer obligatoriamente en `dispose()`?", ["Llamar a `jumpToPage(0)`", "Llamar a `_controller.dispose()`", "Nada, se libera solo", "Ponerlo a null"], 1, "Todo controlador de scroll/página debe liberarse con `dispose()` para evitar fugas."),
        ],
    },
    "19": {
        "objectives": [
            "Diagnosticar cuellos de botella de fotogramas (jank) y memoria usando Flutter DevTools.",
            "Minimizar rebuilds y repintados mediante `const`, `RepaintBoundary`, `ListView.builder` y `context.select`.",
            "Descargar trabajo intensivo de CPU a `Isolate.run` para mantener 60/120 FPS estables.",
        ],
        "concepts": [
            ("Presupuesto de Frame (16.6 ms / 8.3 ms)", "Para lograr 60 FPS fluidos, cada fotograma (build + layout + paint) debe completarse en menos de 16.6 ms (8.3 ms a 120 Hz). El perfilado SIEMPRE debe realizarse en modo `--profile`, nunca en `debug`."),
            ("Constructores `const` y grano fino", "Marcar widgets invariantes como `const` permite a Flutter cortocircuitar la fase de reconciliación del árbol. Dividir widgets grandes en clases `StatelessWidget` pequeñas (en lugar de métodos helper) aísla los rebuilds."),
            ("RepaintBoundary", "Aísla capas que cambian a alta frecuencia (como un reloj o animación continua) en su propia textura de composición para que no obliguen a repintar widgets estáticos vecinos."),
            ("Memoria, imágenes e Isolates", "Usa `cacheWidth`/`cacheHeight` en imágenes grandes, libera todos los controladores en `dispose()` y mueve parseos JSON masivos o cifrados pesados a `Isolate.run(() => ...)` para no bloquear el hilo UI."),
        ],
        "code_title": "Aislamiento de repintado y ejecución en segundo plano con Isolate.run",
        "code": """// 1. Aislamiento visual de una animación continua
const RepaintBoundary(
  child: CircularProgressIndicator(),
);

// 2. Procesamiento pesado fuera del hilo principal UI (Dart 3)
Future<List<dynamic>> parseLargeJson(String rawJson) {
  return Isolate.run(() => jsonDecode(rawJson) as List<dynamic>);
}""",
        "best_practices": [
            "Mide el rendimiento real siempre en `--profile` o `--release`, jamás con las métricas del modo `debug`.",
            "Evita `Opacity` con valores intermedios en árboles complejos; usa `AnimatedOpacity`, `FadeTransition` o colores con `.withValues(alpha: ...)`.",
            "Reemplaza métodos `_buildHugeSection()` por subclases `const _SectionWidget()` para habilitar optimizaciones del Element tree.",
        ],
        "summary": "El rendimiento excelente en Flutter nace de hábitos constantes: widgets `const`, listas lazy, escucha selectiva de estado, `RepaintBoundary` en animaciones, `dispose()` disciplinado e `Isolate.run` para CPU intensiva.",
        "questions": [
            ("¿En qué modo de compilación debes medir el rendimiento real de FPS con Flutter DevTools?", ["Debug", "Profile", "Test", "Analyze"], 1, "El modo `profile` compila AOT como release pero mantiene los hooks de telemetría de DevTools."),
            ("¿Para qué sirve envolver una animación compleja en un `RepaintBoundary`?", ["Para detener la animación", "Para crear una capa independiente y evitar repintar widgets estáticos circundantes", "Para reducir el tamaño del .exe", "Para guardar en caché de disco"], 1, "Aísla el área de repintado a una capa propia en el motor gráfico Impeller/Skia."),
            ("¿Qué API moderna de Dart ejecuta una función pesada de CPU en un hilo aislado sin congelar la UI?", ["Future.microtask", "Isolate.run", "Timer.periodic", "Stream.value"], 1, "`Isolate.run` lanza un isolate de corta duración y devuelve el resultado en un `Future`."),
        ],
    },
    "20": {
        "objectives": [
            "Entender por qué Riverpod resuelve las limitaciones históricas de Provider (independencia de `BuildContext`, seguridad en compilación).",
            "Distinguir `Provider`, `StateProvider`, `NotifierProvider`, `FutureProvider` y `StreamProvider`.",
            "Combinar providers reactivamente con `ref.watch`, ejecutar acciones con `ref.read` y probarlos con `ProviderContainer`.",
        ],
        "concepts": [
            ("ProviderScope y `WidgetRef`", "En Riverpod los providers son variables globales finales declarativas; el estado real vive en un `ProviderScope` ancestro. Los widgets heredan de `ConsumerWidget` o `ConsumerStatefulWidget` y reciben `WidgetRef ref`."),
            ("Catálogo de Providers", "`Provider` (valores computados/inyección), `StateProvider` (estado simple), `NotifierProvider` / `AsyncNotifierProvider` (lógica de negocio estructurada), `FutureProvider` y `StreamProvider` (datos asíncronos representados con `AsyncValue.when`)."),
            ("Composición reactiva y modificadores", "Un provider puede observar a otro con `ref.watch(otherProvider)` recalculándose automáticamente. `.autoDispose` libera estado cuando nadie lo escucha y `.family` permite parametrizarlo (ej. `userProvider(id)`)."),
            ("Testing sin UI", "`ProviderContainer(overrides: [...])` permite testear toda la lógica reactiva de Riverpod en pruebas unitarias puras sin montar ningún widget."),
        ],
        "code_title": "Composición reactiva y AsyncValue con flutter_riverpod",
        "code": """final counterProvider = StateProvider<int>((ref) => 0);

// Provider derivado: se recalcula automáticamente al cambiar counterProvider
final doubledProvider = Provider<int>((ref) => ref.watch(counterProvider) * 2);

class RiverpodCounterView extends ConsumerWidget {
  const RiverpodCounterView({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final count = ref.watch(counterProvider);
    final doubled = ref.watch(doubledProvider);
    return Column(
      children: [
        Text('Valor: $count · Doble: $doubled'),
        ElevatedButton(
          onPressed: () => ref.read(counterProvider.notifier).state++,
          child: const Text('Incrementar'),
        ),
      ],
    );
  }
}""",
        "best_practices": [
            "Usa `ref.watch` dentro de `build()` y `ref.read` exclusivamente dentro de callbacks (`onPressed`, `onChanged`).",
            "Aplica `.autoDispose` a providers ligados a pantallas temporales (como búsquedas o detalles) para evitar retener memoria innecesaria.",
            "Aprovecha `ref.select` (`ref.watch(userProvider.select((u) => u.name))`) para evitar rebuilds cuando cambien otros campos.",
        ],
        "summary": "Riverpod ofrece gestión de estado e inyección de dependencias segura en tiempo de compilación, sin depender de `BuildContext`, con soporte nativo para asincronía (`AsyncValue`) y tests unitarios limpios vía `ProviderContainer`.",
        "questions": [
            ("¿Qué widget raíz debe envolver el árbol (o un subárbol aislado como el Lab 20) para usar `flutter_riverpod`?", ["MultiProvider", "ProviderScope", "BlocProvider", "InheritedTheme"], 1, "`ProviderScope` almacena el estado de todos los providers de Riverpod."),
            ("¿Qué tipo devuelve un `FutureProvider` en Riverpod para manejar datos, carga y error de forma segura?", ["AsyncSnapshot", "AsyncValue", "ResultFuture", "StateStream"], 1, "`AsyncValue<T>` ofrece `.when(data: ..., loading: ..., error: ...)` exhaustivo."),
            ("¿Qué modificador libera automáticamente el estado de un provider cuando ningún widget lo escucha?", [".family", ".autoDispose", ".cached", ".singleton"], 1, "`.autoDispose` destruye el estado automáticamente al perder todos sus observadores."),
        ],
    },
    "21": {
        "objectives": [
            "Configurar `flutter_localizations`, `localizationsDelegates` y `supportedLocales` en `MaterialApp`.",
            "Inicializar y utilizar `intl` (`initializeDateFormatting`, `DateFormat`, `NumberFormat` e `Intl.plural`).",
            "Conocer el flujo profesional con archivos `.arb`, `l10n.yaml` y soporte bidireccional RTL.",
        ],
        "concepts": [
            ("i18n vs l10n", "**Internacionalización (i18n)** es preparar la arquitectura del software para soportar múltiples idiomas y regiones; **Localización (l10n)** es traducir textos y adaptar formatos (fechas, monedas, plurales) a cada cultura concreta."),
            ("Delegados de MaterialApp", "Registrar `GlobalMaterialLocalizations.delegate`, `GlobalWidgetsLocalizations.delegate` y `GlobalCupertinoLocalizations.delegate` traduce automáticamente selectores de fecha, diálogos y direcciones de texto RTL (árabe, hebreo)."),
            ("Inicialización obligatoria de `intl`", "Antes de llamar a `DateFormat.yMMMMd('es_ES')` o cualquier locale distinto de `en_US`, es **obligatorio** invocar `await initializeDateFormatting();` (de `package:intl/date_symbol_data_local.dart`) al arrancar la app; de lo contrario se lanza `LocaleDataException`."),
            ("Archivos `.arb` y pluralización", "En proyectos multilenguaje reales se definen diccionarios `app_es.arb`, `app_en.arb` con sintaxis ICU para plurales (`zero`/`one`/`other`) y género, generando una clase `AppLocalizations` tipada en compilación."),
        ],
        "code_title": "Inicialización segura de intl y formato regional de fechas y monedas",
        "code": """// En main():
await initializeDateFormatting();

// Uso en widgets:
final now = DateTime.now();
final fechaEs = DateFormat.yMMMMd('es_ES').add_jm().format(now);
final precioEur = NumberFormat.simpleCurrency(locale: 'es_ES').format(12345.67);
final mensaje = Intl.plural(
  count,
  zero: 'No tienes artículos.',
  one: 'Tienes 1 artículo.',
  other: 'Tienes $count artículos.',
);""",
        "best_practices": [
            "Llama a `await initializeDateFormatting()` en `main()` antes de `runApp()` si usas `DateFormat` con locales específicos.",
            "Usa `EdgeInsetsDirectional` (`start`/`end`) en lugar de `left`/`right` si tu app soportará idiomas RTL.",
            "No concatenes fragmentos de frases traducidas; usa placeholders ICU (`'Hola {name}'`) porque el orden gramatical cambia entre idiomas.",
        ],
        "summary": "La internacionalización correcta combina `flutter_localizations` en `MaterialApp`, inicialización de `intl` para fechas/monedas/plurales y diccionarios `.arb` que desacoplan las traducciones del código.",
        "questions": [
            ("¿Qué excepción lanza `DateFormat.yMMMMd('es_ES')` si olvidas llamar antes a `initializeDateFormatting()`?", ["FormatException", "LocaleDataException", "ArgumentError", "StateError"], 1, "`intl` requiere cargar los símbolos de fecha regionales con `initializeDateFormatting()`."),
            ("¿Qué formato de archivo utiliza el generador oficial `gen-l10n` de Flutter para guardar traducciones?", [".xml", ".arb (Application Resource Bundle)", ".ini", ".csv"], 1, "Los archivos `.arb` (basados en JSON con metadatos ICU) son el estándar oficial de Flutter."),
            ("¿Qué clase sustituye a `EdgeInsets.only(left: 16)` para adaptarse automáticamente a idiomas RTL como el árabe?", ["EdgeInsetsSymmetric", "EdgeInsetsDirectional.only(start: 16)", "Padding.rtl", "Alignment.centerLeft"], 1, "`EdgeInsetsDirectional` traduce `start`/`end` según la dirección del texto activa."),
        ],
    },
    "22": {
        "objectives": [
            "Comprender la Regla de Dependencia de Clean Architecture aplicada a Flutter.",
            "Separar responsabilidades entre las capas **Domain**, **Data** y **Presentation**.",
            "Integrar Inyección de Dependencias (`get_it` o `Riverpod`) para desacoplar implementaciones concretas.",
        ],
        "concepts": [
            ("Regla de Dependencia", "Las dependencias apuntan SIEMPRE hacia adentro: **Presentation → Domain ← Data**. La capa **Domain** es Dart puro (sin `flutter/material.dart`, sin `http`, sin `sqflite`)."),
            ("Domain Layer (Núcleo)", "Contiene **Entities** (objetos de negocio puros), **Repository interfaces** (contratos abstractos `abstract class UserRepository`) y **Use Cases** (acciones de negocio de responsabilidad única como `GetUserProfileUseCase`)."),
            ("Data Layer (Implementación)", "Contiene **Models / DTOs** (con `fromJson`/`toJson` que extienden o mapean a Entities), **DataSources** (remoto REST y caché local) y la implementación concreta `UserRepositoryImpl`."),
            ("Presentation Layer (UI y Estado)", "Widgets, páginas y gestores de estado (`Provider`/`Riverpod`/`BLoC`) que invocan únicamente **Use Cases** del dominio y transforman resultados en estados visuales."),
        ],
        "code_title": "Separación de contrato en Domain e implementación en Data",
        "code": """// DOMAIN (Dart puro): contrato desacoplado
abstract class LessonRepository {
  Future<List<LessonEntity>> getAllLessons();
}

class GetLessonsUseCase {
  final LessonRepository repository;
  const GetLessonsUseCase(this.repository);
  Future<List<LessonEntity>> call() => repository.getAllLessons();
}

// DATA: implementación concreta intercambiable en tests o producción
class AssetLessonRepository implements LessonRepository {
  @override
  Future<List<LessonEntity>> getAllLessons() async => [/* carga desde assets */];
}""",
        "best_practices": [
            "Aplica Clean Architecture de forma pragmática: en apps medianas/grandes por *feature* (`features/auth/{data,domain,presentation}`) evita archivos gigantes sin caer en sobreingeniería innecesaria.",
            "Nunca importes paquetes de UI (`package:flutter/material.dart`) dentro de la capa `domain/`.",
            "Inyecta dependencias por constructor para facilitar tests con repositorios falsos (mocks/fakes).",
        ],
        "summary": "Clean Architecture protege las reglas de negocio frente a cambios de framework, API o base de datos, separando `Domain` (puro), `Data` (fuentes concretas) y `Presentation` (UI y estado).",
        "questions": [
            ("En Clean Architecture, ¿qué capa debe permanecer en Dart puro sin depender de Flutter ni de librerías HTTP?", ["Presentation", "Data", "Domain", "Infrastructure"], 2, "El núcleo `Domain` solo contiene entidades, casos de uso y contratos abstractos."),
            ("¿Dónde se implementan los métodos `fromJson` / `toJson` y las llamadas a `Dio` o `SQLite`?", ["En la capa Data (Models y DataSources)", "En los widgets `StatelessWidget`", "En las Entities de Domain", "En `main.dart`"], 0, "La serialización y las fuentes externas son detalles de infraestructura propios de la capa `Data`."),
            ("¿Qué beneficio principal aporta inyectar `LessonRepository` por constructor en un caso de uso?", ["Aumenta el tamaño del código", "Permite sustituir la fuente real por un mock/fake en pruebas unitarias", "Elimina la necesidad de Dart", "Activa el modo oscuro"], 1, "La inversión de dependencias hace el dominio 100% testeable de forma aislada."),
        ],
    },
    "23": {
        "objectives": [
            "Gestionar el ciclo de permisos en tiempo de ejecución (`granted`, `denied`, `permanentlyDenied`).",
            "Conocer los plugins estándar para cámara (`image_picker`), GPS (`geolocator`), sensores (`sensors_plus`) e info del dispositivo (`device_info_plus`).",
            "Diseñar fallbacks elegantes cuando la app corre en Web o Desktop sin hardware móvil.",
        ],
        "concepts": [
            ("Permisos en tiempo de ejecución", "Con `permission_handler` la app debe solicitar permisos justo en el contexto de uso (*just-in-time*), explicar al usuario por qué se necesitan y ofrecer abrir los ajustes del sistema si fueron denegados permanentemente."),
            ("Manifiestos nativos obligatorios", "En Android (`AndroidManifest.xml`) e iOS (`Info.plist`, claves `NSCameraUsageDescription`, `NSLocationWhenInUseUsageDescription`) hay que declarar cada permiso o el sistema cerrará la app al solicitarlo."),
            ("Hardware y sensores", "`image_picker` captura fotos/galería; `geolocator` obtiene coordenadas y calcula distancias; `sensors_plus` expone acelerómetro y giroscopio como `Stream`."),
            ("Degradación elegante multiplataforma", "En Web y Windows Desktop muchos sensores móviles no existen: comprobar `kIsWeb` / `defaultTargetPlatform` y ofrecer alternativas (selector de archivos o simulación didáctica) evita crashes."),
        ],
        "code_title": "Flujo seguro de comprobación multiplataforma y permisos",
        "code": """Future<void> requestCameraFeature(BuildContext context) async {
  if (kIsWeb || defaultTargetPlatform == TargetPlatform.windows) {
    // Alternativa en escritorio/web: abrir selector de archivos o flujo adaptado
    return;
  }
  // En móvil: solicitar permiso con permission_handler y verificar `mounted`
  if (!context.mounted) return;
}""",
        "best_practices": [
            "Nunca pidas todos los permisos al abrir la app por primera vez; solicítalos solo cuando el usuario pulse la función que los requiere.",
            "Cierra siempre las suscripciones de `Stream` de GPS o acelerómetro en `dispose()` para no drenar la batería.",
            "Verifica siempre `mounted` tras esperas de cámara o geolocalización.",
        ],
        "summary": "El acceso al hardware exige tres pilares: declaración nativa en manifiestos, solicitud respetuosa de permisos en contexto y degradación elegante cuando se ejecuta en escritorio o navegador.",
        "questions": [
            ("¿Cuándo es mejor solicitar un permiso sensible como la cámara o el GPS?", ["Al abrir la app antes de mostrar el login", "Justo cuando el usuario activa la funcionalidad que lo necesita", "Dentro de `dispose()`", "En un bucle infinito"], 1, "Los permisos *just-in-time* aumentan drásticamente la tasa de aceptación del usuario."),
            ("En iOS, ¿dónde debes declarar los textos explicativos de uso de cámara o ubicación?", ["pubspec.yaml", "ios/Runner/Info.plist", "windows/Runner.rc", "web/index.html"], 1, "Apple exige claves `NS*UsageDescription` en `Info.plist` bajo pena de rechazo o crash."),
            ("¿Cómo debes proteger una función que usa sensores móviles si tu app también compila para Windows?", ["Eliminando soporte Windows", "Comprobando la plataforma (`defaultTargetPlatform` / `kIsWeb`) y ofreciendo un fallback", "Ignorando el error sin try/catch", "Usando `dart:html`"], 1, "La detección de plataforma permite mantener un único código base seguro."),
        ],
    },
    "24": {
        "objectives": [
            "Comparar modelos de monetización: Compras In-App (IAP), Suscripciones y Publicidad (AdMob).",
            "Conocer los requisitos técnicos y legales de publicación en Google Play, App Store y distribución directa Windows.",
            "Integrar validación de recibos en backend y analítica de conversión.",
        ],
        "concepts": [
            ("In-App Purchases y Suscripciones", "Mediante `in_app_purchase` (o servicios como RevenueCat), los productos digitales se clasifican en **consumibles** (monedas), **no consumibles** (desbloqueo Pro permanente) y **suscripciones renovables**."),
            ("Seguridad y validación en servidor", "Nunca confíes únicamente en un booleano local guardado en el dispositivo para desbloquear contenido de pago: valida los recibos criptográficos con las APIs de Google Play / Apple App Store desde tu backend."),
            ("Publicidad responsable", "Con `google_mobile_ads` utiliza siempre **IDs de prueba** durante el desarrollo (usar IDs reales en debug puede suspender tu cuenta) y evita anuncios intrusivos que degraden la retención."),
            ("Checklist de publicación en tiendas", "Firma digital de releases (`keystore`/certificados), políticas de privacidad visibles, capturas por tamaño de pantalla, eliminación de cuentas si hay registro y versionado semántico (`major.minor.patch+build`)."),
        ],
        "code_title": "Versionado semántico en pubspec.yaml y control de entitlements",
        "code": """# En pubspec.yaml:
# Formato: MAJOR.MINOR.PATCH+BUILD_NUMBER
version: 1.0.0+1

// En Dart: modelo inmutable de estado de suscripción validado por servidor
enum PlanTier { free, proMonthly, proAnnual }

class EntitlementState {
  final PlanTier tier;
  final DateTime? expiresAt;
  const EntitlementState({required this.tier, this.expiresAt});
  bool get isPro => tier != PlanTier.free && (expiresAt?.isAfter(DateTime.now()) ?? true);
}""",
        "best_practices": [
            "Usa siempre IDs de prueba de AdMob en entornos `dev`/`debug`.",
            "Ofrece siempre un botón visible de **«Restaurar compras»** (requisito obligatorio en Apple App Store).",
            "Incrementa siempre el número de compilación (`+1`, `+2`, ...) en cada subida a tienda.",
        ],
        "summary": "Publicar y monetizar con éxito requiere combinar la pasarela oficial de cada tienda, validación en servidor, cumplimiento estricto de políticas y versionado disciplinado.",
        "questions": [
            ("En `version: 1.0.0+1` dentro de `pubspec.yaml`, ¿qué representa el `+1`?", ["Número de idiomas", "El código interno de build (`versionCode` / `CFBundleVersion`)", "Cantidad de pantallas", "Nivel de compresión"], 1, "El número tras `+` es el identificador incremental de compilación exigido por las tiendas."),
            ("¿Dónde debe realizarse la verificación fiable de un recibo de compra In-App?", ["En SharedPreferences", "En un servidor backend seguro contra las APIs de la tienda", "En un comentario del código", "Solo en el cliente"], 1, "La validación en servidor impide manipulaciones locales del cliente."),
            ("¿Qué botón es obligatorio incluir en apps con compras no consumibles o suscripciones en iOS?", ["Botón de cierre forzado", "Restaurar compras", "Cambiar fuente", "Limpiar caché"], 1, "Apple exige permitir al usuario recuperar sus compras previas al reinstalar o cambiar de dispositivo."),
        ],
    },
    "25": {
        "objectives": [
            "Dominar las diferencias clave de **Flutter Web** (`flutter_bootstrap.js`, renderers, CORS) y **Flutter Desktop** (Windows Win32, CMake, tamaño de ventana).",
            "Añadir ergonomía propia de escritorio: `MouseRegion`, cursores, scroll con ratón y atajos de teclado (`Focus`, `Shortcuts`, `Intent`).",
            "Compilar y empaquetar aplicaciones autónomas para Web y Windows x64.",
        ],
        "concepts": [
            ("Flutter Web moderno", "A partir de Flutter 3.22+, `web/index.html` carga la app mediante `<script src=\"flutter_bootstrap.js\" async></script>`, sustituyendo al antiguo `serviceWorkerVersion` + `flutter.js`. `flutter build web --release` genera un sitio estático listo para cualquier CDN o servidor HTTPS."),
            ("Flutter Desktop en Windows", "Compila código Dart a binario nativo AOT x64 mediante Visual Studio C++ y CMake (`windows/CMakeLists.txt`). El resultado en `build/windows/x64/runner/Release/` incluye el `.exe`, `flutter_windows.dll`, DLLs de plugins y la carpeta `data/`."),
            ("Interacción de ratón y teclado", "`MouseRegion` detecta *hover* y cambia el cursor (`SystemMouseCursors.click`); `MaterialScrollBehavior.dragDevices` habilita arrastre con ratón; `Focus` + `KeyDownEvent` o `Shortcuts`/`Actions` habilitan atajos como `Ctrl+I` o `Ctrl+F`."),
            ("Distribución autónoma en Windows", "El `.exe` de Flutter depende de sus DLLs y carpeta `data/` contiguas. Para entregar al usuario final se distribuye como **paquete ZIP portable** o mediante un **instalador único `Setup.exe`** (Inno Setup) o paquete MSIX."),
        ],
        "code_title": "Atajo de teclado con Focus y cursor hover en Desktop/Web",
        "code": """Focus(
  focusNode: _focusNode,
  onKeyEvent: (node, event) {
    if (event is KeyDownEvent &&
        event.logicalKey == LogicalKeyboardKey.keyI &&
        HardwareKeyboard.instance.isControlPressed) {
      setState(() => _count++);
      return KeyEventResult.handled;
    }
    return KeyEventResult.ignored;
  },
  child: MouseRegion(
    cursor: SystemMouseCursors.click,
    onEnter: (_) => setState(() => _hover = true),
    onExit: (_) => setState(() => _hover = false),
    child: /* widget interactivo */,
  ),
)""",
        "best_practices": [
            "No importes `dart:io` directamente si también compilas para Web, ni `dart:html` si también compilas para Windows; usa `kIsWeb` y `defaultTargetPlatform`.",
            "En Windows, mantén sincronizados `BINARY_NAME` (`windows/CMakeLists.txt`), el título Win32 (`windows/runner/main.cpp`), los metadatos (`Runner.rc`) y `runner.exe.manifest`.",
            "Recuerda siempre distribuir el `.exe` junto a `flutter_windows.dll`, DLLs de plugins y la carpeta `data/` (o empaquetado con Inno Setup).",
        ],
        "summary": "Un mismo proyecto Flutter puede brillar en Web y Windows Desktop adaptando el cargador Web (`flutter_bootstrap.js`), la ergonomía de ratón/teclado y el empaquetado nativo de escritorio.",
        "questions": [
            ("¿Qué script moderno reemplaza al obsoleto `flutter.js` + `serviceWorkerVersion` en `web/index.html`?", ["main_loader.js", "flutter_bootstrap.js", "dart_init.js", "web_runner.js"], 1, "`flutter_bootstrap.js` unifica la detección de renderer y la inicialización moderna en Flutter Web."),
            ("Al distribuir una aplicación Flutter compilada para Windows, ¿basta con copiar únicamente el archivo `.exe`?", ["Sí, es un binario estático único", "No, requiere junto a él `flutter_windows.dll`, DLLs de plugins y la carpeta `data/`", "Solo si está en modo oscuro", "Solo en Windows 11"], 1, "El runner Win32 carga en tiempo de ejecución el motor `flutter_windows.dll` y los assets de `data/`."),
            ("¿Qué widget permite detectar cuándo el cursor del ratón entra o sale de un área en Web y Desktop?", ["TouchArea", "MouseRegion", "PointerBox", "HoverScaffold"], 1, "`MouseRegion` expone `onEnter`, `onExit`, `onHover` y `cursor`."),
        ],
    },
    "26": {
        "objectives": [
            "Personalizar icono, nombre visible, título de ventana y metadatos de versión en todas las plataformas.",
            "Configurar pantallas de carga (*Splash Screen*) y esquemas de marca consistentes.",
            "Separar entornos `dev`, `staging` y `prod` mediante *Flavors* y `--dart-define`.",
        ],
        "concepts": [
            ("Identidad multiplataforma coherente", "Cada plataforma almacena el nombre visible y el icono en archivos propios: `web/index.html` y `web/manifest.json` (Web), `windows/CMakeLists.txt` + `main.cpp` + `Runner.rc` + `app_icon.ico` (Windows), `AndroidManifest.xml` (Android) e `Info.plist` (iOS)."),
            ("Herramientas de automatización", "`flutter_launcher_icons` genera automáticamente todas las resoluciones de icono desde una imagen maestra PNG; `flutter_native_splash` configura la pantalla nativa de arranque evitando el pantallazo blanco inicial."),
            ("Metadatos Win32 (`Runner.rc`)", "Controlan la pestaña *Detalles* en Propiedades de Windows Explorer: `ProductName`, `FileDescription`, `CompanyName`, `OriginalFilename` y `FileVersion`."),
            ("Entornos (Flavors y `--dart-define`)", "Permiten compilar versiones DEV/QA/PROD con distintas URLs de API, banners de depuración y nombres de aplicación sin duplicar el repositorio."),
        ],
        "code_title": "Configuración de entorno en tiempo de compilación con String.fromEnvironment",
        "code": """// Compilar pasando entorno:
// flutter build windows --release --dart-define=APP_ENV=prod

class AppConfig {
  static const String env = String.fromEnvironment('APP_ENV', defaultValue: 'dev');
  static bool get isProd => env == 'prod';
  static String get apiBaseUrl =>
      isProd ? 'https://api.miapp.com' : 'https://api.dev.miapp.com';
}""",
        "best_practices": [
            "Mantén coherente el nombre visible de marca en Web, Windows e instalador sin atarlo a una sola plataforma.",
            "En `windows/runner/main.cpp`, usa secuencias Unicode (`\\u00F3`) en literales `L\"...\"` para garantizar tildes perfectas bajo cualquier codificación de MSVC.",
            "Elimina referencias por defecto como `com.example` antes de distribuir una versión 1.0.",
        ],
        "summary": "El branding profesional cuida cada punto de contacto: icono, nombre multiplataforma, metadatos binarios limpios, splash screen y separación segura de entornos mediante `--dart-define` o flavors.",
        "questions": [
            ("¿Qué archivo controla el nombre del producto, descripción y versión visibles en *Propiedades* de un `.exe` de Windows?", ["pubspec.lock", "windows/runner/Runner.rc", "analysis_options.yaml", "web/manifest.json"], 1, "`Runner.rc` define el bloque `VS_VERSION_INFO` incrustado en el ejecutable Win32."),
            ("¿Qué paquete automatiza la generación de iconos para múltiples resoluciones a partir de una sola imagen?", ["http", "flutter_launcher_icons", "equatable", "intl"], 1, "`flutter_launcher_icons` genera y coloca todos los tamaños requeridos por plataforma."),
            ("¿Cómo pasas una variable de entorno (`APP_ENV=prod`) en compilación a Flutter?", ["--set-env", "--dart-define=APP_ENV=prod", "--flavor-var", "--const-env"], 1, "`--dart-define` inyecta constantes accesibles con `String.fromEnvironment`."),
        ],
    },
    "27": {
        "objectives": [
            "Comparar la organización por capas (*layer-first*) frente a la organización por funcionalidades (*feature-first*).",
            "Aplicar convenciones oficiales de Dart para nombres de archivos, clases e imports.",
            "Mantener una estructura escalable que facilite el onboarding y el mantenimiento a largo plazo.",
        ],
        "concepts": [
            ("Organización Layer-First (por capas)", "Agrupa todo en `lib/config/`, `lib/models/`, `lib/providers/`, `lib/ui/` (justo la estructura que emplea este proyecto). Es sumamente clara y navegable para proyectos pequeños y medianos."),
            ("Organización Feature-First (por módulos)", "Agrupa cada dominio en `lib/features/<modulo>/{data,domain,presentation}` con un `lib/core/` compartido. Escala óptimamente cuando múltiples desarrolladores trabajan en paralelo."),
            ("Convenciones de nombrado (Effective Dart)", "Archivos y carpetas en `lower_case_with_underscores.dart`, clases/enums en `UpperCamelCase`, variables/funciones en `lowerCamelCase` y miembros privados con prefijo `_`. Si una convención funcional exige prefijos numéricos (`01_*.dart`), documéntalo y gestiónalo explícitamente en el analizador."),
            ("Orden limpio de imports", "1) Imports de `dart:*`; 2) Imports de `package:flutter/*` y paquetes externos; 3) Imports internos del proyecto (`package:...` o relativos coherentes)."),
        ],
        "code_title": "Comparativa de árboles: Layer-First (actual) vs Feature-First",
        "code": """// Layer-First (ideal < 50 pantallas, usada en este proyecto):
// lib/
//   main.dart
//   config/     (app_theme.dart, app_scroll_behavior.dart)
//   models/     (lesson_model.dart, lesson_registry.dart)
//   providers/  (notebook_provider.dart)
//   ui/         (pages/, widgets/, delegates/)
//   lessons/    (01..29_*.dart)

// Feature-First (ideal equipos grandes / apps extensas):
// lib/
//   core/       (theme/, network/, error/)
//   features/
//     lessons/  (data/, domain/, presentation/)
//     search/   (data/, domain/, presentation/)""",
        "best_practices": [
            "Elimina siempre archivos huérfanos o no importados (código muerto) y basura del sistema operativo (`.DS_Store`) del repositorio.",
            "Separa `docs/` (versionado en Git) de `dist/` o `build/` (artefactos binarios excluidos en `.gitignore`).",
            "Configura `analysis_options.yaml` desde el día 1 para que todo el equipo respete las mismas reglas de estilo.",
        ],
        "summary": "Una buena estructura de carpetas refleja la arquitectura mental del proyecto: `layer-first` aporta simplicidad inmediata y `feature-first` escala en equipos grandes, siempre respaldada por convenciones claras y cero código muerto.",
        "questions": [
            ("¿Qué estilo de organización de carpetas utiliza esta aplicación (`config/`, `models/`, `providers/`, `ui/`)?", ["Feature-First puro", "Layer-First (por capas)", "Monolito en un solo archivo", "Microservicios"], 1, "Agrupa los archivos según su rol técnico en la aplicación."),
            ("Según Effective Dart, ¿cómo deben nombrarse habitualmente los archivos `.dart`?", ["UpperCamelCase.dart", "lower_case_with_underscores.dart", "kebab-case.dart", "MAYUSCULAS.dart"], 1, "La regla `file_names` recomienda `snake_case` (`lower_case_with_underscores`)."),
            ("¿Por qué conviene excluir `build/` y `dist/` en `.gitignore` y `analysis_options.yaml`?", ["Para que no compile", "Para evitar versionar binarios pesados y analizar archivos copiados/duplicados", "Porque Git prohíbe carpetas de 4 letras", "Para ocultar el código fuente"], 1, "Evita inflar el repositorio Git y elimina falsos positivos duplicados en `flutter analyze`."),
        ],
    },
    "28": {
        "objectives": [
            "Evaluar la calidad y salud de un paquete en `pub.dev` antes de adoptarlo (Pub Points, popularidad, Flutter Favorite, soporte de plataformas).",
            "Conocer los paquetes referentes por categoría: estado, red, persistencia, UI, serialización y utilidades.",
            "Detectar paquetes discontinuados y planificar migraciones seguras.",
        ],
        "concepts": [
            ("Criterios de evaluación en `pub.dev`", "Antes de ejecutar `flutter pub add`, revisa: **1)** plataformas soportadas (¿incluye Web y Windows?), **2)** última fecha de mantenimiento y compatibilidad con Dart 3 / null-safety, **3)** puntuación (*Pub Points*, sello *Verified Publisher* / *Flutter Favorite*) y **4)** dependencias nativas C++/Swift/Kotlin que arrastra."),
            ("Mapa del ecosistema esencial", "**Estado:** `provider`, `flutter_riverpod`, `flutter_bloc`. **Red:** `dio`, `http`. **Navegación:** `go_router`. **Persistencia:** `shared_preferences`, `flutter_secure_storage`, `drift`, `hive`. **Serialización:** `freezed`, `json_serializable`. **Testing:** `mocktail`, `bloc_test`."),
            ("Atención a paquetes discontinuados", "`flutter pub get` avisa cuando un paquete está marcado como discontinuado (por ejemplo, `flutter_markdown` sustituido oficialmente por `flutter_markdown_plus`). Registrar estos avisos permite planificar la migración ordenada en futuras versiones."),
            ("Auditoría de dependencias muertas", "Cada dependencia sin uso en `pubspec.yaml` añade riesgo de conflictos de versiones, mayor superficie de ataque y posibles plugins nativos pesados."),
        ],
        "code_title": "Comandos esenciales de gestión y auditoría de paquetes",
        "code": """# Añadir o retirar paquetes de forma segura
flutter pub add dio
flutter pub remove firebase_core

# Revisar versiones nuevas disponibles y paquetes discontinuados
flutter pub outdated

# Inspeccionar el árbol completo de dependencias transitivas
flutter pub deps --style=compact""",
        "best_practices": [
            "Comprueba siempre las etiquetas de plataforma (`ANDROID`, `IOS`, `WEB`, `WINDOWS`, `MACOS`, `LINUX`) en `pub.dev` antes de añadir un plugin.",
            "Prefiere paquetes en **Dart puro** cuando exista equivalencia funcional: funcionan automáticamente en las 6 plataformas sin configuración nativa.",
            "Ejecuta periódicamente `flutter pub outdated` para vigilar actualizaciones de seguridad y deprecaciones.",
        ],
        "summary": "El ecosistema `pub.dev` multiplica tu productividad, pero exige criterio: evalúa soporte multiplataforma, mantenimiento activo y coste de plugins nativos antes de incorporar cualquier librería.",
        "questions": [
            ("¿Qué comando muestra qué dependencias tienen versiones más recientes o están discontinuadas?", ["flutter doctor", "flutter pub outdated", "flutter analyze", "flutter clean"], 1, "`flutter pub outdated` compara versiones actuales, resolubles y más recientes."),
            ("¿Qué tipo de paquete en `pub.dev` garantiza compatibilidad inmediata en las 6 plataformas sin código C++/Swift/Kotlin?", ["Plugin nativo Android", "Paquete en Dart puro", "Solo paquetes FFI", "Extensiones de Gradle"], 1, "Los paquetes en Dart puro compilan directamente en Android, iOS, Web, Windows, macOS y Linux."),
            ("¿Qué paquete es el reemplazo oficial moderno señalado por `pub.dev` para el discontinuado `flutter_markdown`?", ["markdown_legacy", "flutter_markdown_plus", "html_viewer", "rich_text_only"], 1, "El propio `pub get` indica que `flutter_markdown` ha sido sustituido por `flutter_markdown_plus`."),
        ],
    },
    "29": {
        "objectives": [
            "Dominar el versionado semántico (`^`, rangos, versiones fijadas) en `pubspec.yaml` y el papel de `pubspec.lock`.",
            "Diferenciar `dependencies` (runtime) de `dev_dependencies` (análisis, testing, generadores).",
            "Resolver conflictos de versiones y mantener compilaciones reproducibles en equipo.",
        ],
        "concepts": [
            ("Sintaxis de restricciones en `pubspec.yaml`", "`^1.2.3` (sintaxis *caret*) equivale a `>=1.2.3 <2.0.0`, permitiendo mejoras y parches compatibles sin saltos *breaking*. Una versión fijada (`0.20.2`) bloquea exactamente esa versión cuando el SDK impone compatibilidad estricta (como `intl` con `flutter_localizations`)."),
            ("`pubspec.yaml` vs `pubspec.lock`", "`pubspec.yaml` declara rangos deseados; `pubspec.lock` registra las versiones exactas resueltas para garantizar que todos los desarrolladores y pipelines CI compilen con idéntico árbol de dependencias."),
            ("`dependencies` vs `dev_dependencies`", "Todo paquete que solo interviene en pruebas, linting o generación de código (`flutter_test`, `flutter_lints`, `mockito`, `build_runner`) debe ir en `dev_dependencies` para no engrosar el binario final."),
            ("Resolución limpia de caché y locks", "Ante cambios mayores de dependencias o plugins nativos de Windows, limpiar artefactos previos (`flutter clean` o limpiar `build/windows`) seguido de `flutter pub get` garantiza una regeneración íntegra de CMake y registrants."),
        ],
        "code_title": "Sección limpia y reproducible de pubspec.yaml",
        "code": """name: curso_web_flutter
version: 1.0.0+1

environment:
  sdk: '>=3.10.0 <4.0.0'

dependencies:
  flutter:
    sdk: flutter
  provider: ^6.1.1           # Compatible >=6.1.1 <7.0.0
  intl: 0.20.2               # Versión fijada compatible con flutter_localizations

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^4.0.0      # Solo análisis estático en desarrollo""",
        "best_practices": [
            "En aplicaciones finales (no librerías), conviene mantener coherencia de `pubspec.lock` en el entorno de compilación para builds reproducibles.",
            "Nunca pongas `flutter_lints`, `mockito` o generadores en `dependencies`; pertenecen a `dev_dependencies`.",
            "Usa `dependency_overrides` solo como solución temporal de emergencia y nunca de forma permanente sin documentar el motivo.",
        ],
        "summary": "Gestionar bien `pubspec.yaml` y `pubspec.lock` garantiza compilaciones reproducibles, binarios ligeros y cero sorpresas al actualizar el SDK de Flutter o compilar en otra máquina.",
        "questions": [
            ("¿Qué rango de versiones representa `provider: ^6.1.1` en `pubspec.yaml`?", ["Exactamente 6.1.1", ">=6.1.1 y <7.0.0", "Cualquier versión hasta 6.2.0", ">=6.0.0 y <=6.1.1"], 1, "El operador caret (`^`) permite actualizaciones minor/patch sin cambiar la versión mayor."),
            ("¿En qué sección de `pubspec.yaml` deben declararse `flutter_lints` y `mockito`?", ["dependencies", "dev_dependencies", "flutter.assets", "environment"], 1, "Las herramientas de test y linting pertenecen a `dev_dependencies` y no se empaquetan en producción."),
            ("¿Cuál es la función principal de `pubspec.lock`?", ["Cifrar contraseñas", "Registrar las versiones exactas resueltas para compilaciones reproducibles", "Guardar las traducciones .arb", "Configurar Inno Setup"], 1, "`pubspec.lock` congela el grafo exacto de dependencias resueltas."),
        ],
    },
    "30": {
        "objectives": [
            "Dominar el principio declarativo `UI = f(state)` y distinguir con criterio entre estado efímero (local) y estado de aplicación (compartido).",
            "Comparar de forma práctica las 7 técnicas principales de gestión de estado (`setState`, `InheritedWidget`, `Provider`, `GetX`, `Riverpod`, `Cubit` y `BLoC`) sobre un mismo caso de estudio.",
            "Elegir la arquitectura de estado adecuada según el tamaño del equipo, la complejidad de la app y las necesidades de testabilidad.",
            "Escribir pruebas unitarias deterministas siguiendo el patrón de las 3 'A' (`Arrange`, `Act`, `Assert`) con `flutter_test` y `bloc_test`.",
        ],
        "concepts": [
            ("Estado Efímero vs. Estado de Aplicación", "En Flutter la interfaz responde a `UI = f(state)`. El estado efímero pertenece a un único widget y se resuelve con `setState`; el estado de aplicación se comparte entre pantallas y exige mecanismos desacoplados con reactividad granular."),
            ("Técnicas Nativas: setState e InheritedWidget", "`setState` marca el widget actual para reconstrucción inmediata sin dependencias externas. `InheritedWidget` propaga datos hacia abajo en el árbol en tiempo O(1) mediante `dependOnInheritedWidgetOfExactType` y sirve de base interna a `Theme.of`, `MediaQuery.of` y `Provider`."),
            ("Ecosistema de Librerías: Provider, GetX, Riverpod, Cubit y BLoC", "`Provider` simplifica `InheritedWidget` con `ChangeNotifier`; `GetX` apuesta por sintaxis mínima (`.obs` + `Obx`) sin `BuildContext`; `Riverpod` aporta seguridad en compilación y `ProviderContainer`; `Cubit` emite estados mediante métodos; y `BLoC` modela flujos trazables `Evento -> Estado`."),
            ("Pruebas Unitarias y el Patrón de las 3 'A'", "Una prueba unitaria aísla la lógica de negocio sin levantar UI ni emuladores, estructurándose siempre en tres fases claras: **Arrange** (preparar instancias), **Act** (ejecutar acción o evento) y **Assert** (comprobar el resultado esperado con `expect`)."),
        ],
        "code_title": "Lógica desacoplada (Cubit) y prueba unitaria con las 3 'A' (bloc_test)",
        "code": """class ContadorCubit extends Cubit<int> {
  ContadorCubit() : super(0);
  void incrementar() => emit(state + 1);
  void reiniciar() => emit(0);
}

// Prueba unitaria siguiendo Arrange -> Act -> Assert
void main() {
  blocTest<ContadorCubit, int>(
    'emite [1, 2, 0] al incrementar dos veces y reiniciar',
    build: () => ContadorCubit(),          // ARRANGE
    act: (cubit) => cubit                  // ACT
      ..incrementar()
      ..incrementar()
      ..reiniciar(),
    expect: () => const [1, 2, 0],         // ASSERT
  );
}""",
        "best_practices": [
            "Evita sobreingenierizar estados locales simples (como un toggle o pestaña interna): usa `setState` o `ValueNotifier`.",
            "En `GetX`, libera siempre los controladores con `Get.delete<T>(tag: ...)` en `dispose()` para impedir fugas de memoria y contaminación entre pruebas.",
            "Aísla la lógica de negocio fuera de `build()` para poder probarla en milisegundos con `ProviderContainer`, `ChangeNotifier` o `bloc_test`.",
            "Usa selectores granulares (`Consumer`, `context.select`, `ref.watch(provider.select(...))`) para evitar reconstrucciones masivas del árbol.",
        ],
        "summary": "No existe una única técnica universal: combina `setState` para estado local con `Provider`, `Riverpod`, `GetX`, `Cubit` o `BLoC` para estado compartido, y respalda siempre tu lógica con pruebas unitarias basadas en Arrange, Act y Assert.",
        "questions": [
            ("¿Cuál de las siguientes técnicas es la pieza nativa de Flutter sobre la que se construye `Provider`?", ["GetX", "InheritedWidget", "bloc_test", "StateProvider"], 1, "`Provider` envuelve `InheritedWidget` para propagar datos de forma eficiente y con menos boilerplate."),
            ("¿Qué técnica gestiona el estado mediante variables observables `.obs` y el widget `Obx` sin depender de `BuildContext`?", ["Riverpod", "BLoC", "GetX", "InheritedWidget"], 2, "GetX utiliza tipos reactivos `.obs` y `Obx(() => ...)` sin requerir `BuildContext`."),
            ("¿Cuál es la diferencia principal entre `Cubit` y `BLoC` dentro del paquete `flutter_bloc`?", ["Cubit no usa Streams", "Cubit invoca métodos directamente para emitir estados, mientras que BLoC recibe clases de Eventos", "BLoC solo funciona en Android", "Cubit reemplaza a MaterialApp"], 1, "Cubit simplifica el patrón eliminando las clases de eventos y exponiendo funciones que llaman a `emit()`."),
            ("En el patrón de las 3 'A' para pruebas unitarias, ¿qué representan sus siglas?", ["Async, Await, Apply", "Arrange, Act, Assert", "Analyze, Audit, Archive", "Build, Bind, Benchmark"], 1, "Las 3 'A' estructuran toda prueba en Arrange (preparar), Act (ejecutar) y Assert (verificar con `expect`)."),
        ],
    },
}
