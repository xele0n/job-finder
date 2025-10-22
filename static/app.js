/**
 * LocalBiz Connect Pro - Frontend Application
 * Handles UI interactions and API communication
 */

// ==================== GLOBAL STATE ====================
let allBusinesses = [];
let currentFilter = 'all';
let autocomplete = null;

// ==================== DOM ELEMENTS ====================
const searchForm = document.getElementById('searchForm');
const searchBtn = document.getElementById('searchBtn');
const searchStatus = document.getElementById('searchStatus');
const statsSection = document.getElementById('statsSection');
const filterSection = document.getElementById('filterSection');
const resultsSection = document.getElementById('resultsSection');
const businessList = document.getElementById('businessList');
const emailModal = document.getElementById('emailModal');

// ==================== EVENT LISTENERS ====================

// Search form submission
searchForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    await searchBusinesses();
});

// Filter buttons
document.querySelectorAll('.filter-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
        // Update active state
        document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
        e.target.classList.add('active');
        
        // Apply filter
        currentFilter = e.target.dataset.filter;
        displayBusinesses(filterBusinesses(allBusinesses, currentFilter));
    });
});

// Modal close
document.querySelector('.modal-close').addEventListener('click', closeModal);
document.getElementById('closeModalBtn').addEventListener('click', closeModal);
window.addEventListener('click', (e) => {
    if (e.target === emailModal) {
        closeModal();
    }
});

// ==================== API FUNCTIONS ====================

/**
 * Search for businesses
 */
async function searchBusinesses() {
    const location = document.getElementById('location').value;
    const autoAnalyze = document.getElementById('autoAnalyze').checked;
    
    // Get selected business types
    const businessTypes = [];
    document.querySelectorAll('#businessTypes input[type="checkbox"]:checked').forEach(checkbox => {
        businessTypes.push(checkbox.value);
    });
    
    if (businessTypes.length === 0) {
        showStatus('Please select at least one business type', 'error');
        return;
    }
    
    // Update button state
    searchBtn.disabled = true;
    document.querySelector('.btn-text').style.display = 'none';
    document.querySelector('.btn-loader').style.display = 'inline';
    showStatus('Searching for businesses...', 'info');
    
    try {
        const response = await fetch('/api/search', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                location: location,
                business_types: businessTypes,
                radius: 5000,
                auto_analyze: autoAnalyze
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            allBusinesses = data.businesses || [];
            
            if (allBusinesses.length === 0) {
                showStatus('No businesses found. Try a different location or business type.', 'error');
                hideResults();
            } else {
                showStatus(`Found ${allBusinesses.length} businesses!`, 'success');
                displayBusinesses(allBusinesses);
                updateStatistics();
                showResults();
            }
        } else {
            showStatus(`Error: ${data.error}`, 'error');
        }
        
    } catch (error) {
        console.error('Search error:', error);
        showStatus('Failed to connect to server. Please try again.', 'error');
    } finally {
        searchBtn.disabled = false;
        document.querySelector('.btn-text').style.display = 'inline';
        document.querySelector('.btn-loader').style.display = 'none';
    }
}

/**
 * Analyze a single business website
 */
