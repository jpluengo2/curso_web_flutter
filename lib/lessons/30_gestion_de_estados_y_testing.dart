// ignore_for_file: file_names
import 'package:flutter/material.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:get/get.dart';
import 'package:provider/provider.dart' as pkg_provider;

/// Laboratorio 30 — Anexo: Gestión de Estados y Testing
///
/// Unifica en un solo cuaderno interactivo las 7 técnicas de gestión de estado
/// (setState, InheritedWidget, Provider, GetX, Riverpod, Cubit y BLoC)
/// implementadas sobre el mismo problema (un contador) junto con un runner
/// visual de pruebas unitarias siguiendo el patrón de las 3 "A"
/// (Arrange -> Act -> Assert).
class Lab30GestionEstadosTesting extends StatelessWidget {
  const Lab30GestionEstadosTesting({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;

    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: Text(
            'Laboratorio 30: Anexo — Gestión de Estados y Testing',
            textAlign: TextAlign.center,
            style: theme.textTheme.titleLarge?.copyWith(
              fontWeight: FontWeight.bold,
              color: scheme.primary,
            ),
          ),
        ),
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
          decoration: BoxDecoration(
            color: scheme.primaryContainer.withValues(alpha: 0.45),
            borderRadius: BorderRadius.circular(10),
            border: Border.all(
              color: scheme.primary.withValues(alpha: 0.35),
            ),
          ),
          child: Text(
            'Las 7 técnicas se ejecutan con librerías REALES (Flutter nativo, '
            'provider, get, flutter_riverpod y flutter_bloc). Pulsa </> arriba '
            'para consultar el código completo de todas las implementaciones.',
            textAlign: TextAlign.center,
            style: theme.textTheme.bodySmall?.copyWith(
              color: scheme.onSurface,
              fontStyle: FontStyle.italic,
            ),
          ),
        ),
        const SizedBox(height: 24),

        // --- 1. setState ---
        _buildSectionHeader(context, '1. setState (Nativo · Estado Local)'),
        const Text(
          'Forma nativa más directa dentro de un StatefulWidget. Ideal para '
          'estado efímero que no necesita compartirse fuera del widget.',
        ),
        const SizedBox(height: 10),
        _buildExampleCard(
          context,
          '01 · Contador con setState',
          const ContadorSetState(),
        ),
        const SizedBox(height: 28),

        // --- 2. InheritedWidget ---
        _buildSectionHeader(
          context,
          '2. InheritedWidget (Nativo · Propagación en Árbol)',
        ),
        const Text(
          'Propaga estado hacia abajo en el árbol de widgets en O(1) mediante '
          'dependOnInheritedWidgetOfExactType. Base interna de Provider.',
        ),
        const SizedBox(height: 10),
        _buildExampleCard(
          context,
          '02 · Contador con InheritedWidget',
          const GestorContador(child: PantallaInherited()),
        ),
        const SizedBox(height: 28),

        // --- 3. Provider ---
        _buildSectionHeader(context, '3. Provider (ChangeNotifier + Consumer)'),
        const Text(
          'Estándar clásico recomendado por Google. Envuelve InheritedWidget '
          'y notifica cambios con notifyListeners().',
        ),
        const SizedBox(height: 10),
        _buildExampleCard(
          context,
          '03 · Contador con Provider',
          const PantallaProvider(),
        ),
        const SizedBox(height: 28),

        // --- 4. GetX ---
        _buildSectionHeader(context, '4. GetX (Observables .obs + Obx)'),
        const Text(
          'Sintaxis mínima sin depender de BuildContext. En este laboratorio '
          'se usa un tag aislado y Get.delete en dispose() para limpieza total.',
        ),
        const SizedBox(height: 10),
        _buildExampleCard(
          context,
          '04 · Contador con GetX',
          const PantallaGetX(),
        ),
        const SizedBox(height: 28),

