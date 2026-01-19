"""
ML/AI Learning Assistant - Main Flask Application
A chat-based AI tutor for Data Science, Machine Learning, and AI topics.
"""

import os
import json
import requests
from flask import Flask, render_template, request, Response, jsonify, session
from openai import OpenAI
from dotenv import load_dotenv
from prompt import SYSTEM_PROMPT
from filter import filter_message

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')

# Groq Configuration
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
GROQ_MODEL = os.getenv('GROQ_MODEL', 'llama-3.1-8b-instant')
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

# Data Directory for History
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

def get_history_file(session_id):
    """Utility to get path to a session's history file."""
    return os.path.join(DATA_DIR, f"conv_{session_id}.json")

def load_history(session_id):
    """Load history from JSON file."""
    file_path = get_history_file(session_id)
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"DEBUG: Error loading history: {e}")
    return []

def save_history(session_id, messages):
    """Save history to JSON file."""
    file_path = get_history_file(session_id)
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(messages, f, indent=2)
    except Exception as e:
        print(f"DEBUG: Error saving history: {e}")

# Initialize OpenAI-compatible client for Groq
client = OpenAI(
    base_url=GROQ_BASE_URL,
    api_key=GROQ_API_KEY,
)

@app.route('/')
def index():
    """Serve the main chat interface."""
    # Ensure session has an ID
    if 'session_id' not in session:
        import uuid
        session['session_id'] = str(uuid.uuid4())
    
    # Load history from disk for this session
    messages = load_history(session['session_id'])
    session['messages'] = messages
    
    return render_template('index.html', fast_ai=True)

@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat messages with streaming responses via Groq.
    """
    if 'session_id' not in session:
        import uuid
        session['session_id'] = str(uuid.uuid4())
        
    data = request.json
    user_message = data.get('message', '').strip()
    session_id = session.get('session_id')
    
    if not session_id:
        import uuid
        session_id = str(uuid.uuid4())
        session['session_id'] = session_id
        
    # ChatGPT-Style Greeting Interceptor (Zero Lag)
    greetings = ['hey', 'hi', 'hello', 'salaam', 'kasa ho', 'kasa ho?', 'how are you', 'how are you?']
    if user_message.lower() in greetings:
        def generate_greeting():
            greeting_text = "Main bilkul theek hoon! Boht shukriya puchne ke liye. Aap sunayein, aaj main aapki kis tarah se madad kar sakta hoon? Koi coding, science, ya general logic ka masla ho, main hazir hoon!"
            if user_message.lower() in ['hi', 'hey', 'hello']:
                greeting_text = "Hey! Main aapki kya madad kar sakta hoon? Koi technical masla hai ya koi general sawal?"
            
            # Save to history
            hist = load_history(session_id)
            hist.append({'role': 'user', 'content': user_message})
            hist.append({'role': 'assistant', 'content': greeting_text})
            save_history(session_id, hist)
            
            for word in greeting_text.split():
                yield f"data: {json.dumps({'content': word + ' '})}\n\n"
                import time
                time.sleep(0.01) # Ultra-fast simulated stream
            yield f"data: {json.dumps({'done': True})}\n\n"
        return Response(generate_greeting(), mimetype='text/event-stream')

    if not user_message:
        return jsonify({'error': 'Message is empty'}), 400
    print(f"DEBUG: Received message: {user_message}")
    
    if not user_message:
        return jsonify({'error': 'Message cannot be empty'}), 400
    
    # Apply domain filter
    should_process, filter_response = filter_message(user_message)
    
    if not should_process:
        print("DEBUG: Message filtered")
        return jsonify({
            'type': 'filter',
            'message': filter_response
        })
    
    # Reload history from disk just in case
    messages_history = load_history(session['session_id'])
    
    # Add user message
    messages_history.append({
        'role': 'user',
        'content': user_message
    })
    save_history(session['session_id'], messages_history)
    
    # Capture session ID and initial history outside the generator 
    # to avoid "Working outside of request context" error.
    active_session_id = session.get('session_id')
    temp_history = messages_history.copy()
    
    def generate():
        """Generator function for streaming responses from Groq (Super Fast)."""
        current_model = os.getenv('GROQ_MODEL', 'llama-3.1-8b-instant')
        print(f"DEBUG: Starting stream with Groq model: {current_model} for session: {active_session_id}")
        try:
            stream = client.chat.completions.create(
                model=current_model,
                messages=[{'role': 'system', 'content': SYSTEM_PROMPT}] + temp_history,
                stream=True,
                temperature=0.4,
            )
            
            full_response = ""
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    full_response += content
                    yield f"data: {json.dumps({'content': content})}\n\n"
            
            # Optimized assistant response capture
            final_history = load_history(active_session_id)
            final_history.append({'role': 'assistant', 'content': full_response})
            save_history(active_session_id, final_history)
            
            yield f"data: {json.dumps({'done': True})}\n\n"
            
        except Exception as e:
            print(f"DEBUG: Error in generate: {str(e)}")
            error_msg = f"Error: {str(e)}"
            if "model_decommissioned" in error_msg:
                error_msg = "The selected Groq model is currently unavailable."
            yield f"data: {json.dumps({'error': error_msg})}\n\n"
    
    return Response(generate(), mimetype='text/event-stream')

@app.route('/history', methods=['GET'])
def get_history():
    """Get the current conversation history from disk."""
    if 'session_id' in session:
        messages = load_history(session['session_id'])
        return jsonify({'messages': messages})
    return jsonify({'messages': []})

@app.route('/clear', methods=['POST'])
def clear_history():
    """Clear the conversation history from disk."""
    if 'session_id' in session:
        save_history(session['session_id'], [])
    return jsonify({'status': 'success', 'message': 'Conversation cleared'})

@app.route('/new_session', methods=['POST', 'GET'])
def new_session():
    """Start a completely new session with a fresh ID."""
    import uuid
    session.clear() # Wipe everything
    session['session_id'] = str(uuid.uuid4())
    session['messages'] = []
    print(f"DEBUG: New session initialized: {session['session_id']}")
    return jsonify({'status': 'success', 'session_id': session['session_id']})


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    api_configured = client is not None
    return jsonify({
        'status': 'healthy',
        'api_configured': api_configured
    })


if __name__ == '__main__':
    print("\n" + "="*70)
    print("🚀 ML/AI Learning Assistant (Super Fast AI Mode - Groq)")
    print("="*70)
    print(f"\n✅ Using Groq Model: {GROQ_MODEL}")
    print(f"🌐 Starting server at http://localhost:5000")
    print("\nStatus: Maximum speed and intelligence active!")
    print("Press Ctrl+C to stop the server\n")
    print("="*70 + "\n")
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
