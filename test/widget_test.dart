import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:intl/date_symbol_data_local.dart';
import 'package:provider/provider.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:curso_web_flutter/lessons/21_internacionalizacion.dart';
import 'package:curso_web_flutter/main.dart';
import 'package:curso_web_flutter/models/lesson_model.dart';
import 'package:curso_web_flutter/models/lesson_registry.dart';
import 'package:curso_web_flutter/providers/notebook_provider.dart';

void main() {
  setUpAll(() async {
    await initializeDateFormatting();
  });

  setUp(() {
    SharedPreferences.setMockInitialValues({});
  });

  group('Lesson & Registry', () {
    test('extractTitleFromMarkdown extrae el encabezado H1 con tildes', () {
      const md = '# Introducción a Widgets Básicos en Flutter\n\nTexto...';
      final title = Lesson.extractTitleFromMarkdown(md, 'Fallback');
      expect(title, 'Introducción a Widgets Básicos en Flutter');
    });

    test('extractTitleFromMarkdown usa fallback si no hay H1', () {
      const md = '## Solo subtítulo\nTexto sin H1';
      final title = Lesson.extractTitleFromMarkdown(md, 'Lección 01');
      expect(title, 'Lección 01');
    });

    test('lessonRegistry contiene las 30 lecciones (01 a 30)', () {
      expect(lessonRegistry.length, 30);
      for (int i = 1; i <= 30; i++) {
        final key = i.toString().padLeft(2, '0');
        expect(
          lessonRegistry.containsKey(key),
          isTrue,
          reason: 'Falta la lección $key en lessonRegistry',
        );
      }
    });
  });

  group('NotebookProvider', () {
    test('toggleDarkMode alterna ThemeMode y selectLesson usa contenido en memoria', () async {
      final provider = NotebookProvider(autoLoad: false);
      expect(provider.themeMode, ThemeMode.light);
      expect(provider.isDarkMode, isFalse);

      await provider.toggleDarkMode(true);
      expect(provider.themeMode, ThemeMode.dark);
      expect(provider.isDarkMode, isTrue);

      final sampleLesson = Lesson(
        id: '01',
        title: 'Prueba',
        markdownPath: 'assets/markdown/01_test.md',
        liveWidget: const SizedBox.shrink(),
        content: '# Contenido precargado',
        labCode: 'void main() {}',
      );
      await provider.selectLesson(sampleLesson);
      expect(provider.selectedLesson, sampleLesson);
      expect(provider.markdownContent, '# Contenido precargado');
    });
  });

  group('Widgets & Regresión', () {
    testWidgets('Lab21Internacionalizacion renderiza fechas regionales sin lanzar LocaleDataException', (tester) async {
      await tester.pumpWidget(
        const MaterialApp(
          home: Scaffold(body: Lab21Internacionalizacion()),
        ),
      );
      await tester.pumpAndSettle();

      expect(find.textContaining('Laboratorio 21'), findsOneWidget);
      expect(find.textContaining('España (es_ES)'), findsOneWidget);
    });

    testWidgets('FlutterNotebookApp arranca con el nuevo título y modo oscuro global', (tester) async {
      final provider = NotebookProvider(autoLoad: false);
      await tester.pumpWidget(
        ChangeNotifierProvider<NotebookProvider>.value(
          value: provider,
          child: const FlutterNotebookApp(),
        ),
      );
      await tester.pump();

      final app = tester.widget<MaterialApp>(find.byType(MaterialApp));
      expect(app.title, 'Curso de Programación en Flutter');
      expect(app.themeMode, ThemeMode.light);

      await provider.toggleDarkMode(true);
      await tester.pump();

      final updatedApp = tester.widget<MaterialApp>(find.byType(MaterialApp));
      expect(updatedApp.themeMode, ThemeMode.dark);
    });
  });
}
