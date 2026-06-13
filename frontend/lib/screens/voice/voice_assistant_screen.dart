import 'package:flutter/material.dart';
import 'package:speech_to_text/speech_to_text.dart' as stt;
import '../../utils/app_theme.dart';

class VoiceAssistantScreen extends StatefulWidget {
  const VoiceAssistantScreen({Key? key}) : super(key: key);

  @override
  State<VoiceAssistantScreen> createState() => _VoiceAssistantScreenState();
}

class _VoiceAssistantScreenState extends State<VoiceAssistantScreen>
    with SingleTickerProviderStateMixin {
  late stt.SpeechToText _speech;
  bool _isListening = false;
  String _text = 'Tap the microphone to start...';
  late AnimationController _animationController;
  late Animation<double> _animation;
  
  final List<String> _languages = [
    'en-US',  // English
    'hi-IN',  // Hindi
    'pa-IN',  // Punjabi
    'ta-IN',  // Tamil
    'te-IN',  // Telugu
    'bn-IN',  // Bengali
    'mr-IN',  // Marathi
    'gu-IN',  // Gujarati
    'kn-IN',  // Kannada
    'ml-IN',  // Malayalam
  ];
  
  String _selectedLanguage = 'en-US';

  @override
  void initState() {
    super.initState();
    _speech = stt.SpeechToText();
    
    _animationController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 1500),
    )..repeat(reverse: true);
    
    _animation = Tween<double>(begin: 1.0, end: 1.3).animate(
      CurvedAnimation(parent: _animationController, curve: Curves.easeInOut),
    );
  }

  @override
  void dispose() {
    _animationController.dispose();
    super.dispose();
  }

  void _listen() async {
    if (!_isListening) {
      bool available = await _speech.initialize(
        onStatus: (status) => print('Status: $status'),
        onError: (error) => print('Error: $error'),
      );
      
      if (available) {
        setState(() => _isListening = true);
        _speech.listen(
          onResult: (result) {
            setState(() {
              _text = result.recognizedWords;
            });
          },
          localeId: _selectedLanguage,
        );
      }
    } else {
      setState(() => _isListening = false);
      _speech.stop();
      
      // Process the voice input
      if (_text.isNotEmpty && _text != 'Tap the microphone to start...') {
        _processVoiceCommand(_text);
      }
    }
  }

  void _processVoiceCommand(String command) {
    // This would call the API to process voice to transaction
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        backgroundColor: AppTheme.surfaceColor,
        title: const Text(
          'Processing Voice Command',
          style: TextStyle(color: Colors.white),
        ),
        content: Text(
          'Command: $command\n\nThis will be processed by AI to create a transaction.',
          style: const TextStyle(color: Colors.white70),
        ),
        actions: [
          TextButton(
            onPressed: () {
              Navigator.pop(context);
              setState(() {
                _text = 'Tap the microphone to start...';
              });
            },
            child: const Text('Close', style: TextStyle(color: AppTheme.primaryColor)),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            colors: [
              AppTheme.backgroundColor,
              AppTheme.surfaceColor,
            ],
          ),
        ),
        child: SafeArea(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Column(
              children: [
                const Text(
                  'Voice Assistant',
                  style: TextStyle(
                    fontSize: 28,
                    fontWeight: FontWeight.bold,
                    color: Colors.white,
                  ),
                ),
                const SizedBox(height: 10),
                Text(
                  'Say "Hi CashSathi" followed by your command',
                  style: TextStyle(
                    fontSize: 14,
                    color: Colors.white.withOpacity(0.7),
                  ),
                  textAlign: TextAlign.center,
                ),
                
                const SizedBox(height: 40),
                
                // Language Selector
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                  decoration: AppTheme.glassDecoration(),
                  child: DropdownButton<String>(
                    value: _selectedLanguage,
                    dropdownColor: AppTheme.surfaceColor,
                    style: const TextStyle(color: Colors.white),
                    underline: Container(),
                    isExpanded: true,
                    items: _languages.map((String language) {
                      return DropdownMenuItem<String>(
                        value: language,
                        child: Text(_getLanguageName(language)),
                      );
                    }).toList(),
                    onChanged: (String? newValue) {
                      if (newValue != null) {
                        setState(() {
                          _selectedLanguage = newValue;
                        });
                      }
                    },
                  ),
                ),
                
                const Spacer(),
                
                // Voice Animation
                Center(
                  child: AnimatedBuilder(
                    animation: _animation,
                    builder: (context, child) {
                      return Transform.scale(
                        scale: _isListening ? _animation.value : 1.0,
                        child: GestureDetector(
                          onTap: _listen,
                          child: Container(
                            width: 200,
                            height: 200,
                            decoration: BoxDecoration(
                              shape: BoxShape.circle,
                              gradient: LinearGradient(
                                colors: _isListening
                                    ? [AppTheme.secondaryColor, AppTheme.primaryColor]
                                    : [AppTheme.primaryColor, AppTheme.gradientEnd],
                              ),
                              boxShadow: [
                                BoxShadow(
                                  color: (_isListening ? AppTheme.secondaryColor : AppTheme.primaryColor)
                                      .withOpacity(0.5),
                                  blurRadius: 30,
                                  spreadRadius: 10,
                                ),
                              ],
                            ),
                            child: Icon(
                              _isListening ? Icons.mic : Icons.mic_none,
                              size: 80,
                              color: Colors.white,
                            ),
                          ),
                        ),
                      );
                    },
                  ),
                ),
                
                const Spacer(),
                
                // Transcribed Text
                Container(
                  width: double.infinity,
                  padding: const EdgeInsets.all(20),
                  decoration: AppTheme.glassDecoration(),
                  child: Column(
                    children: [
                      Icon(
                        Icons.format_quote,
                        color: AppTheme.primaryColor.withOpacity(0.5),
                        size: 30,
                      ),
                      const SizedBox(height: 10),
                      Text(
                        _text,
                        style: const TextStyle(
                          color: Colors.white,
                          fontSize: 16,
                        ),
                        textAlign: TextAlign.center,
                      ),
                    ],
                  ),
                ),
                
                const SizedBox(height: 20),
                
                // Examples
                Container(
                  padding: const EdgeInsets.all(16),
                  decoration: AppTheme.glassDecoration(opacity: 0.05),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Try saying:',
                        style: TextStyle(
                          color: Colors.white.withOpacity(0.7),
                          fontSize: 12,
                        ),
                      ),
                      const SizedBox(height: 8),
                      _buildExampleChip('I spent 200 on food'),
                      _buildExampleChip('Add 5000 cash received'),
                      _buildExampleChip('I withdrew 3000 from ATM'),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _buildExampleChip(String text) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 6),
      child: Row(
        children: [
          Icon(Icons.circle, size: 6, color: AppTheme.primaryColor.withOpacity(0.5)),
          const SizedBox(width: 8),
          Text(
            text,
            style: TextStyle(
              color: Colors.white.withOpacity(0.6),
              fontSize: 12,
            ),
          ),
        ],
      ),
    );
  }

  String _getLanguageName(String code) {
    switch (code) {
      case 'en-US': return '🇺🇸 English';
      case 'hi-IN': return '🇮🇳 Hindi';
      case 'pa-IN': return '🇮🇳 Punjabi';
      case 'ta-IN': return '🇮🇳 Tamil';
      case 'te-IN': return '🇮🇳 Telugu';
      case 'bn-IN': return '🇮🇳 Bengali';
      case 'mr-IN': return '🇮🇳 Marathi';
      case 'gu-IN': return '🇮🇳 Gujarati';
      case 'kn-IN': return '🇮🇳 Kannada';
      case 'ml-IN': return '🇮🇳 Malayalam';
      default: return code;
    }
  }
}
