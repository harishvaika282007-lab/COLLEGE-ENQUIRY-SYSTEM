// Configuration
const API_BASE_URL = '/api';
const TYPING_DELAY = 800;
const SUGGESTION_DELAY = 300;

// DOM Elements
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');
const messagesArea = document.getElementById('messagesArea');
const suggestionsBox = document.getElementById('suggestionsBox');
const suggestionsList = document.getElementById('suggestionsList');
const clearBtn = document.getElementById('clearBtn');
const helpBtn = document.getElementById('helpBtn');
const helpModal = document.getElementById('helpModal');
const closeHelpBtn = document.getElementById('closeHelpBtn');
const closeHelpBtnFooter = document.getElementById('closeHelpBtnFooter');
const toast = document.getElementById('toast');
const quickLinkBtns = document.querySelectorAll('.quick-link-btn');

// State
let isLoading = false;
let conversationActive = false;

// ========== INITIALIZATION ==========
document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
    checkServerHealth();
    addPageLoadAnimation();
});

function addPageLoadAnimation() {
    // Add animation to elements on page load
    const elements = document.querySelectorAll('.quick-link-btn, .clear-btn, .help-btn');
    elements.forEach((el, index) => {
        el.style.animation = `slideIn 0.5s ease-out ${index * 0.05}s both`;
    });
    
    // Add floating particles effect
    createFloatingParticles();
}

// ========== ENHANCED ANIMATIONS ==========
function createFloatingParticles() {
    const container = document.querySelector('.chat-header') || document.body;
    
    for (let i = 0; i < 3; i++) {
        const particle = document.createElement('div');
        particle.style.cssText = `
            position: absolute;
            width: ${Math.random() * 60 + 20}px;
            height: ${Math.random() * 60 + 20}px;
            background: radial-gradient(circle, rgba(255,255,255,0.8) 0%, rgba(255,255,255,0.1) 100%);
            border-radius: 50%;
            pointer-events: none;
            top: ${Math.random() * 100}%;
            left: ${Math.random() * 100}%;
            opacity: 0.3;
            filter: blur(${Math.random() * 3}px);
            z-index: -1;
        `;
        
        const animationName = ['floatingParticle1', 'floatingParticle2', 'floatingParticle3'][i];
        const duration = Math.random() * 8 + 10;
        
        particle.animate([
            { opacity: 0.1, transform: 'translate(0, 0) rotate(0deg)' },
            { opacity: 0.5, transform: `translate(${Math.random() * 100 - 50}px, ${Math.random() * 100 - 50}px) rotate(180deg)` },
            { opacity: 0.1, transform: 'translate(0, 0) rotate(360deg)' }
        ], {
            duration: duration * 1000,
            iterations: Infinity,
            easing: 'ease-in-out'
        });
        
        container.appendChild(particle);
    }
}

function createParticleEffect(element) {
    const rect = element.getBoundingClientRect();
    
    for (let i = 0; i < 5; i++) {
        const particle = document.createElement('div');
        particle.style.cssText = `
            position: fixed;
            width: 8px;
            height: 8px;
            background: rgba(37, 99, 235, 0.8);
            border-radius: 50%;
            pointer-events: none;
            top: ${rect.top + rect.height / 2}px;
            left: ${rect.left + rect.width / 2}px;
            z-index: 1000;
        `;
        
        document.body.appendChild(particle);
        
        const angle = (Math.PI * 2 * i) / 5;
        const distance = 100;
        const tx = Math.cos(angle) * distance;
        const ty = Math.sin(angle) * distance;
        
        particle.animate([
            { transform: 'translate(0, 0) scale(1)', opacity: 1 },
            { transform: `translate(${tx}px, ${ty}px) scale(0)`, opacity: 0 }
        ], {
            duration: 800,
            easing: 'cubic-bezier(0.25, 0.46, 0.45, 0.94)'
        });
        
        setTimeout(() => particle.remove(), 800);
    }
}

function addRippleEffect(element, event) {
    const rect = element.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;
    
    const ripple = document.createElement('span');
    ripple.style.cssText = `
        position: absolute;
        width: 20px;
        height: 20px;
        background: rgba(255, 255, 255, 0.6);
        border-radius: 50%;
        pointer-events: none;
        top: ${y}px;
        left: ${x}px;
        transform: translate(-50%, -50%);
    `;
    
    element.style.position = 'relative';
    element.appendChild(ripple);
    
    ripple.animate([
        { transform: 'translate(-50%, -50%) scale(1)', opacity: 1 },
        { transform: 'translate(-50%, -50%) scale(4)', opacity: 0 }
    ], {
        duration: 600,
        easing: 'ease-out'
    });
    
    setTimeout(() => ripple.remove(), 600);
}

