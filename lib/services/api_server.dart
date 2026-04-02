import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:flutter/foundation.dart'; // مهم

class ApiService {

  static String get baseUrl {
    if (kIsWeb) {
      return "https://zekkoapp-production.up.railway.app"; // Web
    } else {
      return "https://zekkoapp-production.up.railway.app"; // Emulator
    }
  }

  static Future<String> scanLink(String url) async {
    try {
      final response = await http.post(
        Uri.parse("$baseUrl/scan"),
        headers: {"Content-Type": "application/json"},
        body: jsonEncode({"url": url}),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        return data["result"];
      } else {
        return "Server Error ⚠️";
      }
    } catch (e) {
      return "Connection Failed ❌";
    }
  }
}