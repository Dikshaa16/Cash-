import 'package:flutter/material.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import '../services/api_service.dart';
import '../models/user_model.dart';

class AuthProvider extends ChangeNotifier {
  final ApiService _apiService = ApiService();
  final FlutterSecureStorage _storage = const FlutterSecureStorage();
  
  User? _user;
  String? _token;
  bool _isAuthenticated = false;
  bool _isLoading = false;
  
  User? get user => _user;
  bool get isAuthenticated => _isAuthenticated;
  bool get isLoading => _isLoading;
  
  AuthProvider() {
    _loadToken();
  }
  
  Future<void> _loadToken() async {
    _token = await _storage.read(key: 'auth_token');
    if (_token != null) {
      _isAuthenticated = true;
      await fetchUser();
    }
    notifyListeners();
  }
  
  Future<bool> login(String username, String password) async {
    _isLoading = true;
    notifyListeners();
    
    try {
      final response = await _apiService.login(username, password);
      _token = response['access_token'];
      await _storage.write(key: 'auth_token', value: _token);
      _isAuthenticated = true;
      
      await fetchUser();
      
      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }
  
  Future<bool> register({
    required String email,
    required String username,
    required String password,
    String? fullName,
    String? phone,
  }) async {
    _isLoading = true;
    notifyListeners();
    
    try {
      await _apiService.register(
        email: email,
        username: username,
        password: password,
        fullName: fullName,
        phone: phone,
      );
      
      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }
  
  Future<void> fetchUser() async {
    if (_token == null) return;
    
    try {
      final userData = await _apiService.getCurrentUser(_token!);
      _user = User.fromJson(userData);
      notifyListeners();
    } catch (e) {
      print('Error fetching user: $e');
    }
  }
  
  Future<void> logout() async {
    await _storage.delete(key: 'auth_token');
    _token = null;
    _user = null;
    _isAuthenticated = false;
    notifyListeners();
  }
  
  String? getToken() => _token;
}
