import 'dart:io';
import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:dio/dio.dart';

class ApiService extends ChangeNotifier {
  static const String baseUrl = 'http://localhost:8000';
  final Dio _dio = Dio();
  
  bool _isLoading = false;
  String? _error;

  bool get isLoading => _isLoading;
  String? get error => _error;

  ApiService() {
    _dio.options.baseUrl = baseUrl;
    _dio.options.connectTimeout = const Duration(seconds: 30);
    _dio.options.receiveTimeout = const Duration(seconds: 30);
  }

  void _setLoading(bool loading) {
    _isLoading = loading;
    notifyListeners();
  }

  void _setError(String? error) {
    _error = error;
    notifyListeners();
  }

  // Health check
  Future<Map<String, dynamic>> healthCheck() async {
    try {
      _setLoading(true);
      _setError(null);
      
      final response = await _dio.get('/health');
      
      if (response.statusCode == 200) {
        return {
          'success': true,
          'data': response.data,
        };
      } else {
        return {
          'success': false,
          'message': 'Server error',
        };
      }
    } catch (e) {
      _setError('Server is not available');
      return {
        'success': false,
        'message': 'Server is not available',
      };
    } finally {
      _setLoading(false);
    }
  }

  // Upload syllabus file
  Future<Map<String, dynamic>> uploadSyllabus(File file) async {
    try {
      _setLoading(true);
      _setError(null);

      FormData formData = FormData.fromMap({
        'file': await MultipartFile.fromFile(
          file.path,
          filename: file.path.split('/').last,
        ),
      });

      final response = await _dio.post(
        '/upload-syllabus',
        data: formData,
        options: Options(
          headers: {
            'Content-Type': 'multipart/form-data',
          },
        ),
      );

      if (response.statusCode == 200) {
        return {
          'success': true,
          'data': response.data,
        };
      } else {
        return {
          'success': false,
          'message': 'Upload failed',
        };
      }
    } catch (e) {
      _setError('Upload failed: ${e.toString()}');
      return {
        'success': false,
        'message': 'Upload failed: ${e.toString()}',
      };
    } finally {
      _setLoading(false);
    }
  }

  // Define question paper pattern
  Future<Map<String, dynamic>> definePattern(Map<String, dynamic> pattern) async {
    try {
      _setLoading(true);
      _setError(null);

      final response = await _dio.post(
        '/define-pattern',
        data: pattern,
        options: Options(
          headers: {
            'Content-Type': 'application/json',
          },
        ),
      );

      if (response.statusCode == 200) {
        return {
          'success': true,
          'data': response.data,
        };
      } else {
        return {
          'success': false,
          'message': 'Pattern definition failed',
        };
      }
    } catch (e) {
      _setError('Pattern definition failed: ${e.toString()}');
      return {
        'success': false,
        'message': 'Pattern definition failed: ${e.toString()}',
      };
    } finally {
      _setLoading(false);
    }
  }

  // Generate question paper
  Future<Map<String, dynamic>> generateQuestionPaper(Map<String, dynamic> request) async {
    try {
      _setLoading(true);
      _setError(null);

      final response = await _dio.post(
        '/generate-question-paper',
        data: request,
        options: Options(
          headers: {
            'Content-Type': 'application/json',
          },
        ),
      );

      if (response.statusCode == 200) {
        return {
          'success': true,
          'data': response.data,
        };
      } else {
        return {
          'success': false,
          'message': 'Generation failed',
        };
      }
    } catch (e) {
      _setError('Generation failed: ${e.toString()}');
      return {
        'success': false,
        'message': 'Generation failed: ${e.toString()}',
      };
    } finally {
      _setLoading(false);
    }
  }

  // Download generated document
  Future<Map<String, dynamic>> downloadDocument(String filename) async {
    try {
      _setLoading(true);
      _setError(null);

      final response = await _dio.get(
        '/download/$filename',
        options: Options(
          responseType: ResponseType.bytes,
        ),
      );

      if (response.statusCode == 200) {
        return {
          'success': true,
          'data': response.data,
        };
      } else {
        return {
          'success': false,
          'message': 'Download failed',
        };
      }
    } catch (e) {
      _setError('Download failed: ${e.toString()}');
      return {
        'success': false,
        'message': 'Download failed: ${e.toString()}',
      };
    } finally {
      _setLoading(false);
    }
  }

  // Get suggested NLP models
  Future<Map<String, dynamic>> getSuggestedModels() async {
    try {
      _setLoading(true);
      _setError(null);

      final response = await _dio.get('/suggested-nlp-models');

      if (response.statusCode == 200) {
        return {
          'success': true,
          'data': response.data,
        };
      } else {
        return {
          'success': false,
          'message': 'Failed to get models',
        };
      }
    } catch (e) {
      _setError('Failed to get models: ${e.toString()}');
      return {
        'success': false,
        'message': 'Failed to get models: ${e.toString()}',
      };
    } finally {
      _setLoading(false);
    }
  }
}
