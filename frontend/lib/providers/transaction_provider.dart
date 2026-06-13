import 'package:flutter/material.dart';
import 'package:hive/hive.dart';
import '../models/transaction_model.dart';
import '../services/api_service.dart';

class TransactionProvider extends ChangeNotifier {
  final ApiService _apiService = ApiService();
  final Box _transactionBox = Hive.box('transactions');
  
  List<Transaction> _transactions = [];
  bool _isLoading = false;
  double _currentBalance = 0.0;
  
  List<Transaction> get transactions => _transactions;
  bool get isLoading => _isLoading;
  double get currentBalance => _currentBalance;
  
  Future<void> fetchTransactions(String token) async {
    _isLoading = true;
    notifyListeners();
    
    try {
      // Try to load from cache first
      final cachedData = _transactionBox.get('transactions_list');
      if (cachedData != null) {
        _transactions = (cachedData as List)
            .map((e) => Transaction.fromJson(Map<String, dynamic>.from(e)))
            .toList();
        notifyListeners();
      }
      
      // Fetch from API
      final data = await _apiService.getTransactions(token);
      _transactions = (data as List)
          .map((e) => Transaction.fromJson(e))
          .toList();
      
      // Cache the data
      await _transactionBox.put('transactions_list', 
          _transactions.map((e) => e.toJson()).toList());
      
      _isLoading = false;
      notifyListeners();
    } catch (e) {
      _isLoading = false;
      notifyListeners();
      print('Error fetching transactions: $e');
    }
  }
  
  Future<bool> addTransaction(String token, Transaction transaction) async {
    try {
      final data = await _apiService.createTransaction(token, transaction.toJson());
      final newTransaction = Transaction.fromJson(data);
      
      _transactions.insert(0, newTransaction);
      _currentBalance = newTransaction.balanceAfter ?? _currentBalance;
      
      notifyListeners();
      return true;
    } catch (e) {
      print('Error adding transaction: $e');
      return false;
    }
  }
  
  Future<bool> deleteTransaction(String token, int id) async {
    try {
      await _apiService.deleteTransaction(token, id);
      _transactions.removeWhere((t) => t.id == id);
      notifyListeners();
      return true;
    } catch (e) {
      print('Error deleting transaction: $e');
      return false;
    }
  }
  
  List<Transaction> getRecentTransactions({int limit = 10}) {
    return _transactions.take(limit).toList();
  }
  
  double getTotalIncome() {
    return _transactions
        .where((t) => t.type == 'income' || t.type == 'atm_deposit')
        .fold(0.0, (sum, t) => sum + t.amount);
  }
  
  double getTotalExpense() {
    return _transactions
        .where((t) => t.type == 'expense' || t.type == 'atm_withdrawal')
        .fold(0.0, (sum, t) => sum + t.amount);
  }
  
  Map<String, double> getCategoryBreakdown() {
    final Map<String, double> breakdown = {};
    
    for (var transaction in _transactions) {
      if (transaction.type == 'expense') {
        breakdown[transaction.category] = 
            (breakdown[transaction.category] ?? 0) + transaction.amount;
      }
    }
    
    return breakdown;
  }
}