function setupEventListeners() {
    // Chat input
    userInput.addEventListener('keypress', handleKeyPress);
    sendBtn.addEventListener('click', (e) => {
        createParticleEffect(sendBtn);
        addRippleEffect(sendBtn, e);
        sendMessage();
    });
    userInput.addEventListener('input', handleInputChange);
    userInput.addEventListener('focus', () => {
        userInput.style.animation = 'pulse 0.6s ease-in-out';
    });

    // Clear and Help
    clearBtn.addEventListener('click', (e) => {
        createParticleEffect(clearBtn);
        addRippleEffect(clearBtn, e);
        clearChat();
    });
    helpBtn.addEventListener('click', (e) => {
        createParticleEffect(helpBtn);
        addRippleEffect(helpBtn, e);
        openHelpModal();
    });
    closeHelpBtn.addEventListener('click', closeHelpModal);
    closeHelpBtnFooter.addEventListener('click', closeHelpModal);

    // Modal close on outside click
    helpModal.addEventListener('click', (e) => {
        if (e.target === helpModal) closeHelpModal();
    });

    // Quick links with enhanced animation
    quickLinkBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            createParticleEffect(btn);
            btn.style.animation = 'heartBeat 0.6s ease-in-out';
            const query = btn.dataset.query;
            userInput.value = query;
            
            setTimeout(() => sendMessage(), 300);
        });
        
        btn.addEventListener('mouseenter', (e) => {
            btn.style.animation = 'springBounce 0.6s ease-in-out';
            addRippleEffect(btn, e);
        });
    });
}

// ========== CHAT FUNCTIONALITY ==========
function handleKeyPress(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendBtn.style.animation = 'scale 0.2s ease-in-out';
        sendMessage();
    }
}

async function sendMessage() {
    const message = userInput.value.trim();
    
    if (!message) {
        showToast('Please enter a message', 'warning');
        return;
    }

    if (isLoading) return;

    // Add user message to UI with animation
    addMessageToUI(message, 'user');
    userInput.value = '';
    suggestionsBox.style.display = 'none';
    isLoading = true;

    try {
        // Show typing indicator
        const typingId = showTypingIndicator();

        // Send to backend
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message })
        });

        // Remove typing indicator
        removeTypingIndicator(typingId);

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();

        if (data.success) {
            // Add bot response
            addMessageToUI(data.response, 'bot');
            conversationActive = true;

            // Show suggestions after a delay
            setTimeout(() => getSuggestions(message), SUGGESTION_DELAY);

            // Auto-scroll to bottom
            scrollToBottom();
        } else {
            showToast('Error: ' + data.error, 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Failed to get response. Please try again.', 'error');
        addMessageToUI(
            'Sorry, I encountered an error while processing your request. Please try again.',
            'bot'
        );
    } finally {
        isLoading = false;
        userInput.focus();
    }
}

function addMessageToUI(message, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    messageDiv.style.animation = 'elasticReveal 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55)';

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Convert newlines and format text
    const formattedMessage = message
        .replace(/\n/g, '<br>')
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/₹([\d,\.]+)/g, '<strong>₹$1</strong>');
    
    contentDiv.innerHTML = formattedMessage;
    messageDiv.appendChild(contentDiv);
    messagesArea.appendChild(messageDiv);

    // Add hover effect with glow
    contentDiv.addEventListener('mouseenter', () => {
        contentDiv.style.transform = 'scale(1.02) translateY(-2px)';
        contentDiv.style.filter = 'drop-shadow(0 8px 16px rgba(37, 99, 235, 0.3))';
        contentDiv.style.transition = 'all 0.3s ease';
    });
    
    contentDiv.addEventListener('mouseleave', () => {
        contentDiv.style.transform = 'scale(1) translateY(0)';
        contentDiv.style.filter = 'drop-shadow(none)';
    });

    scrollToBottom();
}

function showTypingIndicator() {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot';
    messageDiv.id = 'typing-indicator';

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';

    const typingDiv = document.createElement('div');
    typingDiv.className = 'typing-indicator';
    typingDiv.innerHTML = '<span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span>';

    contentDiv.appendChild(typingDiv);
    messageDiv.appendChild(contentDiv);
    messagesArea.appendChild(messageDiv);

    scrollToBottom();
    return 'typing-indicator';
}

function removeTypingIndicator(id) {
    const typingElement = document.getElementById(id);
    if (typingElement) {
        typingElement.remove();
    }
}

function scrollToBottom() {
    messagesArea.scrollTop = messagesArea.scrollHeight;
}

// ========== SUGGESTIONS ==========
async function getSuggestions(userInput) {
    try {
        const response = await fetch(`${API_BASE_URL}/suggestions`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ input: userInput, limit: 3 })
        });

        const data = await response.json();

        if (data.success && data.suggestions.length > 0) {
            displaySuggestions(data.suggestions);
        }
    } catch (error) {
        console.error('Error fetching suggestions:', error);
    }
}

