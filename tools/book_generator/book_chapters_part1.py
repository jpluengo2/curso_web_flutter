# -*- coding: utf-8 -*-
"""
Contenido pedagógico estructurado para el Manual de Estudio:
"Curso de Programación en Flutter" (Módulos I al IV, Capítulos 01 al 15).
"""

MODULES = [
    {
        "num": "I",
        "title": "Fundamentos y Widgets Esenciales",
        "subtitle": "Construcción declarativa de interfaces, ciclo de vida, builders reactivos y listas desplazables.",
        "lessons": ["01", "02", "03", "04"],
    },
    {
        "num": "II",
        "title": "Navegación, Formularios y Diseño Visual",
        "subtitle": "Rutas, estructura Scaffold, validación de formularios, temas Material 3 y diseño responsive.",
        "lessons": ["05", "06", "07", "08", "09"],
    },
    {
        "num": "III",
        "title": "Interacción, Animaciones y Gestión de Estado",
        "subtitle": "Animaciones implícitas y explícitas, gestos táctiles/ratón, Provider, BLoC y Riverpod.",
        "lessons": ["10", "11", "12", "20"],
    },
    {
        "num": "IV",
        "title": "Persistencia, APIs REST y Servicios en la Nube",
        "subtitle": "Almacenamiento local y cifrado, clientes HTTP/Dio y arquitectura con Firebase.",
        "lessons": ["13", "14", "15"],
    },
    {
        "num": "V",
        "title": "Calidad, Resiliencia, Widgets Avanzados y Rendimiento",
        "subtitle": "Pruebas automatizadas, manejo robusto de errores, Slivers y optimización de FPS y memoria.",
        "lessons": ["16", "17", "18", "19"],
    },
    {
        "num": "VI",
        "title": "Internacionalización, Arquitectura, Hardware y Publicación",
        "subtitle": "i18n/l10n, Clean Architecture, acceso a dispositivos, monetización, Web/Desktop y branding.",
        "lessons": ["21", "22", "23", "24", "25", "26"],
    },
    {
        "num": "VII",
        "title": "Organización de Proyectos y Ecosistema pub.dev",
        "subtitle": "Estructura profesional de carpetas y catálogo de paquetes esenciales del ecosistema Flutter.",
        "lessons": ["27", "28", "29"],
    },
    {
        "num": "VIII",
        "title": "Anexo: Gestión de Estados Comparada y Testing",
        "subtitle": "Comparativa práctica de las 7 técnicas de gestión de estado en Flutter y validación automatizada mediante pruebas unitarias (patrón 3 A).",
        "lessons": ["30"],
    },
]