        // --- 5. Riverpod ---
        _buildSectionHeader(
          context,
          '5. Riverpod (ProviderScope + StateProvider)',
        ),
        const Text(
          'Evolución segura en compilación de Provider. El estado vive en '
          'ProviderScope y se consume con WidgetRef (ref.watch / ref.read).',
        ),
        const SizedBox(height: 10),
        _buildExampleCard(
          context,
          '05 · Contador con Riverpod',
          const ProviderScope(child: PantallaRiverpod()),
        ),
        const SizedBox(height: 28),

        // --- 6. Cubit ---
        _buildSectionHeader(context, '6. Cubit (flutter_bloc · Métodos -> emit)'),
        const Text(
          'Subconjunto simplificado de BLoC sin clases de eventos: expone '
          'métodos directos que emiten nuevos estados mediante emit().',
        ),
        const SizedBox(height: 10),
        _buildExampleCard(
          context,
          '06 · Contador con Cubit',
          const PantallaCubit(),
        ),
        const SizedBox(height: 28),

        // --- 7. BLoC ---
        _buildSectionHeader(
          context,
          '7. BLoC (flutter_bloc · Eventos -> Estados)',
        ),
        const Text(
          'Separación estricta entre intención (Eventos) y resultado (Estados) '
          'mediante flujos trazables y altamente testables.',
        ),
        const SizedBox(height: 10),
        _buildExampleCard(
          context,
          '07 · Contador con BLoC',
          const PantallaBloc(),
        ),
        const SizedBox(height: 28),

        // --- 8. Unit Testing (Las 3 "A") ---
        _buildSectionHeader(
          context,
          '8. Pruebas Unitarias en Vivo (Patrón de las 3 "A")',
        ),
        const Text(
          'Ejecuta pruebas reales (Arrange -> Act -> Assert) sobre las clases '
          'de lógica de este laboratorio (Provider, GetX, Riverpod, Cubit y BLoC).',
        ),
        const SizedBox(height: 10),
        _buildExampleCard(
          context,
          '08 · Runner Visual de Unit Testing (3 A)',
          const UnitTesting3ARunner(),
        ),
        const SizedBox(height: 48),
      ],
    );
  }

  Widget _buildSectionHeader(BuildContext context, String title) {
    final scheme = Theme.of(context).colorScheme;
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            title,
            style: TextStyle(
              fontSize: 17,
              fontWeight: FontWeight.bold,
              color: scheme.primary,
            ),
          ),
          const Divider(thickness: 1),
        ],
      ),
    );
  }

  Widget _buildExampleCard(
    BuildContext context,
    String title,
    Widget content,
  ) {
    final theme = Theme.of(context);
    return Container(
      decoration: BoxDecoration(
        color: theme.cardColor,
        border: Border.all(
          color: theme.colorScheme.outlineVariant.withValues(alpha: 0.55),
        ),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 15, vertical: 8),
            decoration: BoxDecoration(
              color: theme.colorScheme.surfaceContainerHighest,
              borderRadius: const BorderRadius.vertical(
                top: Radius.circular(12),
              ),
            ),
            child: Text(
              title,
              style: theme.textTheme.labelMedium?.copyWith(
                fontWeight: FontWeight.bold,
                color: theme.colorScheme.onSurfaceVariant,
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(15),
            child: content,
          ),
        ],
      ),
    );
  }
}

/// Widget auxiliar visual compartido para mostrar cada contador con una
/// presentación coherente en modo claro y modo oscuro.
class _CounterPanel extends StatelessWidget {
  final String badge;
  final int value;
  final VoidCallback? onIncrement;
  final VoidCallback? onReset;
  final Key? incrementButtonKey;
  final Key? resetButtonKey;

  const _CounterPanel({
    required this.badge,
    required this.value,
    required this.onIncrement,
    required this.onReset,
    this.incrementButtonKey,
    this.resetButtonKey,
  });

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;

