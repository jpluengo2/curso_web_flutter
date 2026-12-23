import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:intl/date_symbol_data_local.dart';
import 'package:provider/provider.dart';

import 'package:curso_web_flutter/config/app_scroll_behavior.dart';
import 'package:curso_web_flutter/config/app_theme.dart';
import 'package:curso_web_flutter/providers/notebook_provider.dart';
import 'ui/pages/home_page.dart';

Future<void> main() async {
  // Asegura que los bindings de Flutter estén inicializados antes de operaciones asíncronas.
  WidgetsFlutterBinding.ensureInitialized();

  // Inicializa los datos regionales de fechas para intl (requerido por Lab 21).
  await initializeDateFormatting();

  // Captura errores del framework Flutter.
  FlutterError.onError = (details) {
    FlutterError.presentError(details);
    if (kDebugMode) {
      debugPrint('FlutterError.onError: ${details.exception}');
    }
  };

  // Captura errores asíncronos de Dart no atrapados por el framework.
  PlatformDispatcher.instance.onError = (error, stack) {
    if (kDebugMode) {
      debugPrint('PlatformDispatcher.onError: $error');
    }
    return true;
  };

  runApp(
    ChangeNotifierProvider(
      create: (_) => NotebookProvider(),
      child: const FlutterNotebookApp(),
    ),
  );
}

class FlutterNotebookApp extends StatelessWidget {
  const FlutterNotebookApp({super.key});

  @override
  Widget build(BuildContext context) {
    final themeMode = context.select<NotebookProvider, ThemeMode>(
      (provider) => provider.themeMode,
    );

    return MaterialApp(
      title: 'Curso de Programación en Flutter',
      debugShowCheckedModeBanner: false,
      scrollBehavior: MyCustomScrollBehavior(),
      localizationsDelegates: const [
        GlobalMaterialLocalizations.delegate,
        GlobalWidgetsLocalizations.delegate,
        GlobalCupertinoLocalizations.delegate,
      ],
      supportedLocales: const [
        Locale('es', 'ES'),
        Locale('en', 'US'),
        Locale('en', 'GB'),
        Locale('fr', 'FR'),
        Locale('ja', 'JP'),
      ],
      theme: AppTheme.lightTheme,
      darkTheme: AppTheme.darkTheme,
      themeMode: themeMode,
      home: const NotebookHomePage(),
    );
  }
}
