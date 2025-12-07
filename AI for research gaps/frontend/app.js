// DOM Elements
const chatInput = document.getElementById('chatInput');
const sendBtn = document.getElementById('sendBtn');
const chatMessages = document.getElementById('chatMessages');
const analysisContainer = document.getElementById('analysisContainer');
const papersCount = document.getElementById('papersCount');
const gapsCount = document.getElementById('gapsCount');
const trendsCount = document.getElementById('trendsCount');
const gapsList = document.getElementById('gapsList');
const papersContainer = document.getElementById('papersContainer');

let currentPapers = [];

// Auto-resize textarea
chatInput.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = (this.scrollHeight) + 'px';
});

// Send message on Enter (without Shift)
chatInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

// Send button click
sendBtn.addEventListener('click', sendMessage);

// REAL API CALL FUNCTION
async function sendMessage() {
    const message = chatInput.value.trim();
    if (!message) return;

    // Add user message
    addMessage(message, 'user');
    chatInput.value = '';
    chatInput.style.height = 'auto';
    sendBtn.disabled = true;

    // Show typing indicator
    showTyping();

    try {
        // Call your Flask API
        const response = await fetch('/api/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query: message })
        });

        const data = await response.json();
        
        if (!data.success) {
            throw new Error(data.error || 'Analysis failed');
        }

        removeTyping();
        
        // Real AI response
        const papersCountValue = data.analysis.total_papers_analyzed || 0;
        const gapsCountValue = data.analysis.gaps_analysis?.gaps?.length || 0;
        
        addMessage(`I've analyzed "${message}" and found ${papersCountValue} relevant papers. I've identified ${gapsCountValue} key research gaps and trends in the field.`, 'bot');
        
        // Show analysis container
        analysisContainer.style.display = 'block';
        
        // Use real analysis data
        currentPapers = data.analysis.sample_papers || [];
        updateUIWithAnalysis(message, data.analysis);
        
    } catch (error) {
        removeTyping();
        addMessage(`Sorry, I encountered an error: ${error.message}. Using mock data for demonstration.`, 'bot');
        console.error('API Error:', error);
        
        // Fallback to mock data
        const mockAnalysis = generateMockAnalysis(message);
        currentPapers = mockAnalysis.sample_papers || [];
        analysisContainer.style.display = 'block';
        updateUIWithAnalysis(message, mockAnalysis);
    } finally {
        sendBtn.disabled = false;
    }
}

// Add these missing functions:
function removeTyping() {
    const typingIndicator = document.getElementById('typing-indicator');
    if (typingIndicator) {
        typingIndicator.remove();
    }
}

function updateUIWithAnalysis(query, analysis) {
    // Update stats
    papersCount.textContent = analysis.total_papers_analyzed || 0;
    gapsCount.textContent = analysis.gaps_analysis?.gaps?.length || 0;
    trendsCount.textContent = analysis.gaps_analysis?.directions?.length || 0;
    
    // Update gaps section
    if (analysis.gaps_analysis?.gaps) {
        gapsList.innerHTML = analysis.gaps_analysis.gaps
            .map(gap => `<li>${gap}</li>`)
            .join('');
    }
    
    // Update papers display
    if (analysis.sample_papers) {
        papersContainer.innerHTML = analysis.sample_papers
            .slice(0, 5) // Show only first 5 papers
            .map(paper => `
                <div class="paper-card">
                    <h4>${paper.title}</h4>
                    <p>${paper.abstract || 'No abstract available'}</p>
                    <small>Published: ${paper.published || 'N/A'} | Citations: ${paper.citations || 0} | Source: ${paper.source || 'Unknown'}</small>
                </div>
            `)
            .join('');
    }
}

// Fallback mock function (only if API fails)
function generateMockAnalysis(query) {
    const topic = query.toLowerCase();
    let gaps = [];
    let directions = [];
    let impactAreas = [];
    
    if (topic.includes('ai') || topic.includes('artificial') || topic.includes('machine learning')) {
        gaps = [
            "Ethical considerations in AI implementation",
            "Bias and fairness in algorithmic decision-making",
            "Explainability and transparency of AI systems"
        ];
        directions = [
            "Developing ethical AI frameworks",
            "Creating bias detection tools",
            "Building explainable AI models"
        ];
        impactAreas = [
            "Social equity and fairness",
            "Regulatory compliance",
            "Human-AI interaction design"
        ];
    } else if (topic.includes('health') || topic.includes('medical')) {
        gaps = [
            "Real-world validation of clinical interventions",
            "Long-term patient outcome studies",
            "Cost-effectiveness analysis"
        ];
        directions = [
            "Longitudinal cohort studies",
            "Multi-center clinical trials",
            "Health economic evaluations"
        ];
        impactAreas = [
            "Patient care quality",
            "Healthcare accessibility",
            "Medical policy development"
        ];
    } else {
        gaps = [
            `Lack of longitudinal studies in ${query}`,
            `Insufficient real-world application of ${query}`,
            `Methodological limitations in current research`
        ];
        directions = [
            `Long-term observational studies on ${query}`,
            `Practical implementation frameworks`,
            `Novel methodologies for analysis`
        ];
        impactAreas = [
            "Theory advancement",
            "Practical applications",
            "Field integration"
        ];
    }
    
    // Generate sample papers (will be replaced by real data)
    const samplePapers = [];
    for (let i = 0; i < 10; i++) {
        samplePapers.push({
            'id': `paper_${Date.now()}_${i}`,
            'title': `Research on ${query}: Study ${i + 1}`,
            'abstract': `This study investigates various aspects of ${query}. The research provides insights into key challenges and opportunities in this field.`,
            'authors': ['Researcher A', 'Researcher B'],
            'published': `${new Date().getFullYear() - Math.floor(Math.random() * 5)}`,
            'source': 'Research Database',
            'citations': Math.floor(Math.random() * 100) + 10,
            'url': `https://research-database.org/paper/${i}`,
            'fields': [query, 'Research Analysis']
        });
    }
    
    return {
        total_papers_analyzed: 158,
        gaps_analysis: {
            gaps: gaps,
            directions: directions,
            impact_areas: impactAreas
        },
        sample_papers: samplePapers
    };
}

function addMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message ' + sender;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar ' + (sender === 'user' ? 'user-avatar' : 'bot-avatar');
    avatar.textContent = sender === 'user' ? 'U' : 'AI';

    const content = document.createElement('div');
    content.className = 'message-content';

    const messageText = document.createElement('div');
    messageText.className = 'message-text';
    messageText.textContent = text;

    const time = document.createElement('div');
    time.className = 'message-time';
    time.textContent = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    content.appendChild(messageText);
    content.appendChild(time);
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);

    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function showTyping() {
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message';
    typingDiv.id = 'typing-indicator';
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar bot-avatar';
    avatar.textContent = 'AI';
    
    const content = document.createElement('div');
    content.className = 'message-content';
    
    const typingIndicator = document.createElement('div');
    typingIndicator.className = 'typing-indicator';
    typingIndicator.innerHTML = `
        <div class="typing-dot"></div>
        <div class="typing-dot"></div>
        <div class="typing-dot"></div>
    `;
    
    const time = document.createElement('div');
    time.className = 'message-time';
    time.textContent = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    content.appendChild(typingIndicator);
    content.appendChild(time);
    typingDiv.appendChild(avatar);
    typingDiv.appendChild(content);
    
    chatMessages.appendChild(typingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}