    return Column(
      children: [
        Chip(
          label: Text(badge, style: theme.textTheme.labelSmall),
          visualDensity: VisualDensity.compact,
        ),
        const SizedBox(height: 10),
        Text(
          'Contador: $value',
          style: theme.textTheme.headlineSmall?.copyWith(
            fontWeight: FontWeight.bold,
            color: scheme.onSurface,
          ),
        ),
        const SizedBox(height: 14),
        Wrap(
          spacing: 10,
          runSpacing: 8,
          alignment: WrapAlignment.center,
          children: [
            FilledButton.icon(
              key: incrementButtonKey,
              onPressed: onIncrement,
              icon: const Icon(Icons.add),
              label: const Text('Incrementar (+1)'),
            ),
            OutlinedButton.icon(
              key: resetButtonKey,
              onPressed: onReset,
              icon: const Icon(Icons.refresh),
              label: const Text('Reiniciar'),
            ),
          ],
        ),
      ],
    );
  }
}

// ==================================================================
// 1. setState (Basado en 01_setstate.dart)
// ==================================================================
class ContadorSetState extends StatefulWidget {
  const ContadorSetState({super.key});

  @override
  State<ContadorSetState> createState() => _ContadorSetStateState();
}

class _ContadorSetStateState extends State<ContadorSetState> {
  int _contador = 0;

  void _incrementar() => setState(() => _contador++);
  void _reiniciar() => setState(() => _contador = 0);

  @override
  Widget build(BuildContext context) {
    return _CounterPanel(
      badge: 'StatefulWidget · setState()',
      value: _contador,
      onIncrement: _incrementar,
      onReset: _reiniciar,
      incrementButtonKey: const Key('lab30_setstate_inc'),
      resetButtonKey: const Key('lab30_setstate_reset'),
    );
  }
}

// ==================================================================
// 2. InheritedWidget (Basado en 04_inherited.dart)
// ==================================================================
class ContadorInherited extends InheritedWidget {
  final int contador;
  final VoidCallback incrementar;
  final VoidCallback reiniciar;

  const ContadorInherited({
    super.key,
    required this.contador,
    required this.incrementar,
    required this.reiniciar,
    required super.child,
  });

  static ContadorInherited? of(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<ContadorInherited>();

  @override
  bool updateShouldNotify(ContadorInherited oldWidget) =>
      oldWidget.contador != contador;
}

class GestorContador extends StatefulWidget {
  final Widget child;
  const GestorContador({super.key, required this.child});

  @override
  State<GestorContador> createState() => _GestorContadorState();
}

class _GestorContadorState extends State<GestorContador> {
  int _contador = 0;

  void _incrementar() => setState(() => _contador++);
  void _reiniciar() => setState(() => _contador = 0);

  @override
  Widget build(BuildContext context) {
    return ContadorInherited(
      contador: _contador,
      incrementar: _incrementar,
      reiniciar: _reiniciar,
      child: widget.child,
    );
  }
}

class PantallaInherited extends StatelessWidget {
  const PantallaInherited({super.key});

  @override
  Widget build(BuildContext context) {
    final data = ContadorInherited.of(context);
    return _CounterPanel(
      badge: 'InheritedWidget · of(context)',
      value: data?.contador ?? 0,
      onIncrement: data?.incrementar,
      onReset: data?.reiniciar,
      incrementButtonKey: const Key('lab30_inherited_inc'),
      resetButtonKey: const Key('lab30_inherited_reset'),
    );
  }
}

// ==================================================================
// 3. Provider (Basado en 02_provider.dart)
// ==================================================================
class ContadorProvider extends ChangeNotifier {
  int valor = 0;

  void incrementar() {
    valor++;
    notifyListeners();
  }

  void reiniciar() {
    valor = 0;
    notifyListeners();
  }
}

class PantallaProvider extends StatelessWidget {
  const PantallaProvider({super.key});

  @override
  Widget build(BuildContext context) {
    // El provider nace y muere junto con este subárbol del laboratorio.
    return pkg_provider.ChangeNotifierProvider<ContadorProvider>(
      create: (_) => ContadorProvider(),
      child: pkg_provider.Consumer<ContadorProvider>(
        builder: (_, contador, __) => _CounterPanel(
          badge: 'Provider · ChangeNotifier + Consumer',
          value: contador.valor,
          onIncrement: contador.incrementar,
          onReset: contador.reiniciar,
          incrementButtonKey: const Key('lab30_provider_inc'),
          resetButtonKey: const Key('lab30_provider_reset'),
        ),
      ),
    );
  }
}

// ==================================================================
// 4. GetX (Basado en 03_getx.dart con ciclo de vida aislado)
// ==================================================================
class ContadorController extends GetxController {
  final RxInt contador = 0.obs;

