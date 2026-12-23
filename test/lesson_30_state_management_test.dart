import 'package:bloc_test/bloc_test.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:curso_web_flutter/lessons/30_gestion_de_estados_y_testing.dart';

void main() {
  group('Lección 30 · Pruebas Unitarias (Patrón 3 A: Arrange, Act, Assert)', () {
    test('Provider: ContadorProvider incrementa, reinicia y notifica', () {
      // Arrange
      final provider = ContadorProvider();
      var notifications = 0;
      provider.addListener(() => notifications++);

      // Act
      provider.incrementar();
      provider.incrementar();
      final valueAfterInc = provider.valor;
      provider.reiniciar();

      // Assert
      expect(valueAfterInc, 2);
      expect(provider.valor, 0);
      expect(notifications, 3);
      provider.dispose();
    });

    test('GetX: ContadorController actualiza su RxInt observable', () {
      // Arrange
      final controller = ContadorController();
      expect(controller.contador.value, 0);

      // Act
      controller.incrementar();
      controller.incrementar();
      final afterInc = controller.contador.value;
      controller.reiniciar();

      // Assert
      expect(afterInc, 2);
      expect(controller.contador.value, 0);
      controller.dispose();
    });

    test('Riverpod: contadorRiverpodProvider funciona aislado con ProviderContainer', () {
      // Arrange
      final container = ProviderContainer();
      addTearDown(container.dispose);
      expect(container.read(contadorRiverpodProvider), 0);

      // Act
      container.read(contadorRiverpodProvider.notifier).state++;
      container.read(contadorRiverpodProvider.notifier).state++;

      // Assert
      expect(container.read(contadorRiverpodProvider), 2);
    });

    blocTest<ContadorCubit, int>(
      'Cubit: ContadorCubit emite [1, 2, 0] tras incrementar x2 y reiniciar',
      build: () => ContadorCubit(),
      act: (cubit) => cubit
        ..incrementar()
        ..incrementar()
        ..reiniciar(),
      expect: () => const [1, 2, 0],
    );

    blocTest<ContadorBloc, int>(
      'BLoC: ContadorBloc emite [1, 2, 0] al despachar eventos',
      build: () => ContadorBloc(),
      act: (bloc) => bloc
        ..add(EventoIncrementar())
        ..add(EventoIncrementar())
        ..add(EventoReiniciar()),
      expect: () => const [1, 2, 0],
    );
  });

  group('Lección 30 · Widget Tests de Lab30GestionEstadosTesting', () {
    testWidgets('renderiza e interactúa con las 7 técnicas y ejecuta el runner 3 A', (tester) async {
      await tester.pumpWidget(
        const MaterialApp(
          home: Scaffold(body: Lab30GestionEstadosTesting()),
        ),
      );
      await tester.pumpAndSettle();

      expect(
        find.text('Laboratorio 30: Anexo — Gestión de Estados y Testing'),
        findsOneWidget,
      );

      final incrementKeys = <Key>[
        const Key('lab30_setstate_inc'),
        const Key('lab30_inherited_inc'),
        const Key('lab30_provider_inc'),
        const Key('lab30_getx_inc'),
        const Key('lab30_riverpod_inc'),
        const Key('lab30_cubit_inc'),
        const Key('lab30_bloc_inc'),
      ];

      for (final buttonKey in incrementKeys) {
        final finder = find.byKey(buttonKey);
        await tester.scrollUntilVisible(
          finder,
          250,
          scrollable: find.byType(Scrollable).first,
        );
        await tester.tap(finder);
        await tester.pumpAndSettle();
      }

      // Verificamos que al menos el último bloque incrementado muestra Contador: 1
      expect(find.text('Contador: 1'), findsWidgets);

      // Ejecutamos el Runner Visual de Unit Tests (3 A)
      final runTestsFinder = find.byKey(const Key('lab30_run_unit_tests'));
      await tester.scrollUntilVisible(
        runTestsFinder,
        250,
        scrollable: find.byType(Scrollable).first,
      );
      await tester.ensureVisible(runTestsFinder);
      await tester.pumpAndSettle();
      await tester.runAsync(() async {
        await tester.tap(runTestsFinder);
        await Future<void>.delayed(const Duration(milliseconds: 50));
      });
      await tester.pumpAndSettle();

      expect(find.text('5 / 5 PASS'), findsOneWidget);
    });
  });
}
