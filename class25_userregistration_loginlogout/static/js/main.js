// Professional Student Management System JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize theme
    initializeTheme();
    
    // Initialize components
    initializeComponents();
    
    // Initialize form validations
    initializeFormValidations();
    
    // Initialize animations
    initializeAnimations();
});

// Theme Management
function initializeTheme() {
    const themeToggle = document.getElementById('themeToggle');
    const themeIcon = document.getElementById('themeIcon');
    const html = document.documentElement;
    
    // Load saved theme or default to light
    const savedTheme = localStorage.getItem('theme') || 'light';
    setTheme(savedTheme);
    
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            const currentTheme = html.getAttribute('data-theme');
            const newTheme = currentTheme === 'light' ? 'dark' : 'light';
            setTheme(newTheme);
        });
    }
    
    function setTheme(theme) {
        html.setAttribute('data-theme', theme);
        localStorage.setItem('theme', theme);
        
        if (themeIcon) {
            if (theme === 'dark') {
                themeIcon.className = 'fas fa-sun';
                themeToggle.title = 'Switch to Light Mode';
            } else {
                themeIcon.className = 'fas fa-moon';
                themeToggle.title = 'Switch to Dark Mode';
            }
        }
        
        // Update any charts or components that need theme updates
        updateComponentsForTheme(theme);
    }
}

// Component Initialization
function initializeComponents() {
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
    
    // Initialize modals
    initializeModals();
    
    // Initialize search functionality
    initializeSearch();
    
    // Initialize filters
    initializeFilters();
}

// Form Validations
function initializeFormValidations() {
    const forms = document.querySelectorAll('.needs-validation');
    
    Array.from(forms).forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
                
                // Show first invalid field
                const firstInvalid = form.querySelector(':invalid');
                if (firstInvalid) {
                    firstInvalid.focus();
                    showToast('Please fill in all required fields correctly', 'warning');
                }
            }
            
            form.classList.add('was-validated');
        }, false);
    });
    
    // Real-time validation
    const inputs = document.querySelectorAll('input, select, textarea');
    inputs.forEach(function(input) {
        input.addEventListener('blur', function() {
            validateField(input);
        });
        
        input.addEventListener('input', function() {
            if (input.classList.contains('is-invalid')) {
                validateField(input);
            }
        });
    });
}

function validateField(field) {
    const isValid = field.checkValidity();
    field.classList.toggle('is-valid', isValid && field.value !== '');
    field.classList.toggle('is-invalid', !isValid);
    
    // Custom validations
    if (field.type === 'password' && field.name === 'password') {
        validatePassword(field);
    }
    
    if (field.type === 'email') {
        validateEmail(field);
    }
    
    if (field.name === 'Phone') {
        validatePhone(field);
    }
}