  void incrementar() => contador.value++;
  void reiniciar() => contador.value = 0;
}

class PantallaGetX extends StatefulWidget {
  const PantallaGetX({super.key});

  @override
  State<PantallaGetX> createState() => _PantallaGetXState();
}

class _PantallaGetXState extends State<PantallaGetX> {
  late final String _controllerTag;
  late final ContadorController _controller;

  @override
  void initState() {
    super.initState();
    _controllerTag = 'lab30_getx_${identityHashCode(this)}';
    _controller = Get.put(ContadorController(), tag: _controllerTag);
  }

  @override
  void dispose() {
    if (Get.isRegistered<ContadorController>(tag: _controllerTag)) {
      Get.delete<ContadorController>(tag: _controllerTag);
    }
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Obx(
      () => _CounterPanel(
        badge: 'GetX · RxInt (.obs) + Obx',
        value: _controller.contador.value,
        onIncrement: _controller.incrementar,
        onReset: _controller.reiniciar,
        incrementButtonKey: const Key('lab30_getx_inc'),
        resetButtonKey: const Key('lab30_getx_reset'),
      ),
    );
  }
}

// ==================================================================
// 5. Riverpod (Basado en 05_riverpod.dart)
// ==================================================================
final contadorRiverpodProvider = StateProvider<int>((ref) => 0);

class PantallaRiverpod extends ConsumerWidget {
  const PantallaRiverpod({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final cuenta = ref.watch(contadorRiverpodProvider);
    return _CounterPanel(
      badge: 'Riverpod · StateProvider + ConsumerWidget',
      value: cuenta,
      onIncrement: () => ref.read(contadorRiverpodProvider.notifier).state++,
      onReset: () => ref.read(contadorRiverpodProvider.notifier).state = 0,
      incrementButtonKey: const Key('lab30_riverpod_inc'),
      resetButtonKey: const Key('lab30_riverpod_reset'),
    );
  }
}

// ==================================================================
// 6. Cubit (Basado en 06_cubit.dart)
// ==================================================================
class ContadorCubit extends Cubit<int> {
  ContadorCubit() : super(0);

  void incrementar() => emit(state + 1);
  void reiniciar() => emit(0);
}

class PantallaCubit extends StatelessWidget {
  const PantallaCubit({super.key});

  @override
  Widget build(BuildContext context) {
    return BlocProvider<ContadorCubit>(
      create: (_) => ContadorCubit(),
      child: BlocBuilder<ContadorCubit, int>(
        builder: (context, cuenta) => _CounterPanel(
          badge: 'Cubit · BlocProvider + emit()',
          value: cuenta,
          onIncrement: () => context.read<ContadorCubit>().incrementar(),
          onReset: () => context.read<ContadorCubit>().reiniciar(),
          incrementButtonKey: const Key('lab30_cubit_inc'),
          resetButtonKey: const Key('lab30_cubit_reset'),
        ),
      ),
    );
  }
}

// ==================================================================
// 7. BLoC (Basado en 07_bloc.dart)
// ==================================================================
abstract class ContadorEvento {}

class EventoIncrementar extends ContadorEvento {}

class EventoReiniciar extends ContadorEvento {}

class ContadorBloc extends Bloc<ContadorEvento, int> {
  ContadorBloc() : super(0) {
    on<EventoIncrementar>((event, emit) => emit(state + 1));
    on<EventoReiniciar>((event, emit) => emit(0));
  }
}

class PantallaBloc extends StatelessWidget {
  const PantallaBloc({super.key});

