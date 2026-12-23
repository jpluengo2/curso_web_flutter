import 'package:flutter/material.dart';
import 'package:flutter/services.dart' show AssetManifest, rootBundle;
import 'lesson_registry.dart';

class Lesson {
  final String id;
  final String title;
  final String markdownPath;
  final Widget liveWidget;
  final String content;
  final String labCode;

  Lesson({
    required this.id,
    required this.title,
    required this.markdownPath,
    required this.liveWidget,
    required this.content,
    required this.labCode,
  });

  /// Extrae un título legible con tildes desde el primer encabezado `# H1` del Markdown.
  /// Si no existe encabezado H1, devuelve [fallbackTitle].
  static String extractTitleFromMarkdown(
    String markdownContent,
    String fallbackTitle,
  ) {
    final h1Match = RegExp(
      r'^\s*#\s+(.+?)\s*$',
      multiLine: true,
    ).firstMatch(markdownContent);

    if (h1Match != null) {
      final cleaned = h1Match
          .group(1)!
          .replaceAll(RegExp(r'\s*#+\s*$'), '')
          .replaceAll('**', '')
          .replaceAll('`', '')
          .trim();
      if (cleaned.isNotEmpty) {
        return cleaned;
      }
    }
    return fallbackTitle;
  }

  static Future<List<Lesson>> loadAllLessons() async {
    try {
      WidgetsFlutterBinding.ensureInitialized();
      final AssetManifest manifest =
          await AssetManifest.loadFromAssetBundle(rootBundle);
      final List<String> allAssets = manifest.listAssets();

      final List<String> markdownPaths = allAssets
          .where(
            (String key) =>
                key.toLowerCase().contains('markdown') &&
                key.toLowerCase().endsWith('.md'),
          )
          .toList();

      final List<String> dartPaths = allAssets
          .where(
            (String key) =>
                key.toLowerCase().startsWith('lib/lessons/') &&
                key.toLowerCase().endsWith('.dart'),
          )
          .toList();

      if (markdownPaths.isEmpty) {
        throw Exception(
          'No se encontraron archivos .md en la carpeta "assets/markdown/".',
        );
      }

      markdownPaths.sort();
      final List<Lesson> loadedLessons = [];

      for (final String path in markdownPaths) {
        final String fileName = path.split('/').last;
        final String nameWithoutExt =
            fileName.replaceAll(RegExp(r'\.md$', caseSensitive: false), '');
        final List<String> parts = nameWithoutExt.split('_');

        if (parts.isNotEmpty) {
          final String id = parts[0];

          String fallbackTitle = 'Lección $id';
          if (parts.length >= 2) {
            final String rawTitle = parts.sublist(1).join(' ');
            fallbackTitle =
                rawTitle[0].toUpperCase() + rawTitle.substring(1);
          }

          final Widget widget = lessonRegistry[id] ??
              const Center(
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Icon(Icons.construction, size: 50, color: Colors.grey),
                    SizedBox(height: 10),
                    Text(
                      'Laboratorio en construcción...',
                      style: TextStyle(
                        color: Colors.grey,
                        fontStyle: FontStyle.italic,
                      ),
                    ),
                  ],
                ),
              );

          final String fileContent = await rootBundle.loadString(path);
          final String title =
              extractTitleFromMarkdown(fileContent, fallbackTitle);

          String sourceCode =
              'Código fuente no disponible para este laboratorio.';
          try {
            final dartFilePath = dartPaths
                .firstWhere((p) => p.split('/').last.startsWith('${id}_'));
            sourceCode = await rootBundle.loadString(dartFilePath);
          } catch (_) {
            // Si no existe el .dart correspondiente, mantenemos el texto por defecto.
          }

          loadedLessons.add(
            Lesson(
              id: id,
              title: title,
              markdownPath: path,
              liveWidget: widget,
              content: fileContent,
              labCode: sourceCode,
            ),
          );
        }
      }
      return loadedLessons;
    } catch (e) {
      debugPrint('Error crítico cargando las lecciones: $e');
      rethrow;
    }
  }
}
