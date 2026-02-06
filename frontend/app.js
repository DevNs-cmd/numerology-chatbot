// Numerology Chatbot Application Logic

class NumerologyChatApp {
    constructor() {
        this.apiBase = 'http://localhost:5000/api/v1';
        this.userId = this.getOrCreateUserId();
        this.messageCount = 0;
        this.freeLimit = 6;

        this.initialize();
    }

    initialize() {
        this.setupEventListeners();
        this.checkModelStatus();
        this.updateMessageCounter();
        console.log('Numerology Chat App Initialized');
    }

    getOrCreateUserId() {
        let userId = localStorage.getItem('numerology_user_id');
        if (!userId) {
            userId = 'user_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
            localStorage.setItem('numerology_user_id', userId);
        }
        return userId;
    }

    setupEventListeners() {
        // Chat inputs
        const messageInput = document.getElementById('messageInput');
        if (messageInput) {
            messageInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') this.sendMessage();
            });
        }

        const sendButton = document.getElementById('sendButton');
        if (sendButton) {
            sendButton.addEventListener('click', () => this.sendMessage());
        }

        // Feature buttons logic is handled by onclick attributes in HTML, but we could migrate them here.
        // exposing methods to window for HTML onclick handlers
        window.calculateLifePath = () => this.calculateLifePath();
        window.showSubscriptionModal = () => this.showSubscriptionModal();
        window.closeModal = () => this.closeModal();
        window.subscribe = (plan) => this.subscribe(plan);
        window.sendMessage = () => this.sendMessage();
        window.suggestQuestion = (topic) => this.suggestQuestion(topic);
    }

    async getModelStatus() {
        try {
            const response = await fetch(`${this.apiBase}/model/status`);
            const status = await response.json();
            console.log('ML Model Status:', status);
            return status;
        } catch (error) {
            console.error('Error getting model status:', error);
            return { model_loaded: false };
        }
    }

    async checkModelStatus() {
        await this.getModelStatus();
    }

    async sendMessage() {
        const input = document.getElementById('messageInput');
        const message = input.value.trim();

        if (!message) return;

        this.addMessage(message, 'user');
        input.value = '';

        // Show ML thinking indicator
        this.showThinkingIndicator();

        try {
            const response = await fetch(`${this.apiBase}/chat`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    user_id: this.userId,
                    message: message,
                    context: this.getUserContext()
                })
            });

            const data = await response.json();
            this.hideThinkingIndicator();

            if (data.limit_reached) {
                this.showSubscriptionModal();
                if (data.response) {
                    this.addMessage(data.response, 'bot');
                }
            } else {
                // Add ML badge to response if it's from the ML model
                let content = data.response;
                if (data.model_type) {
                    content = `🧠 ${content} \n\n*Powered by Advanced AI*`;
                }
                this.addMessage(content, 'bot');
                this.messageCount = data.messages_used;
                this.updateMessageCounter();
            }

        } catch (error) {
            this.hideThinkingIndicator();
            this.addMessage('AI service temporarily unavailable. Please try again.', 'bot');
            console.error('Chat error:', error);
        }
    }

    addMessage(text, sender) {
        const messagesContainer = document.getElementById('chatMessages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';

        // Simple markdown parsing for bold and newlines
        let formattedText = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>')
            .replace(/\n/g, '<br>');

        contentDiv.innerHTML = `<p>${formattedText}</p>`;

        messageDiv.appendChild(contentDiv);
        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    showThinkingIndicator() {
        const messagesContainer = document.getElementById('chatMessages');
        const thinkingDiv = document.createElement('div');
        thinkingDiv.id = 'thinkingIndicator';
        thinkingDiv.className = 'message bot-message';
        thinkingDiv.innerHTML = '<div class="thinking">🧠 AI is thinking...</div>';
        messagesContainer.appendChild(thinkingDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    hideThinkingIndicator() {
        const thinkingDiv = document.getElementById('thinkingIndicator');
        if (thinkingDiv) {
            thinkingDiv.remove();
        }
    }

    async calculateLifePath() {
        const dateInput = document.getElementById('birthDateInput').value;
        const resultBox = document.getElementById('calculationResult');

        if (!dateInput) {
            resultBox.textContent = "Please enter a birth date.";
            return;
        }

        try {
            const response = await fetch(`${this.apiBase}/calculate/life-path`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    user_id: this.userId,
                    birth_date: dateInput
                })
            });
            const data = await response.json();

            if (data.error) {
                resultBox.innerHTML = `<span style="color:red">${data.error}</span>`;
            } else {
                resultBox.innerHTML = `
                    <strong>Life Path Number: ${data.life_path_number}</strong>
                    ${data.is_master_number ? '<br>✨ Master Number via ' + data.calculation_steps.join(' -> ') : ''}
                `;
                // Store in local context
                localStorage.setItem('numerology_life_path', data.life_path_number);
            }
        } catch (e) {
            resultBox.textContent = "Error calculating.";
        }
    }

    getUserContext() {
        return {
            life_path_number: localStorage.getItem('numerology_life_path'),
            timezone: Intl.DateTimeFormat().resolvedOptions().timeZone
        };
    }

    showSubscriptionModal() {
        document.getElementById('subscriptionModal').style.display = 'block';
    }

    closeModal() {
        document.getElementById('subscriptionModal').style.display = 'none';
    }

    subscribe(plan) {
        alert(`Redirecting to payment for ${plan} plan... (Demo)`);
        this.closeModal();
    }

    suggestQuestion(topic) {
        let question = "";
        switch (topic) {
            case 'life path': question = "What does my Life Path number mean?"; break;
            case 'compatibility': question = "Check compatibility between Life Path 1 and 7"; break;
            case 'forecast': question = "What is my personal year forecast for 2024?"; break;
        }
        document.getElementById('messageInput').value = question;
        this.sendMessage();
    }

    updateMessageCounter() {
        const counter = document.getElementById('messageCounter');
        if (counter) {
            counter.textContent = `${this.messageCount}/${this.freeLimit} Free Messages`;
        }
    }
}

// Update CSS for thinking indicator if not already present
const additionalCSS = `
.thinking {
    color: #666;
    font-style: italic;
    animation: pulse 1.5s infinite;
}

@keyframes pulse {
    0% { opacity: 0.6; }
    50% { opacity: 1; }
    100% { opacity: 0.6; }
}
`;

const style = document.createElement('style');
style.textContent = additionalCSS;
document.head.appendChild(style);

// Instantiate the app
const app = new NumerologyChatApp();
