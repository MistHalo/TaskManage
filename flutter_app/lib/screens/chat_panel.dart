import 'dart:async';
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

class ChatPanel extends StatefulWidget {
  @override
  _ChatPanelState createState() => _ChatPanelState();
}

class _ChatPanelState extends State<ChatPanel> {
  final TextEditingController _messageController = TextEditingController();
  final List<Map<String, dynamic>> _messages = [];
  bool _isLoading = false;

  Future<void> _sendMessage(String message) async {
    if (message.isEmpty) return;

    setState(() {
      _messages.add({'sender': 'user', 'content': message});
      _isLoading = true;
    });

    try {
      final response = await http.post(
        Uri.parse('http://localhost:5000/chat'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'message': message}),
      );

      if (response.statusCode == 200) {
        final responseBody = response.body;
        final lines = responseBody.split('\n');

        for (var line in lines) {
          if (line.isEmpty) continue;
          try {
            final data = json.decode(line);
            setState(() {
              if (data['type'] == 'thinking' || data['type'] == 'tool_call') {
                _messages.add({'sender': 'agent', 'content': data['content'], 'type': data['type']});
              } else if (data['type'] == 'response') {
                _messages.add({'sender': 'agent', 'content': data['content']});
              }
            });
          } catch (e) {
            print('Error parsing SSE message: $e');
          }
        }
      } else {
        setState(() {
          _messages.add({'sender': 'agent', 'content': '服务器错误，请重试'});
        });
      }
    } catch (e) {
      setState(() {
        _messages.add({'sender': 'agent', 'content': '网络错误，请检查连接'});
      });
    } finally {
      setState(() {
        _isLoading = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Expanded(
          child: ListView.builder(
            itemCount: _messages.length,
            itemBuilder: (context, index) {
              final message = _messages[index];
              return Padding(
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                child: Align(
                  alignment: message['sender'] == 'user' ? Alignment.centerRight : Alignment.centerLeft,
                  child: Container(
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: message['sender'] == 'user' ? Colors.blue : Colors.grey[200],
                      borderRadius: BorderRadius.circular(16),
                    ),
                    child: Text(
                      message['content'],
                      style: TextStyle(
                        color: message['sender'] == 'user' ? Colors.white : Colors.black,
                      ),
                    ),
                  ),
                ),
              );
            },
          ),
        ),
        Padding(
          padding: const EdgeInsets.all(16),
          child: Row(
            children: [
              Expanded(
                child: TextField(
                  controller: _messageController,
                  decoration: InputDecoration(
                    hintText: '输入消息...',
                    border: OutlineInputBorder(
                      borderRadius: BorderRadius.circular(24),
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 12),
              ElevatedButton(
                onPressed: _isLoading ? null : () => _sendMessage(_messageController.text),
                child: _isLoading ? const CircularProgressIndicator() : const Text('发送'),
              ),
            ],
          ),
        ),
      ],
    );
  }
}
