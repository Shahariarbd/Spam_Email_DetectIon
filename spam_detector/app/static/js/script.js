/**
 * Spam Email Detection System - Frontend JavaScript
 */

// Example emails for testing
const EXAMPLES = [
    {
        title: 'Spam Example 1',
        text: 'WINNER!! As a valued network customer you have been selected to receivea €900 prize reward! To claim call 09061701461. Claim code KL341. Valid 12 hours only.'
    },
    {
        title: 'Spam Example 2',
        text: 'Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121 to receive entry question(std txt rate)T&C\'s apply 08452810075over18\'s'
    },
    {
        title: 'Ham Example 1',
        text: 'I\'ve been searching for the right words to thank you for this breather. I promise i wont take your help for granted and will fulfil my promise.'
    },
    {
        title: 'Ham Example 2',
        text: 'Ok lar... Joking wif u oni...'
    }
];

// DOM Elements
const emailInput = document.getElementById('emailInput');
const predictBtn = document.getElementById('predictBtn');
const clearBtn = document.getElementById('clearBtn');
const loading = document.getElementById('loading');
const resultContainer = document.getElementById('resultContainer');
const errorContainer = document.getElementById('errorContainer');
const charCount = document.getElementById('charCount');
const charLimit = document.getElementById('charLimit');

// Character limit
const MAX_CHARS = 5000;

/**
 * Initialize the application
 */
function init() {
    setupEventListeners();
    updateCharCount();
}

/**
 * Setup event listeners
 */
function setupEventListeners() {
    predictBtn.addEventListener('click', handlePredict);
    clearBtn.addEventListener('click', handleClear);
    emailInput.addEventListener('input', updateCharCount);
    emailInput.addEventListener('keypress', (e) => {
        if (e.ctrlKey && e.key === 'Enter') {
            handlePredict();
        }
    });
}

/**
 * Update character count display
 */
function updateCharCount() {
    const count = emailInput.value.length;
    charCount.textContent = count;
    
    if (count > MAX_CHARS * 0.8) {
        charCount.style.color = '#ef4444';
    } else {
        charCount.style.color = '#4b5563';
    }
}

/**
 * Load example email
 */
function loadExample(index) {
    if (index >= 0 && index < EXAMPLES.length) {
        emailInput.value = EXAMPLES[index].text;
        updateCharCount();
        emailInput.focus();
    }
}

/**
 * Clear the input and results
 */
function handleClear() {
    emailInput.value = '';
    updateCharCount();
    resultContainer.classList.add('hidden');
    errorContainer.classList.add('hidden');
}

/**
 * Handle prediction
 */
async function handlePredict() {
    const emailText = emailInput.value.trim();
    
    // Validation
    if (!emailText) {
        showError('Please enter an email to analyze');
        return;
    }
    
    if (emailText.length < 10) {
        showError('Please enter at least 10 characters');
        return;
    }
    
    if (emailText.length > MAX_CHARS) {
        showError(`Email exceeds maximum length of ${MAX_CHARS} characters`);
        return;
    }
    
    // Show loading
    showLoading(true);
    resultContainer.classList.add('hidden');
    errorContainer.classList.add('hidden');
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email: emailText })
        });
        
        const data = await response.json();
        showLoading(false);
        
        if (data.success) {
            displayResult(data);
            errorContainer.classList.add('hidden');
        } else {
            showError(data.message || 'Prediction failed');
        }
    } catch (error) {
        showLoading(false);
        showError('Error connecting to server. Please try again.');
        console.error('Error:', error);
    }
}

/**
 * Display prediction result
 */
function displayResult(data) {
    const resultBadge = document.getElementById('resultBadge');
    const resultLabel = document.getElementById('resultLabel');
    const confidencePercent = document.getElementById('confidencePercent');
    const confidenceBar = document.getElementById('confidenceBar');
    
    // Update badge
    resultBadge.className = 'result-badge';
    if (data.prediction === 1) {
        resultBadge.classList.add('spam');
        resultBadge.textContent = '🚫 SPAM DETECTED';
    } else {
        resultBadge.classList.add('ham');
        resultBadge.textContent = '✓ NOT SPAM';
    }
    
    // Update result details
    resultLabel.textContent = data.prediction_label;
    const confidence = Math.round(data.confidence_percent);
    confidencePercent.textContent = confidence;
    
    // Update confidence bar
    confidenceBar.style.width = confidence + '%';
    if (confidence > 80) {
        confidenceBar.style.background = 'linear-gradient(90deg, #10b981, #34d399)';
    } else if (confidence > 60) {
        confidenceBar.style.background = 'linear-gradient(90deg, #f59e0b, #fbbf24)';
    } else {
        confidenceBar.style.background = 'linear-gradient(90deg, #ef4444, #f87171)';
    }
    
    // Show result container
    resultContainer.classList.remove('hidden');
    
    // Scroll to result
    setTimeout(() => {
        resultContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 100);
}

/**
 * Show error message
 */
function showError(message) {
    const errorContainer = document.getElementById('errorContainer');
    const errorMessage = document.getElementById('errorMessage');
    
    errorMessage.textContent = message;
    errorContainer.classList.remove('hidden');
    resultContainer.classList.add('hidden');
    showLoading(false);
    
    // Scroll to error
    setTimeout(() => {
        errorContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 100);
}

/**
 * Show/hide loading spinner
 */
function showLoading(show) {
    if (show) {
        loading.classList.remove('hidden');
        predictBtn.disabled = true;
        predictBtn.textContent = 'Analyzing...';
    } else {
        loading.classList.add('hidden');
        predictBtn.disabled = false;
        predictBtn.textContent = 'Analyze Email';
    }
}

/**
 * Setup smooth scrolling for navigation links
 */
function setupSmoothScroll() {
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href');
            const targetSection = document.querySelector(targetId);
            
            if (targetSection) {
                // Update active nav link
                navLinks.forEach(l => l.classList.remove('active'));
                link.classList.add('active');
                
                // Scroll to section
                targetSection.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
    
    // Update active link on scroll
    window.addEventListener('scroll', () => {
        let current = '';
        
        document.querySelectorAll('section').forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;
            
            if (pageYOffset >= sectionTop - 200) {
                current = section.getAttribute('id');
            }
        });
        
        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href') === '#' + current) {
                link.classList.add('active');
            }
        });
    });
}

/**
 * Initialize on page load
 */
document.addEventListener('DOMContentLoaded', () => {
    init();
    setupSmoothScroll();
});

// Add keyboard shortcut help
document.addEventListener('keydown', (e) => {
    // Ctrl+Shift+D to focus email input
    if (e.ctrlKey && e.shiftKey && e.key === 'D') {
        e.preventDefault();
        emailInput.focus();
    }
});