function validatePassword(field) {
    const password = field.value;
    const minLength = 8;
    const hasUpperCase = /[A-Z]/.test(password);
    const hasLowerCase = /[a-z]/.test(password);
    const hasNumbers = /\d/.test(password);
    const hasSpecial = /[!@#$%^&*(),.?":{}|<>]/.test(password);
    
    const isStrong = password.length >= minLength && hasUpperCase && hasLowerCase && hasNumbers;
    
    // Update field validity
    if (password.length > 0) {
        if (isStrong) {
            field.setCustomValidity('');
            showPasswordStrength(field, 'strong');
        } else if (password.length >= minLength && (hasUpperCase || hasLowerCase) && hasNumbers) {
            field.setCustomValidity('');
            showPasswordStrength(field, 'medium');
        } else {
            showPasswordStrength(field, 'weak');
        }
    }
}

function showPasswordStrength(field, strength) {
    let indicator = field.parentNode.querySelector('.password-strength');
    if (!indicator) {
        indicator = document.createElement('div');
        indicator.className = 'password-strength mt-1';
        field.parentNode.appendChild(indicator);
    }
    
    const colors = {
        weak: '#ef4444',
        medium: '#f59e0b',
        strong: '#10b981'
    };
    
    const texts = {
        weak: 'Weak password',
        medium: 'Medium strength',
        strong: 'Strong password'
    };
    
    indicator.innerHTML = `
        <div class="progress" style="height: 4px;">
            <div class="progress-bar" style="width: ${strength === 'weak' ? '33%' : strength === 'medium' ? '66%' : '100%'}; background-color: ${colors[strength]};"></div>
        </div>
        <small class="text-muted">${texts[strength]}</small>
    `;
}

function validateEmail(field) {
    const email = field.value;
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    
    if (email && !emailRegex.test(email)) {
        field.setCustomValidity('Please enter a valid email address');
    } else {
        field.setCustomValidity('');
    }
}

function validatePhone(field) {
    const phone = field.value;
    const phoneRegex = /^[\d\s\-\+\(\)]{10,}$/;
    
    if (phone && !phoneRegex.test(phone)) {
        field.setCustomValidity('Please enter a valid phone number');
    } else {
        field.setCustomValidity('');
    }
}

// Animations
function initializeAnimations() {
    // Intersection Observer for fade-in animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observe elements with animation classes
    document.querySelectorAll('.animate-on-scroll').forEach(function(el) {
        observer.observe(el);
    });
    
    // Add smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(function(anchor) {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Search Functionality
function initializeSearch() {
    const searchInput = document.getElementById('searchInput');
    const searchResults = document.getElementById('searchResults');
    
    if (searchInput) {
        let searchTimeout;
        
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            const query = this.value.trim();
            
            if (query.length >= 2) {
                searchTimeout = setTimeout(() => {
                    performSearch(query);
                }, 300);
            } else {
                clearSearchResults();
            }
        });
    }
}

function performSearch(query) {
    // Add loading state
    showSearchLoading();
    
    // Simulate API call or perform actual search
    setTimeout(() => {
        // This would be replaced with actual search logic
        const mockResults = [
            { name: 'John Doe', type: 'student', id: '12345' },
            { name: 'Jane Smith', type: 'student', id: '12346' }
        ].filter(item => item.name.toLowerCase().includes(query.toLowerCase()));
        
        displaySearchResults(mockResults);
    }, 500);
}

function showSearchLoading() {
    const searchResults = document.getElementById('searchResults');
    if (searchResults) {
        searchResults.innerHTML = '<div class="text-center p-3"><div class="loading-spinner"></div></div>';
        searchResults.style.display = 'block';
    }
}

function displaySearchResults(results) {
    const searchResults = document.getElementById('searchResults');
    if (!searchResults) return;
    
    if (results.length === 0) {
        searchResults.innerHTML = '<div class="p-3 text-muted">No results found</div>';
    } else {
        const resultsHTML = results.map(result => `
            <div class="search-result-item p-3 border-bottom">
                <div class="d-flex align-items-center">
                    <div class="avatar-placeholder me-3">${result.name.charAt(0)}</div>
                    <div>
                        <div class="fw-medium">${result.name}</div>
                        <small class="text-muted">ID: ${result.id}</small>
                    </div>
                </div>
            </div>
        `).join('');
        
        searchResults.innerHTML = resultsHTML;
    }
    
    searchResults.style.display = 'block';
}

function clearSearchResults() {
    const searchResults = document.getElementById('searchResults');
    if (searchResults) {
        searchResults.style.display = 'none';
    }
}

// Filter Functionality
function initializeFilters() {
    const filterForm = document.getElementById('filterForm');
    if (filterForm) {
        const filterInputs = filterForm.querySelectorAll('select, input');
        
        filterInputs.forEach(function(input) {
            input.addEventListener('change', function() {
                applyFilters();
            });
        });
    }
}

function applyFilters() {
    const filterForm = document.getElementById('filterForm');
    if (!filterForm) return;
    
    const formData = new FormData(filterForm);
    const filters = Object.fromEntries(formData.entries());
    
    // Show loading state
    showFilterLoading();
    
    // Apply filters (this would typically be an AJAX call)
    setTimeout(() => {
        // Simulate filter application
        console.log('Applying filters:', filters);
        hideFilterLoading();
    }, 500);
}

