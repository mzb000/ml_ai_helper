/**
 * AI/ML Tutor Pro - Universal Multilingual Oracle (v5.0)
 * Optimized for Zero-Lag, Multi-Language, and Perfect Interaction.
 */

document.addEventListener('DOMContentLoaded', () => {
    // Selectors
    const chatContainer = document.getElementById('chat-container');
    const welcomeScreen = document.getElementById('welcome-screen');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const typingIndicator = document.getElementById('typing-indicator');
    const clearBtn = document.getElementById('clear-config-btn');
    const newChatBtn = document.getElementById('new-chat-btn');

    // Configure Marked.js for Premium Rendering
    marked.setOptions({
        highlight: function (code, lang) {
            if (lang && hljs.getLanguage(lang)) {
                return hljs.highlight(code, { language: lang }).value;
            }
            return hljs.highlightAuto(code).value;
        },
        breaks: true,
        gfm: true
    });

    /**
     * PERFORMANCE: High-precision scroll control
     */
    function scrollToBottom(force = false) {
        // Only scroll if we are near the bottom or if forced
        const threshold = 150;
        const position = chatContainer.scrollTop + chatContainer.offsetHeight;
        const isNearBottom = position > (chatContainer.scrollHeight - threshold);

        if (isNearBottom || force) {
            requestAnimationFrame(() => {
                chatContainer.scrollTop = chatContainer.scrollHeight;
            });
        }
    }

    /**
     * UI: Auto-resize input with smooth damping
     */
    userInput.addEventListener('input', function () {
        this.style.height = 'auto';
        const newHeight = Math.min(this.scrollHeight, 250);
        this.style.height = newHeight + 'px';
    });

    /**
     * DATA: Load persistent history from local disk
     */
    async function initSystem() {
        try {
            const response = await fetch('/history');
            const data = await response.json();

            if (data.messages && data.messages.length > 0) {
                welcomeScreen.style.display = 'none';
                data.messages.forEach(msg => {
                    renderMessage(msg.role, msg.content);
                });
                scrollToBottom(true);
            }
        } catch (error) {
            console.error('[System] Init error:', error);
        }
    }

    /**
     * UI: Render message bubble
     */
    function renderMessage(role, content) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${role}-message`;

        const header = document.createElement('div');
        header.className = 'message-header';
        // Icon logic for Oracle/User
        const icon = role === 'user' ? 'fa-user' : 'fa-atom';
        const label = role === 'user' ? 'YOU' : 'ORACLE';
        header.innerHTML = `<i class="fas ${icon}"></i> ${label}`;

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';

        if (role === 'assistant') {
            contentDiv.innerHTML = marked.parse(content);
        } else {
            contentDiv.textContent = content;
        }

        messageDiv.appendChild(header);
        messageDiv.appendChild(contentDiv);
        chatContainer.appendChild(messageDiv);
        return contentDiv;
    }

    /**
     * CORE: Transmission Engine (Zero-Lag Optimized)
     */
    async function transmitQuery() {
        const message = userInput.value.trim();
        if (!message) return;

        // Reset UI State
        userInput.value = '';
        userInput.style.height = 'auto';
        welcomeScreen.style.display = 'none';

        // Render User Input
        renderMessage('user', message);
        scrollToBottom(true);

        // Activate Neural Pulse
        typingIndicator.style.display = 'block';

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message })
            });

            if (!response.ok) throw new Error('API Sync Failed');

            const reader = response.body.getReader();
            const decoder = new TextDecoder();

            let accumulatedContent = '';
            let assistantBody = null;
            typingIndicator.style.display = 'none';

            // High-performance word-by-word streaming handler
            while (true) {
                const { value, done } = await reader.read();
                if (done) break;

                const chunk = decoder.decode(value);
                const lines = chunk.split('\n');

                for (const line of lines) {
                    if (line.startsWith('data: ')) {
                        try {
                            const data = JSON.parse(line.substring(6));

                            if (data.content) {
                                if (!assistantBody) {
                                    assistantBody = renderMessage('assistant', '');
                                }

                                // Simulated word reveal for natural pacing
                                accumulatedContent += data.content;
                                assistantBody.innerHTML = marked.parse(accumulatedContent);

                                // Auto-scroll with damping
                                scrollToBottom();
                            } else if (data.done) {
                                // Final highlighting pass and forced scroll
                                assistantBody.querySelectorAll('pre code').forEach((block) => {
                                    hljs.highlightElement(block);
                                });
                                scrollToBottom(true);
                            } else if (data.error) {
                                throw new Error(data.error);
                            }
                        } catch (e) {
                            console.error('[Stream] Parse error:', e);
                        }
                    }
                }
            }
        } catch (error) {
            typingIndicator.style.display = 'none';
            renderMessage('assistant', `⚠️ **ERROR:** ${error.message}`);
            scrollToBottom(true);
        }
    }

    /**
     * EVENTS: Control Systems
     */
    sendBtn.addEventListener('click', transmitQuery);

    userInput.addEventListener('keydown', (event) => {
        if (event.key === 'Enter' && !event.shiftKey) {
            event.preventDefault();
            transmitQuery();
        }
    });

    clearBtn.addEventListener('click', async () => {
        if (confirm('Full reset of conversation history?')) {
            await fetch('/clear', { method: 'POST' });
            location.reload();
        }
    });

    newChatBtn.addEventListener('click', async () => {
        if (confirm('Start a fresh session with a new neural pathway?')) {
            await fetch('/new_session', { method: 'POST' });
            location.reload();
        }
    });

    /**
     * GLOBAL ACCESS: Suggestion Chips
     */
    window.quickAsk = (question) => {
        userInput.value = question;
        transmitQuery();
    };

    // System Startup
    initSystem();
});
