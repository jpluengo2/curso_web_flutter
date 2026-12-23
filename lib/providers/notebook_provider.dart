import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:curso_web_flutter/models/lesson_model.dart';
import 'package:curso_web_flutter/models/lesson_registry.dart';

/// Gestiona el estado global de la aplicación del curso.
///
/// Responsabilidades:
/// - Cargar y mantener la lista de lecciones y su contenido precargado.
/// - Mantener la lección actualmente seleccionada.
/// - Gestionar y persistir el modo de tema (claro / oscuro) a nivel global.
class NotebookProvider extends ChangeNotifier {
  static const String _darkModePrefKey = 'curso_flutter_dark_mode';

  // --- ESTADO INTERNO ---
  List<Lesson> _lessons = [];
  Lesson? _selectedLesson;
  String _markdownContent = '### Selecciona una lección para empezar';
  ThemeMode _themeMode = ThemeMode.light;

  // --- ESTADO DE LA CARGA ---
  bool _isInitialLoading = true;
  bool _isContentLoading = false;
  String? _error;

  // --- GETTERS PÚBLICOS ---
  List<Lesson> get lessons => _lessons;
  Lesson? get selectedLesson => _selectedLesson;
  String get markdownContent => _markdownContent;
  ThemeMode get themeMode => _themeMode;
  bool get isDarkMode => _themeMode == ThemeMode.dark;
  bool get isInitialLoading => _isInitialLoading;
  bool get isContentLoading => _isContentLoading;
  String? get error => _error;

  /// Devuelve el widget del laboratorio correspondiente a la lección seleccionada.
  Widget get selectedLabWidget {
    return _selectedLesson?.liveWidget ?? defaultPlaceholder;
  }

  /// Constructor: inicia la carga de preferencias y lecciones.
  NotebookProvider({bool autoLoad = true}) {
    if (autoLoad) {
      _initialize();
    } else {
      _isInitialLoading = false;
    }
  }

  Future<void> _initialize() async {
    await _loadThemePreference();
    await _loadInitialLessons();
  }

  Future<void> _loadThemePreference() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      final savedDark = prefs.getBool(_darkModePrefKey);
      if (savedDark != null) {
        _themeMode = savedDark ? ThemeMode.dark : ThemeMode.light;
      }
    } catch (_) {
      // En entornos sin almacenamiento persistente disponible se mantiene el valor por defecto.
    }
  }

  Future<void> _loadInitialLessons() async {
    try {
      _lessons = await Lesson.loadAllLessons();
      if (_lessons.isNotEmpty) {
        await selectLesson(_lessons.first);
      }
    } catch (e) {
      _error = e.toString();
    } finally {
      _isInitialLoading = false;
      notifyListeners();
    }
  }

  /// Selecciona una lección usando el contenido Markdown ya precargado en memoria.
  Future<void> selectLesson(Lesson lesson) async {
    if (_selectedLesson == lesson && !_isInitialLoading) return;

    _selectedLesson = lesson;
    _isContentLoading = false;
    _markdownContent = lesson.content.isNotEmpty
        ? lesson.content
        : '### Contenido no disponible para esta lección.';
    notifyListeners();
  }

  /// Alterna entre tema claro y tema oscuro de forma global y persiste la preferencia.
  Future<void> toggleDarkMode(bool isDark) async {
    final nextMode = isDark ? ThemeMode.dark : ThemeMode.light;
    if (_themeMode == nextMode) return;

    _themeMode = nextMode;
    notifyListeners();

    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setBool(_darkModePrefKey, isDark);
    } catch (_) {
      // Ignoramos errores de persistencia sin bloquear el cambio visual de tema.
    }
  }
}