CHAPTERS_PART1 = {
    "01": {
        "objectives": [
            "Comprender el paradigma declarativo de Flutter: la interfaz como función del estado (UI = f(estado)).",
            "Distinguir entre StatelessWidget (inmutable) y StatefulWidget (con estado mutable).",
            "Dominar los widgets fundamentales de texto, botones, imágenes y layout (Row, Column, Stack, Container).",
            "Combinar composición y constantes (const) para construir una mini aplicación funcional.",
        ],
        "concepts": [
            ("Todo es un Widget", "En Flutter cada elemento visual y estructural —textos, botones, márgenes, alineaciones e incluso la aplicación entera (MaterialApp)— es un widget inmutable que describe qué debe dibujarse en pantalla."),
            ("Árbol de Widgets y Composición", "En lugar de herencia profunda, Flutter fomenta la composición: widgets pequeños con una única responsabilidad se anidan formando un árbol declarativo (MaterialApp → Scaffold → Column → Text/ElevatedButton)."),
            ("Widgets de Texto y Botones", "Text con TextStyle controla tipografía y desbordamiento (overflow); ElevatedButton, FilledButton, OutlinedButton, TextButton e IconButton cubren las jerarquías de acción de Material 3."),
            ("Layout y Contenedores", "Container agrupa padding, margin y BoxDecoration (bordes, sombras, degradados). Row y Column organizan hijos en ejes principal (MainAxisAlignment) y cruzado (CrossAxisAlignment); Expanded y Flexible reparten el espacio restante."),
        ],
        "code_title": "Composición declarativa con Container, Column y StatefulWidget",
        "code": """class CounterCard extends StatefulWidget {
  const CounterCard({super.key});
  @override
  State<CounterCard> createState() => _CounterCardState();
}

class _CounterCardState extends State<CounterCard> {
  int _count = 0;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: Theme.of(context).colorScheme.primary),
      ),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Text('Contador: $_count', style: Theme.of(context).textTheme.titleMedium),
          ElevatedButton(
            onPressed: () => setState(() => _count++),
            child: const Text('+1'),
          ),
        ],
      ),
    );
  }
}""",
        "best_practices": [
            "Usa constructores `const` siempre que los parámetros sean conocidos en tiempo de compilación para evitar reconstrucciones innecesarias.",
            "Añade siempre `errorBuilder` en `Image.network` para degradar elegantemente si no hay conexión.",
            "Libera siempre los `TextEditingController` dentro de `dispose()` en widgets con formularios o entradas de texto.",
        ],
        "summary": "Flutter construye interfaces componiendo widgets inmutables. Domina primero `Scaffold`, `Column`, `Row`, `Container`, `Expanded` y la diferencia entre `StatelessWidget` y `StatefulWidget`.",
        "questions": [
            ("¿Qué método dispara una reconstrucción de la interfaz dentro de un StatefulWidget?", ["initState()", "setState()", "dispose()", "createState()"], 1, "`setState()` marca el Element como sucio y programa una nueva llamada a `build()`."),
            ("En una `Column`, ¿qué propiedad controla la alineación vertical de sus hijos?", ["crossAxisAlignment", "mainAxisAlignment", "textBaseline", "verticalDirection"], 1, "El eje principal (`mainAxis`) de una `Column` es el eje vertical."),
            ("¿Por qué conviene declarar widgets con `const` cuando es posible?", ["Permite mutar sus campos", "Habilita el cacheo de instancias y reduce rebuilds", "Es obligatorio para compilar en Windows", "Evita usar Scaffold"], 1, "Los widgets `const` se canonicalizan en compilación y Flutter omite reconstruir su subárbol."),
        ],
    },
    "02": {
        "objectives": [
            "Interiorizar el ciclo de vida completo de un StatefulWidget desde su creación hasta su destrucción.",
            "Saber exactamente qué operaciones pertenecen a `initState`, `didChangeDependencies`, `didUpdateWidget` y `dispose`.",
            "Evitar fugas de memoria y llamadas a `setState()` sobre widgets desmontados.",
        ],
        "concepts": [
            ("StatelessWidget", "No guarda estado interno mutable. Solo se reconstruye cuando cambian los parámetros que recibe del padre o cuando cambia un `InheritedWidget` del que depende."),
            ("Ciclo de vida de StatefulWidget", "Secuencia estándar: `createState()` → `initState()` (una sola vez) → `didChangeDependencies()` → `build()` (múltiples veces) → `didUpdateWidget()` (si el padre pasa nuevas props) → `deactivate()` → `dispose()` (una sola vez)."),
            ("Regla de oro de `mounted`", "Tras cualquier operación asíncrona (`await`), el usuario pudo navegar fuera de la pantalla. Comprobar `if (!mounted) return;` antes de llamar a `setState()` o usar `context` evita excepciones en tiempo de ejecución."),
            ("Limpieza en `dispose()`", "Todo `Controller`, `FocusNode`, `Timer` o `StreamSubscription` creado en el estado debe cancelarse/liberarse en `dispose()` antes de `super.dispose()`."),
        ],
        "code_title": "Ciclo de vida seguro con inicialización y liberación de recursos",
        "code": """class LifecycleSafeWidget extends StatefulWidget {
  final String title;
  const LifecycleSafeWidget({super.key, required this.title});

  @override
  State<LifecycleSafeWidget> createState() => _LifecycleSafeWidgetState();
}

class _LifecycleSafeWidgetState extends State<LifecycleSafeWidget> {
  late final TextEditingController _controller;

  @override
  void initState() {
    super.initState();
    _controller = TextEditingController(text: widget.title);
  }

  @override
  void didUpdateWidget(covariant LifecycleSafeWidget oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.title != widget.title) {
      _controller.text = widget.title;
    }
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => TextField(controller: _controller);
}""",
        "best_practices": [
            "Nunca llames a `Theme.of(context)` ni `MediaQuery.of(context)` dentro de `initState()`; usa `didChangeDependencies()` o `build()`.",
            "Mantén `build()` puro y rápido: no lances peticiones HTTP ni abras bases de datos dentro de `build()`.",
            "Prefiere `StatelessWidget` por defecto y promociona a `StatefulWidget` solo cuando exista estado local mutable o controladores.",
        ],
        "summary": "Comprender el ciclo de vida garantiza apps estables sin fugas de memoria: inicializa en `initState`, reacciona a props en `didUpdateWidget`, verifica `mounted` tras `await` y libera siempre en `dispose`.",
        "questions": [
            ("¿Cuántas veces se ejecuta `initState()` durante la vida de un objeto `State`?", ["En cada `setState()`", "Exactamente una vez al insertarse en el árbol", "Cada vez que cambia el tamaño de ventana", "Nunca en Desktop"], 1, "`initState()` solo se invoca una única vez al crearse el estado."),
            ("¿Dónde debes liberar un `TextEditingController` o cancelar un `Timer`?", ["En `build()`", "En `deactivate()`", "En `dispose()`", "En `createState()`"], 2, "`dispose()` es el punto definitivo de limpieza antes de destruir el estado."),
            ("¿Para qué sirve comprobar `if (!mounted) return;` después de un `await`?", ["Para acelerar el compilador", "Para evitar llamar a `setState()` si el widget ya salió del árbol", "Para reiniciar `initState()`", "Para activar el modo oscuro"], 1, "Evita el error clásico `setState() called after dispose()`."),
        ],
    },
    "03": {
        "objectives": [
            "Resolver problemas de `BuildContext` mediante el widget `Builder`.",
            "Construir UI reactiva para datos asíncronos únicos (`FutureBuilder`) y flujos continuos (`StreamBuilder`).",
            "Optimizar reconstrucciones locales con `ValueListenableBuilder` y `Consumer`.",
        ],
        "concepts": [
            ("Builder Widget", "Introduce un nuevo `BuildContext` descendiente inmediato en el árbol. Es útil para acceder a un `Scaffold`, `Theme` o `Provider` creado en el mismo método `build()`."),
            ("FutureBuilder<T>", "Escucha un `Future<T>` y entrega un `AsyncSnapshot<T>` con `connectionState` (`none`, `waiting`, `done`), `hasData` y `hasError`. Fundamental: guardar el `Future` en `initState`, no crearlo inline en `build()`."),
            ("StreamBuilder<T>", "Se suscribe a un `Stream<T>` y reconstruye únicamente su subárbol cada vez que llega un evento (`ConnectionState.active`), ideal para chats, sensores, temporizadores o Firestore."),
            ("ValueListenableBuilder<T>", "Escucha un `ValueNotifier<T>` sin necesitar `setState()` en el widget padre, limitando el rebuild al fragmento exacto que cambia."),
        ],
        "code_title": "FutureBuilder y ValueListenableBuilder sin rebuilds superfluos",
        "code": """class AsyncDemo extends StatefulWidget {
  const AsyncDemo({super.key});
  @override
  State<AsyncDemo> createState() => _AsyncDemoState();
}

class _AsyncDemoState extends State<AsyncDemo> {
  late final Future<String> _dataFuture;
  final ValueNotifier<int> _likes = ValueNotifier<int>(0);

  @override
  void initState() {
    super.initState();
    _dataFuture = Future.delayed(const Duration(seconds: 1), () => 'Datos listos');
  }

  @override
  void dispose() {
    _likes.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        FutureBuilder<String>(
          future: _dataFuture,
          builder: (context, snapshot) {
            if (snapshot.connectionState == ConnectionState.waiting) {
              return const CircularProgressIndicator();
            }
            if (snapshot.hasError) return Text('Error: ${snapshot.error}');
            return Text(snapshot.data ?? '');
          },
        ),
        ValueListenableBuilder<int>(
          valueListenable: _likes,
          builder: (_, count, __) => ElevatedButton(
            onPressed: () => _likes.value++,
            child: Text('Me gusta: $count'),
          ),
        ),
      ],
    );
  }
}""",
        "best_practices": [
            "Cachea siempre el `Future` o `Stream` en una variable de estado (`initState`); crearlo dentro de `build()` relanza la operación en cada rebuild.",
            "Cierra siempre tus `StreamController` y `ValueNotifier` en `dispose()`.",
            "Usa el parámetro `child` de `ValueListenableBuilder` para subárboles estáticos que no dependen del valor.",
        ],
        "summary": "Los builders desacoplan la obtención de datos del árbol visual: `FutureBuilder` para operaciones únicas, `StreamBuilder` para flujos en tiempo real y `ValueListenableBuilder` para micro-actualizaciones eficientes.",
        "questions": [
            ("¿Qué error común ocurre si pasas `future: fetchData()` directamente en `build()` a un `FutureBuilder`?", ["Error de compilación", "La petición se repite en cada reconstrucción del padre", "El Future nunca se ejecuta", "No funciona en Web"], 1, "Cada rebuild invoca de nuevo `fetchData()`, creando un Future nuevo cada vez."),
            ("¿Qué estado de `ConnectionState` indica que un `Stream` sigue abierto y emitiendo valores?", ["waiting", "active", "done", "none"], 1, "`ConnectionState.active` señala un Stream conectado que ya emitió al menos un dato y puede emitir más."),
            ("¿Qué ventaja principal aporta `ValueListenableBuilder` frente a `setState()` en un widget grande?", ["Persiste en disco", "Reconstruye solo el subárbol del builder y no toda la pantalla", "Reemplaza a Navigator", "Solo sirve para listas"], 1, "Aísla el rebuild al área mínima que depende del `ValueNotifier`."),
        ],
    },
    "04": {
        "objectives": [
            "Elegir entre `ListView`, `ListView.builder`, `ListView.separated` y `SingleChildScrollView`.",
            "Controlar el desplazamiento programático con `ScrollController` y personalizar físicas con `ScrollPhysics`.",
            "Prevenir errores clásicos de altura infinita (`unbounded height`) al anidar listas.",
        ],
        "concepts": [
            ("Renderizado perezoso (Lazy Loading)", "`ListView.builder` y `ListView.separated` instancian únicamente los elementos visibles en pantalla (más un pequeño margen `cacheExtent`), permitiendo listas de miles de elementos con memoria constante."),
            ("ListView.separated", "Añade separadores (`Divider`, espacios o cabeceras) entre elementos de forma limpia sin contaminar la lógica de `itemBuilder`."),
            ("ScrollController y Scrollbar", "`ScrollController` permite leer `offset`, detectar el final de la lista (paginación infinita) y animar saltos con `animateTo()`. En escritorio/web conviene acompañarlo de `Scrollbar` visible."),
            ("ScrollPhysics", "`BouncingScrollPhysics` (estilo iOS), `ClampingScrollPhysics` (estilo Android/Windows) y `NeverScrollableScrollPhysics` ajustan la respuesta al límite del scroll."),
        ],
        "code_title": "Lista paginada eficiente con ListView.separated y ScrollController",
        "code": """class ScrollDemo extends StatefulWidget {
  const ScrollDemo({super.key});
  @override
  State<ScrollDemo> createState() => _ScrollDemoState();
}

class _ScrollDemoState extends State<ScrollDemo> {
  final _scrollController = ScrollController();

  @override
  void dispose() {
    _scrollController.dispose();
    super.dispose();
  }

  void _scrollToTop() {
    _scrollController.animateTo(
      0,
      duration: const Duration(milliseconds: 400),
      curve: Curves.easeOut,
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scrollbar(
      controller: _scrollController,
      thumbVisibility: true,
      child: ListView.separated(
        controller: _scrollController,
        itemCount: 100,
        separatorBuilder: (_, __) => const Divider(height: 1),
        itemBuilder: (_, i) => ListTile(
          title: Text('Elemento #$i'),
          onTap: i == 99 ? _scrollToTop : null,
        ),
      ),
    );
  }
}""",
        "best_practices": [
            "Evita `shrinkWrap: true` en listas largas dentro de otro `ListView`; usa `CustomScrollView` con `SliverList` para mantener el rendimiento perezoso.",
            "Si colocas un `ListView` dentro de una `Column`, envuélvelo siempre en `Expanded` o `SizedBox` para darle restricciones de altura.",
            "En Web y Desktop, habilita arrastre con ratón en `MaterialScrollBehavior.dragDevices` si tu UX requiere drag-scroll.",
        ],
        "summary": "Usa `ListView.builder` o `ListView.separated` para colecciones dinámicas, proporciona siempre límites de altura dentro de `Column` y gestiona el desplazamiento programático con `ScrollController`.",
        "questions": [
            ("¿Por qué `ListView.builder` es superior a `ListView(children: [...])` para 10.000 elementos?", ["Soporta colores oscuros", "Construye bajo demanda solo los ítems visibles", "No requiere Scaffold", "Incluye búsqueda automática"], 1, "El renderizado lazy evita crear 10.000 widgets en memoria de golpe."),
            ("¿Qué error ocurre al poner un `ListView` directamente dentro de una `Column` sin `Expanded` ni altura fija?", ["Null check error", "Vertical viewport was given unbounded height", "Overflow horizontal", "Missing plugin"], 1, "`Column` da altura infinita a sus hijos flexibles y `ListView` necesita una altura acotada."),
            ("¿Qué clase permite desplazar una lista al inicio con animación?", ["ScrollPhysics", "ScrollController", "PageStorageKey", "ListWheelScrollView"], 1, "`ScrollController.animateTo(0, ...)` realiza el desplazamiento animado."),
        ],
    },
    "05": {
        "objectives": [
            "Dominar la pila de navegación (`Navigator.push`, `pop`, `pushReplacement`, `pushAndRemoveUntil`).",
            "Pasar argumentos a una pantalla destino y recibir datos de retorno de forma asíncrona.",
            "Comparar rutas imperativas, rutas nombradas (`onGenerateRoute`) y enrutamiento declarativo (`go_router`).",
        ],
        "concepts": [
            ("Pila de Rutas (Stack LIFO)", "`Navigator` gestiona pantallas como una pila: `push` apila una ruta encima y `pop` retira la superior volviendo a la anterior."),
            ("Retorno de datos con `await`", "`final result = await Navigator.push<String>(...)` pausa hasta que la pantalla destino ejecuta `Navigator.pop(context, valor)`. Recuerda verificar `mounted` antes de usar `context` tras el `await`."),
            ("Rutas nombradas y `onGenerateRoute`", "Centralizan la creación de pantallas y permiten extraer argumentos de `RouteSettings.arguments` o gestionar rutas 404 desconocidas."),
            ("Navegación moderna (Navigator 2.0 / GoRouter)", "Para aplicaciones Web y Deep Linking con URLs limpias (`/leccion/05`), `go_router` ofrece rutas declarativas, redirecciones de autenticación y sincronización automática con la barra de direcciones."),
        ],
        "code_title": "Navegación con retorno de valor y verificación segura de contexto",
        "code": """Future<void> _selectOption(BuildContext context) async {
  final messenger = ScaffoldMessenger.of(context);
  final selected = await Navigator.push<String>(
    context,
    MaterialPageRoute(builder: (_) => const OptionsPage()),
  );
  if (!mounted || selected == null) return;
  messenger.showSnackBar(SnackBar(content: Text('Elegiste: $selected')));
}""",
        "best_practices": [
            "Captura referencias como `ScaffoldMessenger.of(context)` antes de un `await` o comprueba `context.mounted` después.",
            "Usa `pushReplacement` en flujos de Login → Home para que el botón Atrás no devuelva al usuario al formulario de acceso.",
            "Si tu aplicación soporta Web con URLs compartibles, adopta `go_router` desde el inicio.",
        ],
        "summary": "La navegación en Flutter se basa en una pila de rutas (`Navigator`). Usa `push/pop` con genéricos tipados para devolver resultados, `onGenerateRoute` para centralizar rutas y `go_router` para URLs declarativas.",
        "questions": [
            ("¿Qué método reemplaza la pantalla actual en la pila sin permitir volver atrás a ella?", ["Navigator.push", "Navigator.pushReplacement", "Navigator.pop", "Navigator.maybePop"], 1, "`pushReplacement` sustituye la ruta superior actual por la nueva."),
            ("¿Cómo devuelve una pantalla secundaria un dato a la pantalla que la abrió?", ["Navigator.pop(context, dato)", "setState(dato)", "Navigator.push(dato)", "return dato en build()"], 0, "El segundo argumento opcional de `Navigator.pop` resuelve el `Future` del `push`."),
            ("¿Qué paquete oficial facilita Deep Linking y URLs en Flutter Web?", ["http", "go_router", "equatable", "intl"], 1, "`go_router` envuelve Navigator 2.0 con una API declarativa orientada a URLs."),
        ],
    },
    "06": {
        "objectives": [
            "Dominar todas las ranuras de `Scaffold`: `appBar`, `body`, `drawer`, `bottomNavigationBar`, `floatingActionButton` y `bottomSheet`.",
            "Coordinar `TabBar`/`TabBarView` y navegación persistente con `NavigationBar` y `NavigationRail`.",
            "Mostrar avisos no intrusivos con `ScaffoldMessenger` y `SnackBar`.",
        ],
        "concepts": [
            ("Estructura visual Material", "`Scaffold` proporciona el lienzo base de una pantalla Material: barra superior, cuerpo adaptable al teclado (`resizeToAvoidBottomInset`), menú lateral (`Drawer`), barra inferior y botón flotante (`FAB`)."),
            ("AppBar y TabBar", "`AppBar` admite `title`, `leading`, `actions` y `bottom` (donde encaja `TabBar` junto a `DefaultTabController` y `TabBarView`)."),
            ("Navegación adaptativa", "`BottomNavigationBar` / `NavigationBar` (Material 3) son ideales en móvil (<600px), mientras que `NavigationRail` o un panel lateral fijo aprovechan el espacio en Tablet/Desktop."),
            ("ScaffoldMessenger", "Permite mostrar `SnackBar` que sobreviven a transiciones entre pantallas sin depender del `Scaffold` exacto de un subárbol."),
        ],
        "code_title": "Scaffold completo con AppBar, Drawer, FAB y NavigationBar Material 3",
        "code": """Scaffold(
  appBar: AppBar(
    title: const Text('Panel Principal'),
    actions: [
      IconButton(icon: const Icon(Icons.search), onPressed: () {}),
    ],
  ),
  drawer: const Drawer(child: SafeArea(child: Text('Menú'))),
  body: IndexedStack(index: _currentIndex, children: _pages),
  floatingActionButton: FloatingActionButton(
    onPressed: () => ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('Acción ejecutada')),
    ),
    child: const Icon(Icons.add),
  ),
  bottomNavigationBar: NavigationBar(
    selectedIndex: _currentIndex,
    onDestinationSelected: (i) => setState(() => _currentIndex = i),
    destinations: const [
      NavigationDestination(icon: Icon(Icons.article), label: 'Teoría'),
      NavigationDestination(icon: Icon(Icons.science), label: 'Laboratorio'),
    ],
  ),
)""",
        "best_practices": [
            "Usa `IndexedStack` junto a `BottomNavigationBar` o `NavigationBar` cuando quieras preservar el estado y la posición de scroll de cada pestaña.",
            "Envuelve el contenido del `Drawer` en `SafeArea` para evitar solapamientos con la barra de estado.",
            "Utiliza `ScaffoldMessenger.of(context).showSnackBar(...)` en lugar del antiguo `Scaffold.of(context).showSnackBar`.",
        ],
        "summary": "`Scaffold` vertebra la experiencia Material de cada pantalla. Combina `AppBar`, `Drawer`, `NavigationBar`/`NavigationRail`, `IndexedStack` y `ScaffoldMessenger` para crear flujos coherentes en móvil y escritorio.",
        "questions": [
            ("¿Qué widget mantiene vivo el estado interno de las pestañas al cambiar en una barra inferior?", ["Column", "IndexedStack", "Wrap", "AnimatedOpacity"], 1, "`IndexedStack` conserva todos sus hijos montados y solo muestra el índice activo."),
            ("¿Cuál es la forma recomendada en Flutter moderno para mostrar un `SnackBar`?", ["Scaffold.of(context).showSnackBar", "ScaffoldMessenger.of(context).showSnackBar", "showDialog", "Navigator.showSnackBar"], 1, "`ScaffoldMessenger` gestiona la cola de SnackBars a nivel de aplicación."),
            ("¿Qué alternativa de Material 3 sustituye al menú inferior en pantallas anchas de escritorio?", ["FloatingActionButton", "NavigationRail", "BottomSheet", "Chip"], 1, "`NavigationRail` ofrece navegación lateral compacta pensada para tablets y desktop."),
        ],
    },
    "07": {
        "objectives": [
            "Construir formularios validados con `Form`, `GlobalKey<FormState>` y `TextFormField`.",
            "Controlar texto, foco y formato de entrada mediante `TextEditingController`, `FocusNode` e `InputFormatter`.",
            "Utilizar widgets de selección modernos (`SwitchListTile`, `Checkbox`, `RadioGroup`, `DropdownButtonFormField`, `Slider`).",
        ],
        "concepts": [
            ("Form y GlobalKey<FormState>", "Agrupan múltiples `TextFormField` para validar todos a la vez (`_formKey.currentState!.validate()`), guardar valores (`save()`) o reiniciar campos (`reset()`)."),
            ("TextField vs TextFormField", "`TextFormField` envuelve a `TextField` añadiendo integración con `Form` (`validator`, `onSaved`, `autovalidateMode`)."),
            ("FocusNode y experiencia de teclado", "Configurar `textInputAction` (`next`, `done`) y mover el foco con `FocusScope.of(context).nextFocus()` mejora drásticamente la usabilidad tanto en móvil como en escritorio."),
            ("Widgets de selección actualizados (Flutter 3.32+)", "`RadioGroup<T>` gestiona el valor seleccionado de un grupo de widgets `Radio<T>`, reemplazando los parámetros deprecados `groupValue` y `onChanged` en cada radio individual."),
        ],
        "code_title": "Formulario con validación, FocusNode y RadioGroup moderno",
        "code": """final _formKey = GlobalKey<FormState>();
int _contactPref = 1;

Form(
  key: _formKey,
  autovalidateMode: AutovalidateMode.onUserInteraction,
  child: Column(
    children: [
      TextFormField(
        decoration: const InputDecoration(
          labelText: 'Correo electrónico',
          border: OutlineInputBorder(),
        ),
        validator: (v) => (v == null || !v.contains('@')) ? 'Email inválido' : null,
      ),
      RadioGroup<int>(
        groupValue: _contactPref,
        onChanged: (v) { if (v != null) setState(() => _contactPref = v); },
        child: const Row(
          children: [
            Radio<int>(value: 1), Text('Email'),
            Radio<int>(value: 2), Text('SMS'),
          ],
        ),
      ),
      ElevatedButton(
        onPressed: () {
          if (_formKey.currentState!.validate()) { /* enviar */ }
        },
        child: const Text('Enviar'),
      ),
    ],
  ),
)""",
        "best_practices": [
            "Libera siempre todos los `TextEditingController` y `FocusNode` en `dispose()`.",
            "Usa `AutovalidateMode.onUserInteraction` para no mostrar errores rojos antes de que el usuario empiece a escribir.",
            "Aplica `obscureText: true` en contraseñas y `FilteringTextInputFormatter.digitsOnly` en campos numéricos.",
        ],
        "summary": "Un formulario robusto en Flutter combina `Form` + `GlobalKey<FormState>`, validadores claros, gestión de foco, liberación de controladores y widgets de selección accesibles como `RadioGroup`.",
        "questions": [
            ("¿Qué método ejecuta todos los `validator` de los campos dentro de un `Form`?", ["_formKey.currentState!.save()", "_formKey.currentState!.validate()", "_formKey.currentState!.reset()", "setState()"], 1, "`validate()` recorre cada `FormField` y devuelve `true` solo si todos devuelven `null`."),
            ("En Flutter 3.32+, ¿qué widget ancestro sustituye a `groupValue`/`onChanged` en cada `Radio`?", ["RadioList", "RadioGroup", "ToggleButtons", "ChoiceChip"], 1, "`RadioGroup<T>` centraliza la selección y accesibilidad del grupo de radios."),
            ("¿Qué valor devuelve un `validator` cuando el campo es válido?", ["'ok'", "true", "null", "''"], 2, "En Flutter, devolver `null` indica validación correcta; devolver un `String` muestra ese mensaje de error."),
        ],
    },
    "08": {
        "objectives": [
            "Diseñar sistemas visuales coherentes con Material 3 (`useMaterial3: true`) y `ColorScheme.fromSeed`.",
            "Configurar modo claro y modo oscuro de forma global en `MaterialApp` (`theme`, `darkTheme`, `themeMode`).",
            "Evitar colores fijos (`Colors.white`, `Colors.black`) en favor de roles semánticos del tema.",
        ],
        "concepts": [
            ("ColorScheme.fromSeed", "A partir de un único color semilla (`seedColor`) y un brillo (`Brightness.light` o `dark`), Material 3 genera automáticamente una paleta accesible con contraste garantizado (`primary`/`onPrimary`, `surface`/`onSurface`, `surfaceContainerHighest`, `outlineVariant`)."),
            ("Tema global en MaterialApp", "Definir `theme`, `darkTheme` y `themeMode` en `MaterialApp` asegura que toda la app —incluidos `showDialog`, `showSearch`, `BottomSheet` y `SnackBar`— cambie de tema de manera uniforme."),
            ("Tipografía y TextTheme", "`Theme.of(context).textTheme` ofrece escalas tipográficas (`headlineSmall`, `titleMedium`, `bodyMedium`, `labelMedium`) que se adaptan automáticamente al contraste claro/oscuro."),
            ("Opacidad moderna (`withValues`)", "En Flutter 3.27+, `color.withValues(alpha: 0.5)` sustituye al obsoleto `color.withOpacity(0.5)` evitando pérdida de precisión y avisos del analizador."),
        ],
        "code_title": "Definición de temas claro/oscuro Material 3 con ColorScheme.fromSeed",
        "code": """class AppTheme {
  static const Color _seed = Color(0xFF2563EB);

  static ThemeData get lightTheme => ThemeData(
    useMaterial3: true,
    colorScheme: ColorScheme.fromSeed(seedColor: _seed, brightness: Brightness.light),
  );

  static ThemeData get darkTheme => ThemeData(
    useMaterial3: true,
    colorScheme: ColorScheme.fromSeed(seedColor: _seed, brightness: Brightness.dark),
  );
}

// Uso semántico en cualquier widget:
final cs = Theme.of(context).colorScheme;
Container(
  color: cs.surfaceContainerHighest,
  child: Text('Texto adaptable', style: TextStyle(color: cs.onSurface)),
);""",
        "best_practices": [
            "No envuelvas solo una pantalla en `Theme(data: ...)` para cambiar a modo oscuro: los diálogos y buscadores viven en el `Navigator` raíz y no heredarán ese tema.",
            "Sustituye `Colors.white` y `Colors.grey.shade100` por `theme.cardColor`, `cs.surface` o `cs.surfaceContainerHighest`.",
            "Empareja siempre cada color de fondo con su pareja `on*` (`primary` con `onPrimary`, `surface` con `onSurface`).",
        ],
        "summary": "Material 3 con `ColorScheme.fromSeed` y `themeMode` en `MaterialApp` proporciona un modo claro/oscuro profesional, accesible y consistente en pantallas, diálogos y componentes.",
        "questions": [
            ("¿Por qué un `showDialog` puede ignorar el modo oscuro si el cambio de tema se aplicó con un `Theme(...)` local dentro de `HomePage`?", ["Porque Dialog no soporta temas", "Porque el diálogo se inserta en el Overlay del Navigator raíz de MaterialApp", "Porque Flutter Web no tiene modo oscuro", "Porque AlertDialog solo es claro"], 1, "Los overlays del `Navigator` raíz heredan el tema de `MaterialApp`, no el de un descendiente local."),
            ("¿Qué método reemplaza al obsoleto `.withOpacity(0.3)` en Flutter moderno?", [".withAlphaFloat(0.3)", ".withValues(alpha: 0.3)", ".opacity(0.3)", ".fade(0.3)"], 1, "`.withValues(alpha: ...)` usa canales en coma flotante de alta precisión."),
            ("¿Qué color debes usar para texto sobre un contenedor pintado con `colorScheme.primary`?", ["Colors.black", "colorScheme.onPrimary", "colorScheme.secondary", "colorScheme.outline"], 1, "Cada rol de fondo en Material 3 tiene su color complementario `on*` con contraste garantizado."),
        ],
    },
    "09": {
        "objectives": [
            "Diferenciar diseño *responsive* (fluido) de diseño *adaptativo* (cambio estructural por plataforma/tamaño).",
            "Combinar `MediaQuery`, `LayoutBuilder`, `Expanded`, `Flexible`, `Wrap` y `AspectRatio`.",
            "Proteger contenido frente a muescas (notches) y barras del sistema mediante `SafeArea`.",
        ],
        "concepts": [
            ("MediaQuery vs LayoutBuilder", "`MediaQuery.sizeOf(context)` consulta el tamaño total de la ventana/pantalla (y sus `padding`/`viewInsets`). `LayoutBuilder` consulta las restricciones (`BoxConstraints`) reales del contenedor padre —mucho mejor para componentes reutilizables y paneles divididos."),
            ("Breakpoints estándar", "Referencia práctica: Móvil `< 600px`, Tablet `600px–900px`, Escritorio `>= 900px`. En esta misma app, `NotebookHomePage` cambia de `Drawer + BottomNavigationBar` a `MultiSplitView` de 3 paneles justo en `900px`."),
            ("Prevención de Overflows", "`Expanded`, `Flexible`, `Wrap`, `FittedBox` y `SingleChildScrollView` eliminan la clásica franja amarilla/negra de `RenderFlex overflowed`."),
            ("SafeArea", "Aplica automáticamente el padding necesario para evitar cámaras frontales, barras de estado y gestos inferiores."),
        ],
        "code_title": "Breakpoint adaptable con LayoutBuilder",
        "code": """LayoutBuilder(
  builder: (context, constraints) {
    final isDesktop = constraints.maxWidth >= 900;
    if (isDesktop) {
      return const Row(
        children: [
          SizedBox(width: 260, child: SidebarPanel()),
          Expanded(child: ContentPanel()),
        ],
      );
    }
    return const ContentPanel();
  },
)""",
        "best_practices": [
            "Prefiere `MediaQuery.sizeOf(context)` sobre `MediaQuery.of(context).size` para evitar reconstrucciones cuando solo cambia el teclado o el brillo.",
            "Usa `LayoutBuilder` dentro de paneles redimensionables (como `MultiSplitView`) donde el ancho del widget es menor que el de la ventana.",
            "Prueba tu interfaz al menos en 360px (móvil), 768px (tablet) y 1280px (desktop).",
        ],
        "summary": "Un diseño responsive sólido se apoya en `LayoutBuilder` para decisiones locales de layout, `MediaQuery.sizeOf` para métricas globales, `SafeArea` en bordes de dispositivo y widgets flexibles para evitar desbordamientos.",
        "questions": [
            ("¿Cuál es la ventaja principal de `LayoutBuilder` frente a `MediaQuery` dentro de un widget reutilizable?", ["Es más colorido", "Conoce el espacio real disponible de su padre, no solo el tamaño total de pantalla", "Evita usar MaterialApp", "Solo funciona en Windows"], 1, "`LayoutBuilder` recibe las `BoxConstraints` exactas del contenedor padre."),
            ("¿Por qué conviene usar `MediaQuery.sizeOf(context)` en lugar de `MediaQuery.of(context).size`?", ["Porque devuelve enteros", "Suscribe el widget únicamente a cambios de tamaño, evitando rebuilds innecesarios", "Es obligatorio en Dart 3", "Incluye SafeArea"], 1, "Los métodos `*Of` de `MediaQuery` usan `InheritedModel` para suscripciones selectivas."),
            ("¿Qué widget envuelve elementos horizontales pasando automáticamente a la siguiente fila si no caben?", ["Row", "Stack", "Wrap", "Positioned"], 2, "`Wrap` fluye sus hijos en múltiples líneas sin provocar `RenderFlex overflow`."),
        ],
    },
    "10": {
        "objectives": [
            "Elegir entre animaciones implícitas (`AnimatedContainer`, `AnimatedOpacity`, `AnimatedSwitcher`) y explícitas (`AnimationController`).",
            "Configurar `TickerProviderStateMixin`, `Tween` y `CurvedAnimation`.",
            "Crear transiciones fluidas entre pantallas con `Hero`.",
        ],
        "concepts": [
            ("Animaciones Implícitas", "Widgets `Animated*` (`AnimatedContainer`, `AnimatedOpacity`, `AnimatedAlign`, `AnimatedSwitcher`) interpolan automáticamente cuando cambia una propiedad en `setState()`. Son ideales para el 80% de las micro-interacciones."),
            ("Animaciones Explícitas", "`AnimationController` + `SingleTickerProviderStateMixin` otorgan control total (`forward()`, `reverse()`, `repeat()`, `stop()`). Se combinan con `Tween<T>` y `CurvedAnimation` (`Curves.easeInOut`, `Curves.elasticOut`)."),
            ("AnimatedBuilder", "Evita reconstruir toda la pantalla en cada fotograma (60/120 FPS): reconstruye solo la transformación animada y reutiliza el subárbol estático vía `child`."),
            ("Hero Animations", "Empareja dos widgets en pantallas distintas con el mismo `tag` para animar el vuelo continuo del elemento durante `Navigator.push/pop`."),
        ],
        "code_title": "Animación explícita eficiente con AnimationController y AnimatedBuilder",
        "code": """class PulseLogo extends StatefulWidget {
  const PulseLogo({super.key});
  @override
  State<PulseLogo> createState() => _PulseLogoState();
}

class _PulseLogoState extends State<PulseLogo> with SingleTickerProviderStateMixin {
  late final AnimationController _ctrl;
  late final Animation<double> _scale;

  @override
  void initState() {
    super.initState();
    _ctrl = AnimationController(vsync: this, duration: const Duration(milliseconds: 900))
      ..repeat(reverse: true);
    _scale = Tween(begin: 0.9, end: 1.1).animate(
      CurvedAnimation(parent: _ctrl, curve: Curves.easeInOut),
    );
  }

  @override
  void dispose() {
    _ctrl.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => AnimatedBuilder(
    animation: _scale,
    child: const Icon(Icons.flutter_dash, size: 64, color: Colors.blue),
    builder: (_, child) => Transform.scale(scale: _scale.value, child: child),
  );
}""",
        "best_practices": [
            "Libera siempre cada `AnimationController` en `dispose()` antes de `super.dispose()`.",
            "Usa `AnimatedOpacity` o `FadeTransition` en lugar de reconstruir un widget `Opacity` dentro de un bucle de animación.",
            "Pasa el widget invariante al parámetro `child` de `AnimatedBuilder` para no reconstruirlo 60 veces por segundo.",
        ],
        "summary": "Empieza siempre con animaciones implícitas (`AnimatedContainer`, `AnimatedSwitcher`) por su simplicidad; recurre a `AnimationController` + `AnimatedBuilder` cuando necesites repetición, secuencias o control interactivo.",
        "questions": [
            ("¿Qué mixin se añade al `State` para proveer `vsync` a un único `AnimationController`?", ["WidgetsBindingObserver", "SingleTickerProviderStateMixin", "ChangeNotifier", "AutomaticKeepAliveClientMixin"], 1, "`SingleTickerProviderStateMixin` sincroniza el ticker con la tasa de refresco de la pantalla."),
            ("¿Qué widget facilita transiciones visuales automáticas al intercambiar un widget por otro con distinta `Key`?", ["AnimatedSwitcher", "Container", "Spacer", "Divider"], 0, "`AnimatedSwitcher` anima la salida del hijo antiguo y la entrada del nuevo al detectar un cambio de `Key`."),
            ("¿Qué parámetro de `Hero` debe coincidir exactamente entre la pantalla de origen y la de destino?", ["name", "tag", "id", "route"], 1, "Flutter conecta ambos `Hero` mediante un `tag` idéntico y único en cada pantalla."),
        ],
    },
    "11": {
        "objectives": [
            "Capturar toques, pulsaciones largas, arrastres y escalado mediante `GestureDetector` e `InkWell`.",
            "Implementar arrastrar y soltar (Drag & Drop) con `Draggable` y `DragTarget` actualizado.",
            "Añadir gestos de borrado deslizable con `Dismissible`.",
        ],
        "concepts": [
            ("GestureDetector vs InkWell", "`GestureDetector` detecta gestos de bajo nivel (`onTap`, `onDoubleTap`, `onLongPress`, `onPanUpdate`, `onScaleUpdate`) sin efecto visual. `InkWell` añade el efecto de onda Material (ripple) siempre que haya un ancestro `Material`."),
            ("Drag & Drop moderno", "`Draggable<T>` define `data`, `feedback` (widget bajo el puntero) y `childWhenDragging`. `DragTarget<T>` usa `onWillAcceptWithDetails` y `onAcceptWithDetails` (sustituyendo a los obsoletos `onWillAccept`/`onAccept`)."),
            ("Dismissible", "Permite deslizar filas de una lista para archivar o eliminar elementos, exigiendo una `Key` única (`ValueKey(item.id)`) y ofreciendo `background`/`secondaryBackground`."),
            ("HitTestBehavior", "`HitTestBehavior.opaque` o `translucent` controla si áreas transparentes dentro de un `GestureDetector` capturan eventos táctiles."),
        ],
        "code_title": "DragTarget actualizado con onWillAcceptWithDetails y onAcceptWithDetails",
        "code": """DragTarget<Color>(
  onWillAcceptWithDetails: (details) => true,
  onAcceptWithDetails: (details) {
    setState(() => _targetColor = details.data);
  },
  builder: (context, candidates, rejects) {
    return AnimatedContainer(
      duration: const Duration(milliseconds: 200),
      width: 100,
      height: 100,
      color: candidates.isNotEmpty
          ? candidates.first!.withValues(alpha: 0.5)
          : _targetColor,
    );
  },
)""",
        "best_practices": [
            "Usa `InkWell` dentro de `Material` (o `Card`/`Ink`) para dar retroalimentación visual inmediata al usuario.",
            "En `Dismissible`, nunca uses el índice de la lista como `Key`; utiliza un identificador estable del elemento.",
            "No mezcles `onPanUpdate` y `onScaleUpdate` en el mismo `GestureDetector` (la escala ya es un superconjunto de pan).",
        ],
        "summary": "Flutter ofrece gestos ricos y composables: `InkWell` para feedback Material, `GestureDetector` para control fino, `Draggable`/`DragTarget` para interacciones de arrastre y `Dismissible` para acciones rápidas en listas.",
        "questions": [
            ("¿Qué requiere `InkWell` para dibujar su efecto visual de onda (ripple)?", ["Un `StreamBuilder`", "Un widget ancestro `Material`", "Un `ScrollController`", "Modo oscuro activo"], 1, "El efecto de tinta de Material se pinta sobre el ancestro `Material` más cercano."),
            ("¿Qué callbacks modernos de `DragTarget` reemplazan a los obsoletos `onWillAccept` y `onAccept`?", ["onDrop y onHover", "onWillAcceptWithDetails y onAcceptWithDetails", "onDragStart y onDragEnd", "onTapDown y onTapUp"], 1, "Los métodos `*WithDetails` entregan `DragTargetDetails<T>` con los datos y el desplazamiento."),
            ("¿Por qué es peligroso usar el índice `index` como `Key` en un `Dismissible`?", ["No compila", "Al borrar un ítem los índices se desplazan y Flutter asocia mal el estado restante", "Consume demasiada RAM", "Desactiva el scroll"], 1, "Se debe usar una clave única ligada a la identidad del objeto (`ValueKey(item.id)`)."),
        ],
    },
    "12": {
        "objectives": [
            "Distinguir entre estado efímero (local a un widget) y estado de aplicación (compartido entre pantallas).",
            "Dominar `Provider` (`ChangeNotifierProvider`, `context.watch`, `context.read`, `context.select`).",
            "Comprender el patrón `BLoC` / `Cubit` con estados inmutables (`Equatable`) y compararlo con otras soluciones.",
        ],
        "concepts": [
            ("Estado Efímero vs Estado de App", "Si solo un widget necesita el dato (ej. índice de pestaña o animación local), usa `setState()`. Si múltiples widgets distantes lo leen o modifican (ej. sesión, tema, carrito, lección activa), eleva el estado a un gestor global."),
            ("Provider y reconstrucciones selectivas", "`ChangeNotifier` notifica con `notifyListeners()`. En la UI: `context.read<T>()` ejecuta acciones sin suscribirse (en `onPressed`), `context.watch<T>()` reconstruye ante cualquier cambio y `context.select<T, R>(...)` reconstruye SOLO si cambia la propiedad proyectada `R`."),
            ("BLoC y Cubit", "Separan estrictamente eventos/acciones de los estados emitidos mediante streams. `Cubit` simplifica BLoC invocando métodos que emiten nuevos estados; `Equatable` evita emitir estados duplicados idénticos."),
            ("Criterio de elección", "En proyectos pequeños/medianos `Provider` o `Riverpod` dan máxima agilidad; en equipos grandes con reglas estrictas de trazabilidad de eventos, `BLoC` destaca por su previsibilidad."),
        ],
        "code_title": "Uso óptimo de Provider con context.select y context.read",
        "code": """// 1. Escucha selectiva: solo reconstruye si cambia isDarkMode
final isDark = context.select<NotebookProvider, bool>((p) => p.isDarkMode);

// 2. Acción sin suscripción (en callbacks)
Switch(
  value: isDark,
  onChanged: (value) => context.read<NotebookProvider>().toggleDarkMode(value),
);""",
        "best_practices": [
            "Nunca llames a `context.watch<T>()` dentro de `onPressed` o `initState`; usa siempre `context.read<T>()`.",
            "Usa `context.select` en pantallas complejas (como `NotebookHomePage` en esta app) para evitar lag por reconstrucciones en cascada.",
            "Haz tus clases de estado en BLoC/Cubit inmutables y compáralas con `Equatable`.",
        ],
        "summary": "La clave de una buena gestión de estado es minimizar el alcance de cada rebuild: `setState` para estado local, `Provider` (`select`/`read`) o `Riverpod` para estado reactivo general y `BLoC`/`Cubit` para flujos orientados a eventos.",
        "questions": [
            ("¿Qué método de Provider debes usar dentro del callback `onPressed` de un botón?", ["context.watch<T>()", "context.read<T>()", "context.select<T, R>()", "Provider.listen<T>()"], 1, "`context.read<T>()` obtiene la instancia sin registrar una suscripción de rebuild."),
            ("¿Para qué sirve `context.select<NotebookProvider, String>((p) => p.title)`?", ["Elimina el provider", "Reconstruye el widget solo cuando cambia el valor retornado (`title`)", "Guarda en disco", "Crea un stream"], 1, "Filtra notificaciones para reconstruir únicamente cuando el fragmento seleccionado cambia."),
            ("¿Qué aporta `Equatable` a los estados de `BLoC` / `Cubit`?", ["Serialización JSON automática", "Comparación por valor para evitar reconstrucciones si el nuevo estado es igual al anterior", "Animaciones implícitas", "Cifrado AES"], 1, "Sin comparación por valor, dos instancias distintas con los mismos campos siempre dispararían rebuild."),
        ],
    },
    "13": {
        "objectives": [
            "Seleccionar la tecnología de persistencia adecuada según volumen, estructura y sensibilidad del dato.",
            "Usar `SharedPreferences` para ajustes ligeros y `FlutterSecureStorage` para secretos y tokens.",
            "Comprender bases de datos locales (SQLite/Drift, Hive, Isar), serialización JSON y estrategias de caché TTL.",
        ],
        "concepts": [
            ("SharedPreferences (Clave-Valor)", "Almacena tipos primitivos (`bool`, `int`, `double`, `String`, `List<String>`). Ideal para preferencias como modo oscuro o flags de onboarding; nunca para contraseñas ni grandes conjuntos de datos."),
            ("FlutterSecureStorage (Cifrado nativo)", "Protege tokens JWT o claves API usando Keychain (iOS/macOS), Keystore (Android) y Win32 DPAPI (Windows)."),
            ("Bases de datos estructuradas y NoSQL", "**SQLite (`sqflite` / `drift`)** aporta SQL relacional, índices y transacciones ACID. **Hive** e **Isar** ofrecen almacenamiento NoSQL rápido en Dart puro/nativo con consultas tipadas."),
            ("Serialización JSON y Caché TTL", "`dart:convert` (`jsonEncode`/`jsonDecode`) y modelos con `fromJson`/`toJson` puentean memoria, disco y red. Una caché con TTL (*Time-To-Live*) sirve datos instantáneos y reduce llamadas de red."),
        ],
        "code_title": "Persistencia real de preferencias y secretos",
        "code": """// 1. Preferencia ligera con SharedPreferences
final prefs = await SharedPreferences.getInstance();
await prefs.setBool('curso_flutter_dark_mode', true);

// 2. Token sensible con FlutterSecureStorage (DPAPI en Windows)
const storage = FlutterSecureStorage();
await storage.write(key: 'auth_token', value: 'jwt_secreto_123');
final token = await storage.read(key: 'auth_token');""",
        "best_practices": [
            "Nunca guardes tokens de autenticación, contraseñas ni datos sensibles en `SharedPreferences` en texto plano.",
            "Envuelve el acceso a almacenamiento en un repositorio abstracto para poder sustituirlo fácilmente en tests.",
            "Valida siempre `if (!mounted) return;` después de operaciones `await` sobre disco antes de llamar a `setState()`.",
        ],
        "summary": "Elige la herramienta por tipo de dato: `SharedPreferences` para configuración simple, `FlutterSecureStorage` para secretos, SQLite/Drift para datos relacionales complejos y JSON + caché TTL para sincronización offline.",
        "questions": [
            ("¿Dónde debes almacenar un token JWT o una API key sensible del usuario?", ["SharedPreferences", "FlutterSecureStorage", "En un archivo .txt en assets", "En una variable global estática"], 1, "`FlutterSecureStorage` emplea el almacén cifrado nativo del sistema operativo."),
            ("¿Qué ventaja ofrece SQLite/Drift frente a SharedPreferences?", ["No requiere async", "Soporta tablas relacionales, consultas complejas, índices y transacciones", "Solo guarda booleanos", "Cifra automáticamente en memoria"], 1, "SQLite está diseñado para conjuntos estructurados y consultas relacionales."),
            ("¿Qué significa TTL en una estrategia de caché?", ["Total Transfer Limit", "Time To Live (tiempo de validez de un dato cacheado)", "Text To Layout", "Thread Task Loop"], 1, "Define cuánto tiempo se considera fresco un dato antes de volver a consultarlo en red."),
        ],
    },
    "14": {
        "objectives": [
            "Realizar peticiones REST (`GET`, `POST`, `PUT`, `DELETE`) con `http` y `dio`.",
            "Configurar interceptores, tiempos de espera (`timeouts`) y cabeceras globales con `Dio`.",
            "Deserializar respuestas JSON a modelos tipados y manejar códigos de estado y errores de red.",
        ],
        "concepts": [
            ("Paquete `http` vs `Dio`", "`http` es minimalista y suficiente para peticiones puntuales. `Dio` brilla en aplicaciones de producción gracias a `BaseOptions`, interceptores (añadir Bearer token, refrescar JWT, logging), cancelación de peticiones (`CancelToken`) y subida/descarga con progreso."),
            ("Códigos HTTP y validación", "Verifica siempre `statusCode` (200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 404 Not Found, 500 Server Error) antes de decodificar el cuerpo."),
            ("Modelos inmutables `fromJson`/`toJson`", "Convertir mapas `Map<String, dynamic>` a clases Dart tipadas evita errores de escritura en claves y facilita el autocompletado y el testing."),
            ("Resiliencia de red", "Define `connectTimeout` y `receiveTimeout`, captura `DioException`/`SocketException` y presenta estados de carga, vacío y error claros al usuario."),
        ],
        "code_title": "Cliente Dio con BaseOptions, timeout y mapeo tipado",
        "code": """final dio = Dio(BaseOptions(
  baseUrl: 'https://jsonplaceholder.typicode.com',
  connectTimeout: const Duration(seconds: 8),
  receiveTimeout: const Duration(seconds: 8),
  headers: {'Accept': 'application/json'},
));

Future<Map<String, dynamic>> fetchPost(int id) async {
  try {
    final response = await dio.get('/posts/$id');
    if (response.statusCode == 200) {
      return Map<String, dynamic>.from(response.data as Map);
    }
    throw Exception('HTTP ${response.statusCode}');
  } on DioException catch (e) {
    throw Exception('Error de red: ${e.message}');
  }
}""",
        "best_practices": [
            "Nunca hardcodees claves privadas de API dentro del código cliente distribuido.",
            "Centraliza la instancia de `Dio` con interceptores de autenticación y manejo uniforme de errores.",
            "Asegúrate de incluir siempre `try / catch / finally` para apagar el indicador de carga (`_loading = false`) incluso si la petición falla.",
        ],
        "summary": "Usa `http` para casos simples y `Dio` para producción con interceptores y timeouts. Convierte siempre el JSON en modelos tipados y gestiona explícitamente los estados de carga y fallo.",
        "questions": [
            ("¿Qué código HTTP indica habitualmente que un recurso nuevo fue creado con éxito tras un `POST`?", ["200", "201", "301", "404"], 1, "`201 Created` confirma la creación de un nuevo recurso en el servidor."),
            ("¿Qué característica distingue principalmente a `Dio` frente al paquete básico `http`?", ["Solo funciona en Android", "Interceptores, cancelación de peticiones, FormData y configuración global (`BaseOptions`)", "No soporta JSON", "Incluye base de datos SQLite"], 1, "`Dio` añade infraestructura de red lista para producción."),
            ("¿Para qué sirve el bloque `finally` en una función que realiza una petición HTTP?", ["Para repetir la petición infinitamente", "Para ejecutar limpieza (como desactivar el spinner de carga) tanto si hay éxito como error", "Para cifrar el JSON", "Para ignorar excepciones"], 1, "`finally` siempre se ejecuta al salir del `try/catch`."),
        ],
    },
    "15": {
        "objectives": [
            "Conocer la arquitectura de los servicios clave de Firebase (Auth, Cloud Firestore, Storage y FCM).",
            "Entender la inicialización multiplataforma con FlutterFire CLI (`firebase_options.dart`).",
            "Aplicar buenas prácticas de seguridad y optimizar dependencias cuando Firebase no se utiliza en todas las plataformas.",
        ],
        "concepts": [
            ("Inicialización con FlutterFire", "En un proyecto real conectado a Google Cloud, `flutterfire configure` genera `firebase_options.dart` y `await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform)` arranca el SDK antes de `runApp()`."),
            ("Firebase Authentication", "Provee inicio de sesión con Email/Password, Google, Apple o anónimo, exponiendo un flujo reactivo `authStateChanges()` ideal para `StreamBuilder`."),
            ("Cloud Firestore", "Base de datos NoSQL orientada a colecciones y documentos con sincronización en tiempo real (`snapshots()`) y persistencia offline integrada."),
            ("Storage y Cloud Messaging (FCM)", "Firebase Storage gestiona archivos multimedia con progreso de subida (`UploadTask`); FCM entrega notificaciones push en móviles y web. *Nota técnica del proyecto*: en desktop Windows conviene retirar paquetes Firebase sin uso para evitar compilar el pesado SDK C++ innecesariamente."),
        ],
        "code_title": "Patrón reactivo de autenticación y colección en tiempo real (Firestore)",
        "code": """// Patrón conceptual con Streams (como el simulado en el Lab 15)
StreamBuilder<List<String>>(
  stream: collectionStream, // En producción: FirebaseFirestore.instance.collection('tasks').snapshots()
  builder: (context, snapshot) {
    if (!snapshot.hasData) return const CircularProgressIndicator();
    final docs = snapshot.data!;
    return ListView.builder(
      itemCount: docs.length,
      itemBuilder: (_, i) => ListTile(title: Text(docs[i])),
    );
  },
)""",
        "best_practices": [
            "Configura siempre **Security Rules** estrictas en Firestore y Storage; nunca dejes `allow read, write: if true;` en producción.",
            "Limita consultas con `.limit(n)` y paginación para controlar costes de lecturas.",
            "No dejes dependencias `firebase_*` en `pubspec.yaml` si tu app no las importa: en Windows descargan y compilan librerías C++ pesadas sin beneficio.",
        ],
        "summary": "Firebase acelera el desarrollo Backend-as-a-Service con autenticación reactiva y datos en tiempo real vía Streams. Recuerda proteger siempre con Security Rules y mantener limpias las dependencias por plataforma.",
        "questions": [
            ("¿Qué método de Firestore devuelve un `Stream` que se actualiza automáticamente ante cambios en la nube?", [".get()", ".snapshots()", ".fetch()", ".listenOnce()"], 1, "`.snapshots()` abre una suscripción en tiempo real sobre una colección o documento."),
            ("¿Qué herramienta oficial genera `firebase_options.dart` para todas las plataformas?", ["dart format", "flutterfire configure", "pub upgrade", "gradle init"], 1, "FlutterFire CLI sincroniza la configuración del proyecto Firebase con Flutter."),
            ("¿Por qué conviene retirar paquetes `firebase_*` sin usar de `pubspec.yaml` al compilar para Windows?", ["Porque Dart prohíbe más de 10 paquetes", "Porque arrastran plugins nativos y el SDK C++ de Firebase en CMake innecesariamente", "Porque desactivan Material 3", "Porque impiden usar Provider"], 1, "Eliminar plugins nativos sin uso reduce drásticamente el tiempo de build y el tamaño del binario."),
        ],
    },
}