function displaySuggestions(suggestions) {
    suggestionsList.innerHTML = '';

    suggestions.forEach((suggestion, index) => {
        const suggestionDiv = document.createElement('div');
        suggestionDiv.className = 'suggestion-item';
        suggestionDiv.textContent = suggestion.question;
        suggestionDiv.style.cursor = 'pointer';

        // Add hover effect with particle burst
        suggestionDiv.addEventListener('mouseenter', () => {
            createParticleEffect(suggestionDiv);
            addRippleEffect(suggestionDiv, event);
        });

        suggestionDiv.addEventListener('click', (e) => {
            // Ripple effect on click
            addRippleEffect(suggestionDiv, e);
            
            // Delayed message to allow animation
            setTimeout(() => {
                userInput.value = suggestion.question;
                sendMessage();
            }, 100);
        });

        suggestionsList.appendChild(suggestionDiv);
    });

    suggestionsBox.style.display = 'block';
}

async function handleInputChange(e) {
    const value = e.target.value.trim();

    if (value.length > 2) {
        getSuggestions(value);
    } else {
        suggestionsBox.style.display = 'none';
    }
}

// ========== UI ACTIONS ==========
function clearChat() {
    if (conversationActive) {
        if (confirm('Are you sure you want to clear the chat history?')) {
            // Add clear animation
            messagesArea.style.animation = 'fadeOut 0.3s ease-out';
            
            setTimeout(() => {
                messagesArea.innerHTML = `
                    <div class="welcome-message">
                        <div class="bot-avatar">
                            <i class="fas fa-robot"></i>
                        </div>
                        <h2>Welcome to SECE ChatBot!</h2>
                        <p>I'm here to help you with information about:</p>
                        <ul>
                            <li>Admissions & Eligibility</li>
                            <li>Fee Structure</li>
                            <li>Accreditations</li>
                            <li>Placements</li>
                            <li>Infrastructure & Facilities</li>
                        </ul>
                        <p class="welcome-subtitle">Ask me anything about Sri Eshwar College of Engineering!</p>
                    </div>
                `;
                messagesArea.style.animation = 'fadeIn 0.5s ease-in';
                conversationActive = false;
                showToast('Chat cleared', 'success');
            }, 300);
        }
    }
}

function openHelpModal() {
    helpModal.classList.add('show');
    // Trigger animation on modal content
    const modalContent = helpModal.querySelector('.modal-content');
    if (modalContent) {
        modalContent.style.animation = 'none';
        setTimeout(() => {
            modalContent.style.animation = 'slideUp 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55)';
        }, 10);
    }
}

function closeHelpModal() {
    const modalContent = helpModal.querySelector('.modal-content');
    if (modalContent) {
        modalContent.style.animation = 'slideDown 0.3s ease-in';
        setTimeout(() => {
            helpModal.classList.remove('show');
        }, 300);
    } else {
        helpModal.classList.remove('show');
    }
}

// ========== NOTIFICATIONS ==========
function showToast(message, type = 'error') {
    toast.textContent = message;
    toast.className = `toast ${type}`;
    
    // Trigger animation
    void toast.offsetWidth; // Trigger reflow
    toast.classList.add('show');
    
    // Add icon based on type
    const iconMap = {
        success: '✓',
        error: '✕',
        warning: '⚠'
    };
    
    const icon = iconMap[type] || '•';
    toast.textContent = `${icon} ${message}`;

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// ========== SERVER HEALTH CHECK ==========
async function checkServerHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        const data = await response.json();

        if (data.success) {
            console.log(`✓ Server healthy. ${data.faqs_loaded} FAQs loaded.`);
        } else {
            console.warn('⚠ Server health check failed');
        }
    } catch (error) {
        console.warn('⚠ Cannot connect to server:', error);
        showToast('Server connection issue. Some features may not work.', 'warning');
    }
}

// ========== RESPONSIVE BEHAVIOR ==========
// Close suggestions when clicking outside
document.addEventListener('click', (e) => {
    if (e.target !== userInput && e.target !== suggestionsBox) {
        suggestionsBox.style.display = 'none';
    }
});

// Focus on input when page loads
window.addEventListener('load', () => {
    userInput.focus();
});

// ========== DEBUGGING / DEV TOOLS ==========
// Uncomment for testing
/*
window.testChat = async (message) => {
    userInput.value = message;
    sendMessage();
};

window.getHistory = async () => {
    const response = await fetch(`${API_BASE_URL}/history`);
    const data = await response.json();
    console.table(data.history);
};

window.getAllFAQs = async () => {
    const response = await fetch(`${API_BASE_URL}/faq`);
    const data = await response.json();
    console.table(data.faqs);
};
*/
