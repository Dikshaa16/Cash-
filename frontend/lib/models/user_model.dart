class User {
  final int id;
  final String email;
  final String username;
  final String? fullName;
  final String? phone;
  final bool isActive;
  final double currentBalance;
  final String currency;
  final String language;
  final String theme;
  final DateTime createdAt;
  
  User({
    required this.id,
    required this.email,
    required this.username,
    this.fullName,
    this.phone,
    required this.isActive,
    required this.currentBalance,
    required this.currency,
    required this.language,
    required this.theme,
    required this.createdAt,
  });
  
  factory User.fromJson(Map<String, dynamic> json) {
    return User(
      id: json['id'],
      email: json['email'],
      username: json['username'],
      fullName: json['full_name'],
      phone: json['phone'],
      isActive: json['is_active'],
      currentBalance: json['current_balance'].toDouble(),
      currency: json['currency'],
      language: json['language'],
      theme: json['theme'],
      createdAt: DateTime.parse(json['created_at']),
    );
  }
  
  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'email': email,
      'username': username,
      'full_name': fullName,
      'phone': phone,
      'is_active': isActive,
      'current_balance': currentBalance,
      'currency': currency,
      'language': language,
      'theme': theme,
      'created_at': createdAt.toIso8601String(),
    };
  }
}
