# 🤖 Grok Chatbot

A powerful Python chatbot that integrates with the Grok AI API from xAI, featuring conversation management, multiple models, and a modern console interface.

## 🚀 Features

- **🤖 Grok AI Integration**: Connect to xAI's Grok models
- **💬 Conversation Management**: Create, manage, and track conversations
- **📚 History Tracking**: View and save conversation history
- **🔄 Multiple Models**: Switch between different Grok model versions
- **💾 Save/Load**: Save conversations to JSON files and load them later
- **🎯 Command System**: Built-in commands for easy navigation
- **✨ Modern Interface**: Beautiful console interface with emojis and formatting

## 🛠️ Requirements

- Python 3.7 or higher
- Grok API key from xAI
- Internet connection

## 📦 Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements_grok.txt
   ```

2. **Get your Grok API key:**
   - Visit [xAI's website](https://x.ai/) or their developer portal
   - Sign up for API access
   - Generate your API key

3. **Run the chatbot:**
   ```bash
   python grok_chatbot.py
   ```

## 🎯 How to Use

### Starting the Chatbot

1. Run the script: `python grok_chatbot.py`
2. Enter your Grok API key when prompted
3. Start chatting with Grok!

### Basic Chat

Simply type your message and press Enter. Grok will respond with AI-generated content.

### Available Commands

| Command | Description |
|---------|-------------|
| `/help` | Show help information |
| `/history` | Display conversation history |
| `/save` | Save current conversation to file |
| `/load <filename>` | Load conversation from file |
| `/new` | Start a new conversation |
| `/model` | Change Grok model |
| `/list` | List all conversations |
| `/quit` | Exit the chatbot |

## 🤖 Grok Models

The chatbot supports multiple Grok model versions:

- **grok-beta**: Default model, balanced performance
- **grok-beta-2**: Enhanced version with improved capabilities
- **grok-beta-3**: Latest version with advanced features

## 💬 Conversation Management

### Creating Conversations
- New conversations are automatically created when you start chatting
- Each conversation gets a unique ID for tracking

### Saving Conversations
- Use `/save` to save your current conversation
- Files are saved as JSON with timestamps
- Format: `grok_conversation_YYYYMMDD_HHMMSS.json`

### Loading Conversations
- Use `/load <filename>` to restore previous conversations
- Maintains full conversation history and context

## 📊 Features in Detail

### Conversation History
- Tracks all messages with timestamps
- Shows user and assistant roles
- Accessible via `/history` command

### Model Switching
- Change models mid-conversation
- Each model may provide different response styles
- Use `/model` to switch between available models

### Error Handling
- Robust error handling for API failures
- Clear error messages and recovery options
- Graceful fallbacks for network issues

## 🔧 Configuration

### API Endpoint
The chatbot uses the official xAI API endpoint:
```
https://api.x.ai/v1
```

### Headers
All requests include:
- Authorization: Bearer token with your API key
- Content-Type: application/json

## 📝 Example Usage

```
🤖 GROK CHATBOT SETUP
========================================
Enter your Grok API key: your_api_key_here

🚀 Starting Grok Chatbot...

======================================================================
🤖  GROK CHATBOT  🚀
======================================================================
📅 Session: 2024-01-15 14:30:25
💬 Messages: 0
🆔 Conversation ID: New
======================================================================

💬 You: Hello, what can you help me with?

🤔 Grok is thinking...

🤖 Grok: Hello! I'm Grok, an AI assistant that can help you with a wide variety of tasks. I can assist with:

• Answering questions and providing information
• Writing and editing content
• Problem-solving and analysis
• Creative tasks like brainstorming
• Code review and programming help
• And much more!

What would you like to work on today?

--------------------------------------------------------------
Press Enter to continue...
```

## 🚨 Troubleshooting

### Common Issues

1. **API Key Error**
   - Ensure your API key is correct
   - Check if your API key has expired
   - Verify you have access to Grok API

2. **Network Errors**
   - Check your internet connection
   - Verify the xAI API is accessible
   - Try again later if it's a temporary issue

3. **Model Not Available**
   - Some models may not be available in your region
   - Try switching to a different model
   - Check xAI's status page for updates

### Error Messages

- **401 Unauthorized**: Invalid or expired API key
- **403 Forbidden**: Insufficient permissions
- **429 Too Many Requests**: Rate limit exceeded
- **500 Internal Server Error**: xAI server issue

## 🔒 Security Notes

- **Never share your API key** publicly
- **Keep your API key secure** and don't commit it to version control
- **Monitor your API usage** to avoid unexpected charges
- **Use environment variables** for production deployments

## 🚀 Advanced Usage

### Environment Variables
Set your API key as an environment variable:
```bash
export GROK_API_KEY="your_api_key_here"
```

### Custom Models
Modify the `change_model()` method to add support for additional models.

### Streaming Responses
Enable streaming by setting `"stream": True` in the `send_message()` method.

## 📚 API Reference

The chatbot implements the following xAI API endpoints:

- `POST /conversations` - Create new conversation
- `POST /conversations/{id}/messages` - Send message
- `GET /conversations/{id}/messages` - Get conversation history
- `GET /conversations` - List all conversations

## 🤝 Contributing

Feel free to contribute improvements:
- Bug fixes
- New features
- Documentation updates
- Performance optimizations

## 📄 License

This project is open source. Please check xAI's terms of service for API usage.

## 🆘 Support

For issues with:
- **This chatbot**: Check the troubleshooting section
- **Grok API**: Contact xAI support
- **xAI services**: Visit [x.ai](https://x.ai)

---

**Happy chatting with Grok! 🚀🤖**
