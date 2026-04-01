// Study Bot - UI Helper Functions

// DOM Helper Functions
const DOM = {
    // Get element by ID
    getId: (id) => document.getElementById(id),

    // Get elements by class
    getClass: (className) => document.querySelectorAll(`.${className}`),

    // Get elements by selector
    query: (selector) => document.querySelector(selector),

    // Get all elements by selector
    queryAll: (selector) => document.querySelectorAll(selector),

    // Set text content
    setText: (id, text) => {
        const el = document.getElementById(id);
        if (el) el.textContent = text;
    },

    // Set HTML content
    setHTML: (id, html) => {
        const el = document.getElementById(id);
        if (el) el.innerHTML = html;
    },

    // Get value
    getValue: (id) => {
        const el = document.getElementById(id);
        return el ? el.value : '';
    },

    // Set value
    setValue: (id, value) => {
        const el = document.getElementById(id);
        if (el) el.value = value;
    },

    // Add class
    addClass: (id, className) => {
        const el = document.getElementById(id);
        if (el) el.classList.add(className);
    },

    // Remove class
    removeClass: (id, className) => {
        const el = document.getElementById(id);
        if (el) el.classList.remove(className);
    },

    // Toggle class
    toggleClass: (id, className) => {
        const el = document.getElementById(id);
        if (el) el.classList.toggle(className);
    },

    // Show element
    show: (id) => {
        const el = document.getElementById(id);
        if (el) el.style.display = '';
    },

    // Hide element
    hide: (id) => {
        const el = document.getElementById(id);
        if (el) el.style.display = 'none';
    }
};

// Format Helper Functions
const Format = {
    // Format number with commas
    number: (num) => {
        return num.toLocaleString();
    },

    // Format bytes to readable size
    bytes: (bytes) => {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    },

    // Format date
    date: (date) => {
        return new Date(date).toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric'
        });
    },

    // Format time
    time: (date) => {
        return new Date(date).toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        });
    },

    // Format duration
    duration: (seconds) => {
        if (seconds < 60) return `${seconds}s`;
        if (seconds < 3600) return `${Math.floor(seconds / 60)}m ${seconds % 60}s`;
        return `${Math.floor(seconds / 3600)}h ${Math.floor((seconds % 3600) / 60)}m`;
    },

    // Truncate text
    truncate: (text, length = 100) => {
        return text.length > length ? text.substring(0, length) + '...' : text;
    }
};

// Validation Helper Functions
const Validate = {
    // Check if email is valid
    email: (email) => {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    },

    // Check if URL is valid
    url: (url) => {
        try {
            new URL(url);
            return true;
        } catch {
            return false;
        }
    },

    // Check if string is not empty
    notEmpty: (str) => {
        return str && str.trim().length > 0;
    },

    // Check if number is in range
    inRange: (num, min, max) => {
        return num >= min && num <= max;
    },

    // Check if password is strong
    password: (password) => {
        // At least 8 chars, 1 uppercase, 1 lowercase, 1 number, 1 special char
        const regex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/;
        return regex.test(password);
    }
};

// Storage Helper Functions
const Storage = {
    // Set item
    set: (key, value) => {
        localStorage.setItem(key, JSON.stringify(value));
    },

    // Get item
    get: (key) => {
        const item = localStorage.getItem(key);
        return item ? JSON.parse(item) : null;
    },

    // Remove item
    remove: (key) => {
        localStorage.removeItem(key);
    },

    // Clear all
    clear: () => {
        localStorage.clear();
    },

    // Check if key exists
    has: (key) => {
        return localStorage.getItem(key) !== null;
    }
};

// Notification Helper Functions
const Notify = {
    // Show toast notification
    toast: (message, type = 'info', duration = 3000) => {
        const toast = document.createElement('div');
        toast.className = `toast toast-${type} animate-slide-up`;
        toast.textContent = message;
        toast.style.cssText = `
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: ${getComputedStyle(document.documentElement).getPropertyValue(`--${type}-color`)};
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 0.5rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            z-index: 10000;
            font-weight: 500;
        `;

        document.body.appendChild(toast);

        setTimeout(() => {
            toast.remove();
        }, duration);
    },

    // Show success notification
    success: (message, duration = 3000) => {
        Notify.toast('✅ ' + message, 'success', duration);
    },

    // Show error notification
    error: (message, duration = 3000) => {
        Notify.toast('❌ ' + message, 'danger', duration);
    },

    // Show info notification
    info: (message, duration = 3000) => {
        Notify.toast('ℹ️ ' + message, 'info', duration);
    },

    // Show warning notification
    warning: (message, duration = 3000) => {
        Notify.toast('⚠️ ' + message, 'warning', duration);
    }
};

