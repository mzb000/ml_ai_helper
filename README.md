# 🤖 ML/AI Learning Assistant

An intelligent AI-powered tutor for Data Science, Machine Learning, and AI topics. Built with Flask, OpenAI ChatGPT API, and featuring a stunning dark-themed UI.

![Premium Dark Theme](https://img.shields.io/badge/Theme-Dark%20%26%20Premium-blueviolet)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-orange)

## ✨ Features

- 🎓 **Specialized AI/ML Tutor**: Expertly trained system prompts for educational guidance
- 💬 **Real-time Streaming**: Smooth, ChatGPT-like streaming responses using Server-Sent Events
- 🔍 **Domain Filtering**: Keeps conversations focused on AI/ML/Data Science topics
- 🎨 **Premium Dark UI**: Glassmorphism effects, vibrant gradients, and smooth animations
- 📝 **Markdown Support**: Code syntax highlighting and formatted responses
- 📱 **Responsive Design**: Works beautifully on desktop, tablet, and mobile
- 💾 **Session History**: Maintains conversation context throughout your session

## 🎯 Topics Covered

The AI tutor can help you learn:

- **Python Programming**: NumPy, Pandas, Matplotlib, Scikit-learn
- **Statistics & Math**: Probability, Linear Algebra, Calculus
- **Machine Learning**: Regression, Classification, Clustering, Ensemble Methods
- **Deep Learning**: Neural Networks, CNNs, RNNs, Transformers
- **ML Engineering**: Data Preprocessing, Feature Engineering, Model Evaluation
- **Frameworks**: TensorFlow, PyTorch, Keras

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd d:\project\ml_ai_helper
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your API key**:
   
   Create a `.env` file in the project root:
   ```bash
   copy .env.example .env
   ```
   
   Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   FLASK_SECRET_KEY=your_random_secret_key
   FLASK_DEBUG=True
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```
   > [!NOTE]
   > For local development and testing, `python app.py` is recommended as it includes auto-reload and better debugging. `gunicorn` is typically used for production deployment on Linux servers.

5. **Open your browser**:
   > For local development and testing, `python app.py` is recommended as it includes auto-reload and better debugging. `gunicorn` is typically used for production deployment on Linux servers.

5. **Open your browser**:
   
   Navigate to `http://localhost:5000`

## 📁 Project Structure

```
ml_ai_helper/
│
├── app.py                 # Main Flask application with chat endpoints
├── prompt.py              # Curated system prompts for AI/ML education
├── filter.py              # Domain filter to validate topic relevance
├── requirements.txt       # Python dependencies
├── .env.example          # Environment configuration template
│
├── static/
│   ├── css/
│   │   └── style.css     # Premium dark theme styling
│   └── js/
│       └── chat.js       # Client-side chat functionality
│
└── templates/
    └── index.html        # Main chat interface
```

## 🎨 UI Features

### Dark Theme Design
- **Deep dark backgrounds** with subtle gradients
- **Glassmorphism effects** with backdrop blur
- **Vibrant accent colors** (purple, blue, pink gradients)
- **Smooth animations** for all interactions

### Interactive Elements
- **Chat bubbles** with distinct user/assistant styling
- **Typing indicators** during AI response generation
- **Code highlighting** with Atom One Dark theme
- **Auto-scrolling** to latest messages
- **Responsive textarea** that grows with your input

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes |
| `FLASK_SECRET_KEY` | Secret key for Flask sessions | Yes |
| `FLASK_DEBUG` | Enable debug mode (True/False) | No |

### Customization

- **System Prompt**: Edit `prompt.py` to customize the AI tutor's behavior
- **Domain Filter**: Modify `filter.py` to adjust topic filtering
- **UI Theme**: Customize colors in `static/css/style.css` (see CSS variables)
- **Model Selection**: Change the OpenAI model in `app.py` (default: gpt-3.5-turbo)

## 📖 Usage Examples

### Example Queries

```
"Explain gradient descent in machine learning"
"Show me Python code for linear regression"
"What's the difference between L1 and L2 regularization?"
"How do I preprocess data with pandas?"
"Explain how neural networks learn"
```

### Features in Action

1. **Ask a question** about AI/ML topics
2. **Watch the response stream** in real-time
3. **Code examples** are automatically highlighted
4. **Math and formulas** are clearly formatted
5. **Follow-up questions** maintain conversation context

## 🛠️ Development

### Tech Stack

**Backend**:
- Flask 3.0.0 - Web framework
- OpenAI API - ChatGPT integration
- Python-dotenv - Environment management

**Frontend**:
- Vanilla JavaScript - No framework overhead
- Marked.js - Markdown parsing
- Highlight.js - Code syntax highlighting
- Custom CSS - Premium dark theme

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main chat interface |
| `/chat` | POST | Send message, receive streaming response |
| `/clear` | POST | Clear conversation history |
| `/history` | GET | Get conversation history |
| `/health` | GET | Health check endpoint |

## ⚠️ Important Notes

- **API Costs**: Uses OpenAI API (GPT-3.5-turbo), which incurs costs based on usage
- **Rate Limits**: Respect OpenAI's rate limits for your API tier
- **Security**: Never commit your `.env` file to version control
- **Session Storage**: Conversation history is stored in Flask sessions (in-memory)

## 🚧 Troubleshooting

### "OpenAI API key not configured"
Make sure you've created a `.env` file with your API key.

### "Module not found" errors
Run `pip install -r requirements.txt` to install all dependencies.

### Slow responses
- Check your internet connection
- Verify OpenAI API status
- Consider using a faster model or reducing max_tokens

### Chat not loading
- Clear browser cache
- Check browser console for JavaScript errors
- Ensure Flask server is running

## 📝 License

This project is created for educational purposes.

## 🤝 Contributing

Feel free to customize and extend this project for your learning needs!

## 📧 Support

For issues related to:
- **OpenAI API**: Visit [OpenAI Help Center](https://help.openai.com/)
- **Flask**: Check [Flask Documentation](https://flask.palletsprojects.com/)

---

**Happy Learning! 🎓✨**

Made with ❤️ for AI/ML enthusiasts
