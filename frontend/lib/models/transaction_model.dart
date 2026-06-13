class Transaction {
  final int? id;
  final String type;
  final double amount;
  final String category;
  final String? subcategory;
  final String? merchant;
  final String? description;
  final String? notes;
  final double? latitude;
  final double? longitude;
  final String? locationName;
  final String paymentMethod;
  final DateTime transactionDate;
  final double? balanceAfter;
  final bool? hasReceipt;
  final String? receiptUrl;
  
  Transaction({
    this.id,
    required this.type,
    required this.amount,
    required this.category,
    this.subcategory,
    this.merchant,
    this.description,
    this.notes,
    this.latitude,
    this.longitude,
    this.locationName,
    this.paymentMethod = 'cash',
    required this.transactionDate,
    this.balanceAfter,
    this.hasReceipt,
    this.receiptUrl,
  });
  
  factory Transaction.fromJson(Map<String, dynamic> json) {
    return Transaction(
      id: json['id'],
      type: json['type'],
      amount: json['amount'].toDouble(),
      category: json['category'],
      subcategory: json['subcategory'],
      merchant: json['merchant'],
      description: json['description'],
      notes: json['notes'],
      latitude: json['latitude']?.toDouble(),
      longitude: json['longitude']?.toDouble(),
      locationName: json['location_name'],
      paymentMethod: json['payment_method'] ?? 'cash',
      transactionDate: DateTime.parse(json['transaction_date']),
      balanceAfter: json['balance_after']?.toDouble(),
      hasReceipt: json['has_receipt'],
      receiptUrl: json['receipt_url'],
    );
  }
  
  Map<String, dynamic> toJson() {
    return {
      'type': type,
      'amount': amount,
      'category': category,
      'subcategory': subcategory,
      'merchant': merchant,
      'description': description,
      'notes': notes,
      'latitude': latitude,
      'longitude': longitude,
      'location_name': locationName,
      'payment_method': paymentMethod,
      'transaction_date': transactionDate.toIso8601String(),
    };
  }
}