// API Helper Functions
const API = {
    // Fetch with error handling
    fetch: async (url, options = {}) => {
        try {
            const response = await fetch(url, {
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                ...options
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    },

    // POST request
    post: (url, data = {}) => {
        return API.fetch(url, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    },

    // GET request
    get: (url) => {
        return API.fetch(url, {
            method: 'GET'
        });
    },

    // PUT request
    put: (url, data = {}) => {
        return API.fetch(url, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    },

    // DELETE request
    delete: (url) => {
        return API.fetch(url, {
            method: 'DELETE'
        });
    }
};

// String Helper Functions
const String_ = {
    // Capitalize first letter
    capitalize: (str) => {
        return str.charAt(0).toUpperCase() + str.slice(1);
    },

    // Convert to title case
    titleCase: (str) => {
        return str.replace(/\w\S*/g, (txt) => txt.charAt(0).toUpperCase() + txt.substr(1).toLowerCase());
    },

    // Convert to slug
    slug: (str) => {
        return str.toLowerCase().replace(/[^\w ]+/g, '').replace(/ +/g, '-');
    },

    // Reverse string
    reverse: (str) => {
        return str.split('').reverse().join('');
    },

    // Count words
    countWords: (str) => {
        return str.trim().split(/\s+/).length;
    },

    // Count characters
    countChars: (str) => {
        return str.length;
    }
};

// Array Helper Functions
const Array_ = {
    // Remove duplicates
    unique: (arr) => {
        return [...new Set(arr)];
    },

    // Shuffle array
    shuffle: (arr) => {
        return arr.sort(() => Math.random() - 0.5);
    },

    // Find max value
    max: (arr) => {
        return Math.max(...arr);
    },

    // Find min value
    min: (arr) => {
        return Math.min(...arr);
    },

    // Sum array
    sum: (arr) => {
        return arr.reduce((a, b) => a + b, 0);
    },

    // Average
    average: (arr) => {
        return Array_.sum(arr) / arr.length;
    },

    // Flatten nested array
    flatten: (arr) => {
        return arr.reduce((flat, toFlatten) => {
            return flat.concat(Array.isArray(toFlatten) ? Array_.flatten(toFlatten) : toFlatten);
        }, []);
    }
};

// Object Helper Functions
const Object_ = {
    // Get object keys
    keys: (obj) => Object.keys(obj),

    // Get object values
    values: (obj) => Object.values(obj),

    // Get object entries
    entries: (obj) => Object.entries(obj),

    // Merge objects
    merge: (...objects) => {
        return Object.assign({}, ...objects);
    },

    // Deep clone object
    clone: (obj) => {
        return JSON.parse(JSON.stringify(obj));
    }
};

// Time Helper Functions
const Time = {
    // Get current timestamp
    now: () => Date.now(),

    // Get current date
    today: () => new Date().toISOString().split('T')[0],

    // Add days to date
    addDays: (date, days) => {
        const result = new Date(date);
        result.setDate(result.getDate() + days);
        return result;
    },

    // Difference between dates
    diff: (date1, date2) => {
        return Math.abs(date2 - date1);
    },

    // Format timestamp
    format: (timestamp) => {
        return Format.date(new Date(timestamp));
    }
};

// Console Helper Functions
const Log = {
    // Log with styling
    log: (message, color = '#000') => {
        console.log(`%c${message}`, `color: ${color}; font-weight: bold;`);
    },

    // Log success
    success: (message) => {
        Log.log(`✅ ${message}`, '#10b981');
    },

    // Log error
    error: (message) => {
        Log.log(`❌ ${message}`, '#ef4444');
    },

    // Log warning
    warning: (message) => {
        Log.log(`⚠️ ${message}`, '#f59e0b');
    },

    // Log info
    info: (message) => {
        Log.log(`ℹ️ ${message}`, '#3b82f6');
    },

    // Log table
    table: (data) => {
        console.table(data);
    }
};

// Utility function to download file
function downloadFile(content, filename, type = 'text/plain') {
    const blob = new Blob([content], { type });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    link.click();
    URL.revokeObjectURL(url);
}

// Utility function to copy to clipboard
async function copyToClipboard(text) {
    try {
        await navigator.clipboard.writeText(text);
        Notify.success('Copied to clipboard');
    } catch (error) {
        console.error('Failed to copy:', error);
        Notify.error('Failed to copy');
    }
}

// Utility function to debounce
function debounce(func, delay = 300) {
    let timeout;
    return function (...args) {
        clearTimeout(timeout);
        timeout = setTimeout(() => func.apply(this, args), delay);
    }
}

// Utility function to throttle
function throttle(func, delay = 300) {
    let last = 0;
    return function (...args) {
        const now = Date.now();
        if (now - last < delay) return;
        last = now;
        return func.apply(this, args);
    }
}

// Export all helpers for use
window.DOM = DOM;
window.Format = Format;
window.Validate = Validate;
window.Storage = Storage;
window.Notify = Notify;
window.API = API;
window.String_ = String_;
window.Array_ = Array_;
window.Object_ = Object_;
window.Time = Time;
window.Log = Log;