function showFilterLoading() {
    const resultsContainer = document.getElementById('resultsContainer');
    if (resultsContainer) {
        resultsContainer.style.opacity = '0.5';
        resultsContainer.style.pointerEvents = 'none';
    }
}

function hideFilterLoading() {
    const resultsContainer = document.getElementById('resultsContainer');
    if (resultsContainer) {
        resultsContainer.style.opacity = '1';
        resultsContainer.style.pointerEvents = 'auto';
    }
}

// Modal Functionality
function initializeModals() {
    // Auto-close modals after successful form submission
    document.addEventListener('DOMContentLoaded', function() {
        const modals = document.querySelectorAll('.modal');
        modals.forEach(function(modal) {
            modal.addEventListener('hidden.bs.modal', function() {
                // Clear form data when modal is closed
                const form = modal.querySelector('form');
                if (form) {
                    form.reset();
                    form.classList.remove('was-validated');
                }
            });
        });
    });
}

// Toast Notifications
function showToast(message, type = 'info', duration = 5000) {
    const toastContainer = getOrCreateToastContainer();
    
    const toastId = 'toast-' + Date.now();
    const toastHTML = `
        <div class="toast align-items-center text-white bg-${type === 'error' ? 'danger' : type} border-0" role="alert" id="${toastId}">
            <div class="d-flex">
                <div class="toast-body">
                    <i class="fas fa-${getToastIcon(type)} me-2"></i>
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `;
    
    toastContainer.insertAdjacentHTML('beforeend', toastHTML);
    
    const toastElement = document.getElementById(toastId);
    const toast = new bootstrap.Toast(toastElement, { delay: duration });
    toast.show();
    
    // Remove toast element after it's hidden
    toastElement.addEventListener('hidden.bs.toast', function() {
        toastElement.remove();
    });
}

function getOrCreateToastContainer() {
    let container = document.getElementById('toastContainer');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toastContainer';
        container.className = 'toast-container position-fixed top-0 end-0 p-3';
        container.style.zIndex = '1080';
        document.body.appendChild(container);
    }
    return container;
}

function getToastIcon(type) {
    const icons = {
        success: 'check-circle',
        error: 'exclamation-circle',
        warning: 'exclamation-triangle',
        info: 'info-circle'
    };
    return icons[type] || 'info-circle';
}

// Utility Functions
function updateComponentsForTheme(theme) {
    // Update any charts, graphs, or other components that need theme-specific colors
    console.log('Theme updated to:', theme);
}

// File Upload Preview
function initializeFileUpload() {
    const fileInputs = document.querySelectorAll('input[type="file"]');
    
    fileInputs.forEach(function(input) {
        input.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file && file.type.startsWith('image/')) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    showImagePreview(input, e.target.result);
                };
                reader.readAsDataURL(file);
            }
        });
    });
}

function showImagePreview(input, imageSrc) {
    let preview = input.parentNode.querySelector('.image-preview');
    if (!preview) {
        preview = document.createElement('div');
        preview.className = 'image-preview mt-2';
        input.parentNode.appendChild(preview);
    }
    
    preview.innerHTML = `
        <img src="${imageSrc}" alt="Preview" class="img-thumbnail" style="max-width: 150px; max-height: 150px;">
        <button type="button" class="btn btn-sm btn-outline-danger ms-2" onclick="clearImagePreview(this)">
            <i class="fas fa-times"></i>
        </button>
    `;
}

function clearImagePreview(button) {
    const preview = button.parentNode;
    const input = preview.parentNode.querySelector('input[type="file"]');
    input.value = '';
    preview.remove();
}

// Initialize file upload when DOM is ready
document.addEventListener('DOMContentLoaded', initializeFileUpload);

// Export functions for global use
window.showToast = showToast;
window.clearImagePreview = clearImagePreview;
