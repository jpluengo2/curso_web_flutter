# Anexo: Gestión de Estados y Testing

> **Guía Maestra Comparativa:** Este anexo consolida en un único cuaderno de referencia desde el concepto fundamental de estado en Flutter hasta las **7 técnicas más utilizadas en la industria** implementadas sobre el mismo problema práctico (un contador reactivo) y su validación mediante **pruebas unitarias (Unit Testing)** con el patrón de las **3 "A"**.

---

## 📚 Tabla de Contenidos
1. [Conceptos Fundamentales](#1-conceptos-fundamentales)
2. [Catálogo de Técnicas (Las 7 Maravillas)](#2-catálogo-de-técnicas-las-7-maravillas)
3. [Análisis Profundo y Código Comparado](#3-análisis-profundo-y-código-comparado)
   - [A. Técnicas Nativas y Básicas (`setState` e `InheritedWidget`)](#a-técnicas-nativas-y-básicas)
   - [B. Librerías de Terceros (`Provider`, `GetX` y `Riverpod`)](#b-librerías-de-terceros-estándares-de-la-industria)
   - [C. Patrones Basados en Flujos y Eventos (`Cubit` y `BLoC`)](#c-patrones-basados-en-eventos-arquitectura-limpia)
4. [Cuadro Comparativo Final](#4-cuadro-comparativo-final)
5. [Guía Rápida: ¿Qué Técnica Elegir?](#5-guía-rápida-qué-técnica-elegir)
6. [Pruebas Unitarias (Unit Testing) — Las 3 "A"](#6-pruebas-unitarias-unit-testing)
7. [Buenas Prácticas y Errores Frecuentes](#7-buenas-prácticas-y-errores-frecuentes)

---

## 1. Conceptos Fundamentales

El **Estado** es cualquier información que puede cambiar durante la vida de la aplicación y que afecta directa o indirectamente a la interfaz de usuario (UI): un contador, la pestaña seleccionada, la sesión del usuario, el carrito de compras, el tema claro/oscuro o el resultado de una petición HTTP.

Flutter es un framework **declarativo**, lo que significa que la interfaz de usuario no se muta manualmente paso a paso, sino que es una función directa del estado actual:

```text
UI = f(state)

┌────────────────────────────────────────────────────────────┐
│            FLUJO UNIDIRECCIONAL DE DATOS (UDF)             │
├────────────────────────────────────────────────────────────┤
│                                                            │
│   [ Interacción del Usuario ]  (Tap, texto, scroll, API)   │
│                │                                           │
│                ▼                                           │
│   [ Acción / Evento / Método ] (incrementar(), Evento...)  │
│                │                                           │
│                ▼                                           │
│   [ Gestor de Estado ]         (actualiza el dato)         │
│                │                                           │
│                ▼                                           │
│   [ Notificación Reactiva ]    (notify, emit, .obs, ref)   │
│                │                                           │
│                ▼                                           │
│   [ Reconstrucción de UI ]     (build() solo donde aplica) │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

### Clasificación del Estado

Según el alcance y la duración de los datos, distinguimos dos grandes familias:

* **Estado Efímero (Local):** Aquel que reside en un único widget y que el resto de la aplicación no necesita conocer (por ejemplo, la página actual de un `PageView`, el progreso de una animación, el color temporal de un botón o el texto de un campo de formulario). Se gestiona de forma ideal con `setState` o `ValueNotifier`.
* **Estado de Aplicación (Compartido):** Datos que deben leerse o modificarse desde múltiples pantallas o widgets lejanos en el árbol (por ejemplo, carrito de compras, usuario autenticado, preferencias de idioma o caché de productos). Requiere soluciones compartidas como `InheritedWidget`, `Provider`, `GetX`, `Riverpod`, `Cubit` o `BLoC`.

```text
¿Quién necesita leer o modificar este dato?
  ├── Solo un widget aislado ──────────────────────► Estado Efímero (setState)
  └── Varios widgets / múltiples pantallas ────────► Estado de Aplicación
        ├── Sin dependencias externas ─────────────► InheritedWidget / ValueNotifier
        ├── Estándar sencillo y oficial ───────────► Provider
        ├── Sintaxis mínima sin BuildContext ──────► GetX
        ├── Máxima seguridad en compilación ───────► Riverpod
        └── Flujos predecibles y arquitectura ─────► Cubit / BLoC
```

### Reactividad

La **reactividad** es la capacidad de la interfaz de redibujarse automáticamente cuando cambian los datos que observa. Una buena arquitectura de gestión de estado logra que la reactividad sea **granular**: solo se reconstruyen los widgets que dependen del valor modificado, evitando repintar toda la pantalla.

---

## 2. Catálogo de Técnicas (Las 7 Maravillas)

A continuación se resumen las **7 técnicas implementadas en el Laboratorio 30** sobre el mismo caso de estudio (un contador interactivo) para poder contrastar su sintaxis, estructura y rendimiento en igualdad de condiciones:

1. **`setState`:** La forma nativa y más sencilla. Ideal para lógica estrictamente local.
2. **`InheritedWidget`:** La pieza fundamental de Flutter para propagar datos de padres a hijos a través del árbol sin pasar parámetros manualmente por todos los constructores (*prop drilling*).
3. **`Provider`:** El estándar clásico recomendado por Google. Envuelve `InheritedWidget` y `ChangeNotifier` para hacerlo sencillo, limpio y potente.
4. **`GetX`:** Solución "todo en uno" que destaca por su sintaxis mínima basada en variables observables (`.obs` + `Obx`) y por no depender del `BuildContext`.
5. **`Riverpod`:** La evolución moderna de Provider. Elimina la dependencia del árbol de widgets para declarar proveedores, detecta errores en tiempo de compilación y facilita el testing aislado.
6. **`Cubit`:** Parte de la librería `flutter_bloc`. Elimina la verbosidad de las clases de eventos, exponiendo métodos directos que emiten nuevos estados mediante `emit()`.
7. **`BLoC` (Business Logic Component):** El patrón más robusto y trazable. Recibe **Eventos** de entrada y emite **Estados** de salida mediante flujos (`Streams`), separando completamente la lógica de negocio de la vista.

---

## 3. Análisis Profundo y Código Comparado

### A. Técnicas Nativas y Básicas

#### 1. `setState`
* **Características:** Es el mecanismo integrado en todo `StatefulWidget`. Al invocar `setState(() { ... })`, marcamos el elemento como *dirty* para que Flutter ejecute de nuevo `build()` en el siguiente frame.
* **Pros:** Sin dependencias externas, curva de aprendizaje nula y latencia mínima en widgets pequeños.
* **Contras:** Si el widget es muy grande, redibuja todo su subárbol afectando al rendimiento. No sirve para compartir estado entre pantallas sin elevar callbacks manualmente.
* **Cuándo usar:** Widgets aislados, toggles locales, animaciones simples o formularios autocontenidos.

```dart
class ContadorSetState extends StatefulWidget {
  const ContadorSetState({super.key});

  @override
  State<ContadorSetState> createState() => _ContadorSetStateState();
}

class _ContadorSetStateState extends State<ContadorSetState> {
  int _contador = 0;

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Text('Contador: $_contador'),
        FilledButton(
          onPressed: () => setState(() => _contador++),
          child: const Text('+1'),
        ),
      ],
    );
  }
}
```

#### 2. `InheritedWidget`
* **Características:** Widget especial de bajo nivel que propaga datos inmutables hacia abajo en el árbol con complejidad $O(1)$ mediante `context.dependOnInheritedWidgetOfExactType<T>()`. Es la base interna sobre la que funciona `Theme.of(context)`, `MediaQuery.of(context)` y la propia librería `Provider`.
* **Pros:** 100% nativo de Flutter, muy eficiente en lectura y suscribe automáticamente solo a los descendientes que invocan `of(context)`.
* **Contras:** Exige código repetitivo (*boilerplate*) y necesita combinarse con un `StatefulWidget` envolvente para poder mutar y propagar nuevos valores.
* **Cuándo usar:** Configuraciones globales (temas, idiomas, dependencias ligeras) cuando no quieres añadir librerías de terceros o deseas entender cómo funciona Flutter por dentro.

```dart
class ContadorInherited extends InheritedWidget {
  final int contador;
  final VoidCallback incrementar;

  const ContadorInherited({
    super.key,
    required this.contador,
    required this.incrementar,
    required super.child,
  });

  static ContadorInherited? of(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<ContadorInherited>();

  @override
  bool updateShouldNotify(ContadorInherited oldWidget) =>
      oldWidget.contador != contador;
}
```

---

### B. Librerías de Terceros (Estándares de la Industria)

#### 3. `Provider`
* **Características:** Envoltorio idiomático sobre `InheritedWidget` + `ChangeNotifier`. La lógica vive en una clase que extiende `ChangeNotifier` y llama a `notifyListeners()` cuando cambia el estado; la UI escucha mediante `Consumer`, `context.watch` o `context.select`.
* **Pros:** Recomendado oficialmente por el equipo de Flutter, fácil de aprender, integración natural con el ciclo de vida de los widgets y excelente para la mayoría de los proyectos.
* **Contras:** Depende fuertemente del `BuildContext` (lanzar un `ProviderNotFoundException` en runtime es el error más común si el contexto no está por debajo del provider).
* **Cuándo usar:** Aplicaciones de tamaño pequeño, mediano y grande con equipos que buscan simplicidad y estabilidad.

```dart
class ContadorProvider extends ChangeNotifier {
  int valor = 0;

  void incrementar() {
    valor++;
    notifyListeners();
  }
}

// Consumo granular en la UI:
ChangeNotifierProvider(
  create: (_) => ContadorProvider(),
  child: Consumer<ContadorProvider>(
    builder: (_, contador, __) => Text('Contador: ${contador.valor}'),
  ),
);
```

#### 4. `GetX`
* **Características:** Microframework "todo en uno" que cubre gestión de estado reactiva, inyección de dependencias (`Get.put` / `Get.find`) y navegación. Su reactividad usa tipos observables (`.obs`) consumidos con el widget `Obx(() => ...)`.
* **Pros:** Sintaxis extremadamente concisa y rápida de escribir; no requiere `BuildContext` para leer controladores ni actualizar estado.
* **Contras:** Se aparta de varios patrones idiomáticos de Flutter; si no se limpian los controladores con `Get.delete` o `tag` adecuados, el estado global puede quedar retenido en memoria y dificultar el aislamiento en tests.
* **Cuándo usar:** Desarrollo rápido de prototipos (MVP) y proyectos donde la velocidad de codificación es prioritaria.

```dart
class ContadorController extends GetxController {
  final RxInt contador = 0.obs;
  void incrementar() => contador.value++;
}

// En la UI (con limpieza en dispose usando tag único):
Obx(() => Text('Contador: ${controller.contador.value}'));
```

#### 5. `Riverpod`
* **Características:** Rediseño completo de Provider creado por el mismo autor (Remi Rousselet). Los *providers* se declaran fuera del árbol de widgets como constantes globales seguras, pero su estado real vive dentro de un `ProviderScope`, eliminando el `ProviderNotFoundException` en tiempo de ejecución.
* **Pros:** Altamente seguro en compilación, sin dependencia estricta de `BuildContext`, fácil de testear mediante `ProviderContainer`, soporte sobresaliente para asincronía (`AsyncValue`) y múltiples instancias independientes.
* **Contras:** Curva de aprendizaje ligeramente superior a Provider debido a la variedad de tipos de providers (`Provider`, `StateProvider`, `NotifierProvider`, `AsyncNotifierProvider`).
* **Cuándo usar:** Proyectos modernos medianos o grandes que buscan máxima seguridad de tipos, escalabilidad y testabilidad.

```dart
final contadorRiverpodProvider = StateProvider<int>((ref) => 0);

class PantallaRiverpod extends ConsumerWidget {
  const PantallaRiverpod({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final cuenta = ref.watch(contadorRiverpodProvider);
    return FilledButton(
      onPressed: () => ref.read(contadorRiverpodProvider.notifier).state++,
      child: Text('Contador: $cuenta'),
    );
  }
}
```

---

### C. Patrones Basados en Eventos (Arquitectura Limpia)

#### 6. `Cubit`
* **Características:** Subconjunto simplificado dentro del paquete `flutter_bloc`. En lugar de definir clases de eventos, expone métodos normales (`incrementar()`, `reiniciar()`) que emiten nuevos estados con `emit(nuevoEstado)`.
* **Pros:** Mucho menos código repetitivo que BLoC completo, mantiene la separación estricta entre lógica y UI, y es extremadamente sencillo de probar con `bloc_test`.
* **Contras:** Al no existir objetos de evento, no ofrece trazabilidad automática de eventos ni transformadores de concurrencia avanzados (`debounce`, `droppable`, `restartable`).
* **Cuándo usar:** La mayoría de funcionalidades de apps profesionales donde se desea arquitectura limpia sin la verbosidad extra de los eventos.

```dart
class ContadorCubit extends Cubit<int> {
  ContadorCubit() : super(0);

  void incrementar() => emit(state + 1);
  void reiniciar() => emit(0);
}
```

#### 7. `BLoC` (Business Logic Component)
* **Características:** Separa de forma absoluta la **Lógica de Negocio** de la UI mediante un contrato estricto **Evento → BLoC → Estado**. La UI nunca llama a lógica directamente: solo despacha eventos (`context.read<ContadorBloc>().add(EventoIncrementar())`) y reacciona a los estados emitidos por `BlocBuilder`.
* **Pros:** Predictibilidad total, auditoría completa de cada transición (`onTransition`), ideal para equipos grandes, apps empresariales y flujos asíncronos complejos con control de concurrencia.
* **Contras:** Mayor cantidad de código inicial (*boilerplate* de eventos y estados), lo cual puede resultar excesivo en pantallas muy simples.
* **Cuándo usar:** Aplicaciones empresariales, flujos críticos (pagos, autenticación compleja, sincronización offline) y equipos multidisciplinares donde la estabilidad y las pruebas automatizadas son prioridad absoluta.

```dart
abstract class ContadorEvento {}
class EventoIncrementar extends ContadorEvento {}
class EventoReiniciar extends ContadorEvento {}

class ContadorBloc extends Bloc<ContadorEvento, int> {
  ContadorBloc() : super(0) {
    on<EventoIncrementar>((event, emit) => emit(state + 1));
    on<EventoReiniciar>((event, emit) => emit(0));
  }
}
```

---

## 4. Cuadro Comparativo Final

| Técnica | Dificultad | Boilerplate | Escalabilidad | Reactividad | Depende de `BuildContext` | Facilidad de Testing |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`setState`** | 🟢 Baja | 🟢 Mínimo | 🔴 Baja | Manual (`setState`) | Sí (interno al `State`) | 🟡 Requiere Widget Test |
| **`InheritedWidget`** | 🟡 Media | 🔴 Alto | 🟡 Media | `updateShouldNotify` | Sí (`of(context)`) | 🟡 Requiere árbol de widgets |
| **`Provider`** | 🟢/🟡 Baja-Media | 🟢 Bajo | 🟢 Alta | `ChangeNotifier` | Sí (`context.watch/read`) | 🟢 Alta (Unit Test puro) |
| **`GetX`** | 🟢 Baja | 🟢 Muy bajo | 🟡 Media | Observables (`.obs` / `Obx`) | No | 🟡 Media (requiere limpiar `Get.reset`) |
| **`Riverpod`** | 🟡 Media | 🟢 Bajo | 🟢 Muy Alta | `ProviderScope` + `WidgetRef` | No (aislado en `ref`) | 🟢 Muy Alta (`ProviderContainer`) |
| **`Cubit`** | 🟡 Media | 🟢 Bajo | 🟢 Muy Alta | Streams (`emit`) | Solo para provisión (`BlocProvider`) | 🟢 Muy Alta (`bloc_test`) |
| **`BLoC`** | 🔴 Alta | 🔴 Alto | 🟢 Extrema | Streams + Eventos (`add`/`emit`) | Solo para provisión (`BlocProvider`) | 🟢 Extrema (`bloc_test`) |

---

## 5. Guía Rápida: ¿Qué Técnica Elegir?

* **Estado de un solo widget** (checkbox, hover, pestaña, animación): usa siempre **`setState`** (o `ValueNotifier`). No sobreingenierices con BLoC o Riverpod un interruptor local.
* **Prototipo rápido / MVP individual**: **`Provider`** o **`GetX`** permiten avanzar en minutos con muy poco código.
* **Aplicación moderna escalable en producción**: **`Riverpod`** o **`Cubit`** ofrecen el mejor equilibrio entre simplicidad, seguridad y testabilidad.
* **Aplicación corporativa compleja y equipo numeroso**: **`BLoC`** (combinado con `Cubit` en módulos sencillos) garantiza un contrato uniforme, auditable y muy fácil de mantener a largo plazo.

---

## 6. Pruebas Unitarias (Unit Testing)

Las **pruebas unitarias** (*Unit Tests*) son código escrito para verificar automáticamente que otro código —concretamente nuestra lógica de negocio— funciona como se espera de forma **aislada**, rápida y repetible, sin necesidad de levantar un emulador ni dibujar la interfaz.

```text
           /\
          /  \      Integration Tests (lentos, app completa)
         /────\
        /      \    Widget Tests (medios, verifican UI e interacciones)
       /────────\
      /          \  Unit Tests (milisegundos, verifican lógica pura)
     /────────────\
```

### Estructura de una Prueba: Las 3 "A"

Toda prueba unitaria clara y mantenible sigue tres fases bien diferenciadas:

1. **`Arrange` (Preparar):** Creamos las instancias, datos iniciales o *mocks* necesarios (por ejemplo, instanciar `ContadorProvider`, `ContadorCubit` o `ProviderContainer`).
2. **`Act` (Actuar):** Ejecutamos la operación o evento bajo prueba (por ejemplo, `provider.incrementar()` o `bloc.add(EventoIncrementar())`).
3. **`Assert` (Verificar):** Comprobamos mediante `expect(valorActual, valorEsperado)` que el estado resultante coincide exactamente con el contrato esperado.

### Ejemplo 1: Prueba Unitaria Clásica con `flutter_test` (Provider / Riverpod / GetX)

```dart
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('ContadorProvider incrementa de 0 a 1 y notifica listeners', () {
    // 1. ARRANGE (Preparar)
    final contador = ContadorProvider();
    var notificaciones = 0;
    contador.addListener(() => notificaciones++);

    // 2. ACT (Actuar)
    contador.incrementar();

    // 3. ASSERT (Verificar)
    expect(contador.valor, 1);
    expect(notificaciones, 1);
  });

  test('Riverpod StateProvider incrementa de forma aislada sin UI', () {
    // 1. ARRANGE
    final container = ProviderContainer();
    addTearDown(container.dispose);

    // 2. ACT
    container.read(contadorRiverpodProvider.notifier).state++;

    // 3. ASSERT
    expect(container.read(contadorRiverpodProvider), 1);
  });
}
```

### Ejemplo 2: Prueba Unitaria de Flujos con `bloc_test` (Cubit y BLoC)

```dart
import 'package:bloc_test/bloc_test.dart';

void main() {
  blocTest<ContadorBloc, int>(
    'emite [1, 2, 0] al despachar dos incrementos y un reinicio',
    // ARRANGE
    build: () => ContadorBloc(),
    // ACT
    act: (bloc) => bloc
      ..add(EventoIncrementar())
      ..add(EventoIncrementar())
      ..add(EventoReiniciar()),
    // ASSERT
    expect: () => const [1, 2, 0],
  );
}
```

---

## 7. Buenas Prácticas y Errores Frecuentes

* **No mezcles lógica de negocio dentro de `build()`:** Si mantienes el estado fuera del widget (`ChangeNotifier`, `Cubit`, `Bloc`, `Notifier`), podrás probarlo con pruebas unitarias en milisegundos.
* **Libera siempre los recursos:** Llama a `dispose()` / `close()` en `ChangeNotifier`, `Cubit`, `Bloc`, `ProviderContainer` y `Get.delete<T>(tag: ...)` en GetX para evitar fugas de memoria y contaminación entre pruebas.
* **Reconstruye solo lo necesario:** Con `Provider` prefiere `Consumer` o `context.select` en lugar de `context.watch` en la raíz de una pantalla extensa; en `Riverpod` usa `.select(...)`.
* **Pruebas deterministas e independientes:** Cada `test()` debe crear su propio estado inicial (evita variables globales compartidas entre pruebas). Usa `setUp()` y `tearDown()` / `addTearDown()` para garantizar aislamiento total.
* **Comprueba ambos modos visuales y el Laboratorio 30 en vivo:** En el panel lateral de laboratorio puedes interactuar con las **7 técnicas reales**, reiniciar cada contador de forma independiente y lanzar el **Runner Visual de Unit Testing (3 A)**, además de inspeccionar el código completo pulsando `</>`.

---

*Documento de referencia integrado en el Curso de Programación en Flutter (`v1.1.0`) — Anexo: Gestión de Estados y Testing.*