async function analyzeWebsite(businessId, buttonElement) {
    buttonElement.disabled = true;
    buttonElement.textContent = '🔄 Analyzing...';
    
    try {
        const response = await fetch(`/api/analyze/${businessId}`, {
            method: 'POST'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Update business in array
            const index = allBusinesses.findIndex(b => b.id === businessId);
            if (index !== -1) {
                allBusinesses[index] = data.business;
            }
            
            // Refresh display
            displayBusinesses(filterBusinesses(allBusinesses, currentFilter));
            updateStatistics();
        } else {
            alert(`Error: ${data.error}`);
        }
        
    } catch (error) {
        console.error('Analyze error:', error);
        alert('Failed to analyze website');
    } finally {
        buttonElement.disabled = false;
        buttonElement.textContent = '🔍 Analyze';
    }
}

/**
 * Generate email for business
 */
async function generateEmail(businessId) {
    try {
        const response = await fetch(`/api/email/${businessId}`);
        const data = await response.json();
        
        if (response.ok) {
            showEmailModal(data.email, data.business);
        } else {
            alert(`Error: ${data.error}`);
        }
        
    } catch (error) {
        console.error('Email generation error:', error);
        alert('Failed to generate email');
    }
}

/**
 * Get all businesses from database
 */
async function loadBusinesses() {
    try {
        const response = await fetch('/api/businesses');
        const data = await response.json();
        
        if (response.ok) {
            allBusinesses = data.businesses || [];
            
            if (allBusinesses.length > 0) {
                displayBusinesses(allBusinesses);
                updateStatistics();
                showResults();
            }
        }
    } catch (error) {
        console.error('Load error:', error);
    }
}

// ==================== DISPLAY FUNCTIONS ====================

/**
 * Display businesses in the list
 */
function displayBusinesses(businesses) {
    if (businesses.length === 0) {
        businessList.innerHTML = '<div class="card text-center"><p>No businesses match the current filter.</p></div>';
        return;
    }
    
    businessList.innerHTML = businesses.map(business => createBusinessCard(business)).join('');
    
    // Attach event listeners
    businesses.forEach(business => {
        // Analyze button
        const analyzeBtn = document.querySelector(`[data-analyze="${business.id}"]`);
        if (analyzeBtn) {
            analyzeBtn.addEventListener('click', () => analyzeWebsite(business.id, analyzeBtn));
        }
        
        // Email button
        const emailBtn = document.querySelector(`[data-email="${business.id}"]`);
        if (emailBtn) {
            emailBtn.addEventListener('click', () => generateEmail(business.id));
        }
    });
}

/**
 * Create HTML for a business card
 */
function createBusinessCard(business) {
    const statusClass = getStatusClass(business.website_status);
    const hasWebsite = business.website && business.website_status !== 'No Website';
    const hasAnalysis = business.health_score !== null && business.health_score !== undefined;
    
    let healthScoreHTML = '';
    if (hasAnalysis && hasWebsite) {
        const scoreClass = getScoreClass(business.health_score);
        healthScoreHTML = `
            <div class="health-score">
                <span class="score-value">${business.health_score}</span>
                <div class="score-bar">
                    <div class="score-fill ${scoreClass}" style="width: ${business.health_score}%"></div>
                </div>
            </div>
        `;
    }
    
    let flagsHTML = '';
    if (business.flags && business.flags.length > 0) {
        flagsHTML = `
            <div class="business-flags">
                ${business.flags.map(flag => `<span class="flag-tag">⚠️ ${flag}</span>`).join('')}
            </div>
        `;
    }
    
    let analyzeButtonHTML = '';
    if (hasWebsite && !hasAnalysis) {
        analyzeButtonHTML = `<button class="btn btn-secondary btn-small" data-analyze="${business.id}">🔍 Analyze</button>`;
    } else if (hasWebsite) {
        analyzeButtonHTML = `<button class="btn btn-secondary btn-small" data-analyze="${business.id}">🔄 Re-analyze</button>`;
    }
    
    return `
        <div class="business-card">
            <div class="business-header">
                <h3 class="business-name">${escapeHtml(business.name)}</h3>
                <span class="business-status ${statusClass}">
                    ${business.website_status || 'Unknown'}
                </span>
            </div>
            
            <div class="business-info">
                <p><strong>📍 Address:</strong> ${escapeHtml(business.address || 'N/A')}</p>
                <p><strong>📋 Type:</strong> ${escapeHtml(business.business_type || 'N/A')}</p>
                ${business.website ? `
                    <p><strong>🌐 Website:</strong> 
                        <a href="${escapeHtml(business.website)}" target="_blank" class="business-website">
                            ${escapeHtml(business.website)}
                        </a>
                    </p>
                ` : '<p><strong>🌐 Website:</strong> None</p>'}
                ${business.phone ? `<p><strong>📞 Phone:</strong> ${escapeHtml(business.phone)}</p>` : ''}
                ${business.rating ? `<p><strong>⭐ Rating:</strong> ${business.rating} (${business.user_ratings_total || 0} reviews)</p>` : ''}
            </div>
            
            ${healthScoreHTML}
            ${flagsHTML}
            
            <div class="business-actions">
                <button class="btn btn-primary btn-small" data-email="${business.id}">
                    📧 Generate Email
                </button>
                ${analyzeButtonHTML}
            </div>
        </div>
    `;
}

/**
 * Update statistics display
 */
function updateStatistics() {
    const stats = {
        total: allBusinesses.length,
        noWebsite: allBusinesses.filter(b => b.website_status === 'No Website').length,
        outdated: allBusinesses.filter(b => b.website_status === 'Outdated' || b.website_status === 'Slightly Outdated').length,
        modern: allBusinesses.filter(b => b.website_status === 'Modern').length
    };
    
    document.getElementById('statTotal').textContent = stats.total;
    document.getElementById('statNoWebsite').textContent = stats.noWebsite;
    document.getElementById('statOutdated').textContent = stats.outdated;
    document.getElementById('statModern').textContent = stats.modern;
}

/**
 * Show email modal
 */
function showEmailModal(email, business) {
    document.getElementById('emailSubject').textContent = email.subject;
    document.getElementById('emailBody').textContent = email.body;
    
    // Copy button
    document.getElementById('copyEmailBtn').onclick = () => {
        const emailText = `Subject: ${email.subject}\n\n${email.body}`;
        navigator.clipboard.writeText(emailText).then(() => {
            alert('Email copied to clipboard!');
        });
    };
    
    emailModal.style.display = 'block';
}

/**
 * Close email modal
 */
function closeModal() {
    emailModal.style.display = 'none';
}

/**
 * Show status message
 */
function showStatus(message, type) {
    searchStatus.textContent = message;
    searchStatus.className = `status-message ${type}`;
}

/**
 * Show results sections
 */
function showResults() {
    statsSection.style.display = 'grid';
    filterSection.style.display = 'block';
    resultsSection.style.display = 'block';
}

/**
 * Hide results sections
 */
function hideResults() {
    statsSection.style.display = 'none';
    filterSection.style.display = 'none';
    resultsSection.style.display = 'none';
}

// ==================== UTILITY FUNCTIONS ====================

/**
 * Filter businesses by status
 */
function filterBusinesses(businesses, filter) {
    if (filter === 'all') {
        return businesses;
    }
    return businesses.filter(b => b.website_status === filter);
}

/**
 * Get CSS class for website status
 */
function getStatusClass(status) {
    const statusMap = {
        'No Website': 'status-no-website',
        'Outdated': 'status-outdated',
        'Slightly Outdated': 'status-slightly-outdated',
        'Modern': 'status-modern',
        'Inaccessible': 'status-inaccessible'
    };
    return statusMap[status] || 'status-inaccessible';
}

/**
 * Get CSS class for health score
 */
function getScoreClass(score) {
    if (score >= 80) return 'score-excellent';
    if (score >= 60) return 'score-good';
    if (score >= 40) return 'score-fair';
    return 'score-poor';
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    if (!text) return '';
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ==================== GOOGLE MAPS AUTOCOMPLETE ====================

/**
 * Initialize Google Places Autocomplete
 * This function is called when the Google Maps API loads
 * Autocomplete is OFF by default and only enabled when user checks the box
 */
function initAutocomplete() {
    const locationInput = document.getElementById('location');
    const enableAutocompleteCheckbox = document.getElementById('enableAutocomplete');
    
    // Check if Google Maps API is available
    if (!google || !google.maps || !google.maps.places) {
        console.error('❌ Google Maps API not loaded');
        showAutocompleteError('Google Maps API not available. Check your API key.');
        if (enableAutocompleteCheckbox) {
            enableAutocompleteCheckbox.disabled = true;
        }
        return;
    }
    
    if (!locationInput) {
        console.error('❌ Location input not found');
        return;
    }
    
    console.log('✅ Google Maps API loaded successfully');
    
    // Autocomplete options
    const options = {
        types: ['(cities)'],  // Only cities and localities
        fields: ['formatted_address', 'geometry', 'name']
    };
    
    // Function to enable autocomplete
    function enableAutocomplete() {
        if (!autocomplete) {
            try {
                autocomplete = new google.maps.places.Autocomplete(locationInput, options);
                
                // Listen for place selection
                autocomplete.addListener('place_changed', () => {
                    const place = autocomplete.getPlace();
                    if (place && place.formatted_address) {
                        locationInput.value = place.formatted_address;
                        console.log('✅ Selected from autocomplete:', place.formatted_address);
                        hideAutocompleteError();
                    }
                });
                
                console.log('✅ Autocomplete enabled');
                hideAutocompleteError();
            } catch (error) {
                console.error('❌ Error enabling autocomplete:', error);
                showAutocompleteError('Could not enable autocomplete: ' + error.message);
                enableAutocompleteCheckbox.checked = false;
            }
        }
    }
    
    // Function to disable autocomplete
    function disableAutocomplete() {
        if (autocomplete) {
            try {
                // Unbind autocomplete from input
                google.maps.event.clearInstanceListeners(locationInput);
                autocomplete = null;
                console.log('❌ Autocomplete disabled');
                hideAutocompleteError();
            } catch (error) {
                console.error('Error disabling autocomplete:', error);
            }
        }
    }
    
    // Toggle autocomplete based on checkbox
    if (enableAutocompleteCheckbox) {
        enableAutocompleteCheckbox.addEventListener('change', (e) => {
            if (e.target.checked) {
                enableAutocomplete();
            } else {
                disableAutocomplete();
            }
        });
        
        // Start with autocomplete disabled (checkbox unchecked by default)
        // User has full control to type freely
    }
}

/**
 * Show autocomplete error message
 */
function showAutocompleteError(message) {
    let errorDiv = document.getElementById('autocomplete-error');
    if (!errorDiv) {
        errorDiv = document.createElement('div');
        errorDiv.id = 'autocomplete-error';
        errorDiv.className = 'autocomplete-error';
        const locationWrapper = document.querySelector('.location-input-wrapper');
        if (locationWrapper) {
            locationWrapper.parentNode.insertBefore(errorDiv, locationWrapper.nextSibling);
        }
    }
    
    // Enhanced error message with helpful instructions
    errorDiv.innerHTML = `
        <strong>⚠️ ${message}</strong><br>
        <small>
            <strong>Most likely fix:</strong> Enable "Maps JavaScript API" in 
            <a href="https://console.cloud.google.com/apis/library" target="_blank">Google Cloud Console</a>
            <br>
            📖 See TROUBLESHOOTING_API.md for detailed help
            <br>
            💡 <strong>Don't worry:</strong> You can still use the app - just type your location manually without checking "Enable suggestions"
        </small>
    `;
    errorDiv.style.display = 'block';
}

/**
 * Hide autocomplete error message
 */
function hideAutocompleteError() {
    const errorDiv = document.getElementById('autocomplete-error');
    if (errorDiv) {
        errorDiv.style.display = 'none';
    }
}

/**
 * Handle Google Maps API load error
 */
function handleGoogleMapsError() {
    console.error('❌ Google Maps API failed to load');
    showAutocompleteError('Google Maps API failed to load. Please check your API key and make sure Maps JavaScript API is enabled.');
    
    const enableAutocompleteCheckbox = document.getElementById('enableAutocomplete');
    if (enableAutocompleteCheckbox) {
        enableAutocompleteCheckbox.disabled = true;
        const label = enableAutocompleteCheckbox.parentElement;
        if (label) {
            label.style.opacity = '0.5';
            label.title = 'Autocomplete unavailable - API error';
        }
    }
}

// Make functions globally available
window.handleGoogleMapsError = handleGoogleMapsError;

// Make initAutocomplete globally available for Google Maps callback
window.initAutocomplete = initAutocomplete;

// ==================== INITIALIZATION ====================

// Load existing businesses on page load
document.addEventListener('DOMContentLoaded', () => {
    loadBusinesses();
    
    // Initialize autocomplete if Google Maps is already loaded
    if (typeof google !== 'undefined' && google.maps && google.maps.places) {
        initAutocomplete();
    }
    // Otherwise, initAutocomplete will be called by Google Maps callback
});