  @override
  Widget build(BuildContext context) {
    return BlocProvider<ContadorBloc>(
      create: (_) => ContadorBloc(),
      child: BlocBuilder<ContadorBloc, int>(
        builder: (context, cuenta) => _CounterPanel(
          badge: 'BLoC · Eventos (add) -> Estados (emit)',
          value: cuenta,
          onIncrement: () =>
              context.read<ContadorBloc>().add(EventoIncrementar()),
          onReset: () => context.read<ContadorBloc>().add(EventoReiniciar()),
          incrementButtonKey: const Key('lab30_bloc_inc'),
          resetButtonKey: const Key('lab30_bloc_reset'),
        ),
      ),
    );
  }
}

// ==================================================================
// 8. Runner Visual de Unit Testing (Patrón de las 3 "A")
// ==================================================================
class _UnitTestResult {
  final String name;
  final String arrange;
  final String act;
  final String assertDesc;
  final bool passed;

  const _UnitTestResult({
    required this.name,
    required this.arrange,
    required this.act,
    required this.assertDesc,
    required this.passed,
  });
}

class UnitTesting3ARunner extends StatefulWidget {
  const UnitTesting3ARunner({super.key});

  @override
  State<UnitTesting3ARunner> createState() => _UnitTesting3ARunnerState();
}

class _UnitTesting3ARunnerState extends State<UnitTesting3ARunner> {
  List<_UnitTestResult> _results = const [];
  bool _running = false;

  Future<void> _runUnitTests() async {
    setState(() {
      _running = true;
      _results = const [];
    });

    final outcomes = <_UnitTestResult>[];

    try {
    // Test 1: Provider (ChangeNotifier)
    {
      // ARRANGE
      final provider = ContadorProvider();
      var notified = 0;
      provider.addListener(() => notified++);
      // ACT
      provider.incrementar();
      provider.incrementar();
      // ASSERT
      final passed = provider.valor == 2 && notified == 2;
      provider.dispose();
      outcomes.add(
        _UnitTestResult(
          name: 'Provider · ContadorProvider.incrementar()',
          arrange: 'Instancia ContadorProvider() con listener',
          act: 'incrementar() x2',
          assertDesc: 'valor == 2 y notificaciones == 2',
          passed: passed,
        ),
      );
    }

    // Test 2: GetX (GetxController)
    {
      // ARRANGE
      final ctrl = ContadorController();
      // ACT
      ctrl.incrementar();
      final afterInc = ctrl.contador.value;
      ctrl.reiniciar();
      final afterReset = ctrl.contador.value;
      // ASSERT
      final passed = afterInc == 1 && afterReset == 0;
      ctrl.dispose();
      outcomes.add(
        _UnitTestResult(
          name: 'GetX · ContadorController (.obs)',
          arrange: 'Instancia ContadorController() con contador = 0',
          act: 'incrementar() -> reiniciar()',
          assertDesc: 'secuencia [1, 0]',
          passed: passed,
        ),
      );
    }

    // Test 3: Riverpod (ProviderContainer sin UI)
    {
      // ARRANGE
      final container = ProviderContainer();
      // ACT
      container.read(contadorRiverpodProvider.notifier).state++;
      container.read(contadorRiverpodProvider.notifier).state++;
      final value = container.read(contadorRiverpodProvider);
      // ASSERT
      final passed = value == 2;
      container.dispose();
      outcomes.add(
        _UnitTestResult(
          name: 'Riverpod · ProviderContainer aislado',
          arrange: 'ProviderContainer() limpio',
          act: 'state++ dos veces sobre contadorRiverpodProvider',
          assertDesc: 'read(contadorRiverpodProvider) == 2',
          passed: passed,
        ),
      );
    }

    // Test 4: Cubit
    {
      // ARRANGE
      final cubit = ContadorCubit();
      // ACT
      cubit.incrementar();
      final s1 = cubit.state;
      cubit.incrementar();
      final s2 = cubit.state;
      cubit.reiniciar();
      final s3 = cubit.state;
      // ASSERT
      final passed = s1 == 1 && s2 == 2 && s3 == 0;
      await cubit.close();
      outcomes.add(
        _UnitTestResult(
          name: 'Cubit · ContadorCubit emisiones',
          arrange: 'ContadorCubit() con estado inicial 0',
          act: 'incrementar() x2 -> reiniciar()',
          assertDesc: 'secuencia de estados [1, 2, 0]',
          passed: passed,
        ),
      );
    }

    // Test 5: BLoC
    {
      // ARRANGE
      final bloc = ContadorBloc();
      final emitted = <int>[];
      final sub = bloc.stream.listen(emitted.add);
      // ACT
      bloc.add(EventoIncrementar());
      bloc.add(EventoIncrementar());
      bloc.add(EventoReiniciar());
      await Future<void>.delayed(Duration.zero);
      // ASSERT
      final passed =
          emitted.length == 3 &&
          emitted[0] == 1 &&
          emitted[1] == 2 &&
          emitted[2] == 0;
      await sub.cancel();
      await bloc.close();
      outcomes.add(
        _UnitTestResult(
          name: 'BLoC · ContadorBloc eventos -> estados',
          arrange: 'ContadorBloc() con estado inicial 0',
          act: 'add(EventoIncrementar) x2 -> add(EventoReiniciar)',
          assertDesc: 'stream emite [1, 2, 0]',
          passed: passed,
        ),
      );
    }
    } catch (e) {
      outcomes.add(
        _UnitTestResult(
          name: 'Error inesperado en runner',
          arrange: 'Ejecución de suite',
          act: 'Captura de excepción',
          assertDesc: e.toString(),
          passed: false,
        ),
      );
    }

    if (!mounted) return;
    setState(() {
      _results = outcomes;
      _running = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    final passedCount = _results.where((r) => r.passed).length;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Wrap(
          spacing: 10,
          runSpacing: 8,
          alignment: WrapAlignment.spaceBetween,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            FilledButton.icon(
              key: const Key('lab30_run_unit_tests'),
              onPressed: _running ? null : _runUnitTests,
              icon: const Icon(Icons.play_arrow),
              label: const Text('Ejecutar Suite de Unit Tests (3 A)'),
            ),
            if (_results.isNotEmpty)
              Chip(
                avatar: Icon(
                  passedCount == _results.length
                      ? Icons.check_circle
                      : Icons.error,
                  size: 18,
                  color: passedCount == _results.length
                      ? Colors.green
                      : Colors.red,
                ),
                label: Text('$passedCount / ${_results.length} PASS'),
              ),
          ],
        ),
        const SizedBox(height: 12),
        Container(
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: const Color(0xFF0F172A),
            borderRadius: BorderRadius.circular(8),
          ),
          child: _results.isEmpty
              ? Text(
                  _running
                      ? 'Ejecutando pruebas unitarias...'
                      : 'Pulsa el botón para ejecutar en memoria los 5 tests unitarios '
                        'reales con el patrón Arrange -> Act -> Assert.',
                  style: const TextStyle(
                    color: Color(0xFF94A3B8),
                    fontFamily: 'monospace',
                    fontSize: 12,
                  ),
                )
              : Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: _results.map((r) {
                    return Padding(
                      padding: const EdgeInsets.only(bottom: 10),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            '${r.passed ? "✅ PASS" : "❌ FAIL"} · ${r.name}',
                            style: TextStyle(
                              color: r.passed
                                  ? const Color(0xFF4ADE80)
                                  : const Color(0xFFF87171),
                              fontFamily: 'monospace',
                              fontWeight: FontWeight.bold,
                              fontSize: 12,
                            ),
                          ),
                          Text(
                            '  Arrange: ${r.arrange}\n'
                            '  Act:     ${r.act}\n'
                            '  Assert:  ${r.assertDesc}',
                            style: const TextStyle(
                              color: Color(0xFFE2E8F0),
                              fontFamily: 'monospace',
                              fontSize: 11,
                              height: 1.35,
                            ),
                          ),
                        ],
                      ),
                    );
                  }).toList(),
                ),
        ),
      ],
    );
  }
}
