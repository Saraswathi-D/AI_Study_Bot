// ===========================
// Login Page JavaScript
// Handles authentication and form interactions
// ===========================

document.addEventListener('DOMContentLoaded', function () {
    // Elements
    const loginForm = document.getElementById('loginForm');
    const signupForm = document.getElementById('signupForm');
    const showSignupLink = document.getElementById('showSignup');
    const showLoginLink = document.getElementById('showLogin');
    const guestBtn = document.getElementById('guestBtn');
    const statusMessage = document.getElementById('statusMessage');
    const togglePassword = document.getElementById('togglePassword');
    const toggleSignupPassword = document.getElementById('toggleSignupPassword');

    // Toggle between login and signup forms
    showSignupLink.addEventListener('click', function (e) {
        e.preventDefault();
        loginForm.classList.add('hidden');
        signupForm.classList.remove('hidden');
        statusMessage.classList.add('hidden');
    });

    showLoginLink.addEventListener('click', function (e) {
        e.preventDefault();
        signupForm.classList.add('hidden');
        loginForm.classList.remove('hidden');
        statusMessage.classList.add('hidden');
    });

    // Password visibility toggle
    togglePassword.addEventListener('click', function () {
        const passwordInput = document.getElementById('password');
        const type = passwordInput.type === 'password' ? 'text' : 'password';
        passwordInput.type = type;
        this.textContent = type === 'password' ? '👁️' : '🙈';
    });

    toggleSignupPassword.addEventListener('click', function () {
        const passwordInput = document.getElementById('signupPassword');
        const type = passwordInput.type === 'password' ? 'text' : 'password';
        passwordInput.type = type;
        this.textContent = type === 'password' ? '👁️' : '🙈';
    });

    // Handle Login Form Submission
    loginForm.addEventListener('submit', function (e) {
        e.preventDefault();

        const username = document.getElementById('username').value.trim();
        const password = document.getElementById('password').value;
        const rememberMe = document.getElementById('rememberMe').checked;

        // Validation
        if (!username || !password) {
            showStatus('Please fill in all fields', 'error');
            return;
        }

        // Show loading state
        const loginBtn = document.getElementById('loginBtn');
        const btnText = loginBtn.querySelector('.btn-text');
        const btnLoader = loginBtn.querySelector('.btn-loader');

        btnText.classList.add('hidden');
        btnLoader.classList.remove('hidden');
        loginBtn.disabled = true;

        // Actual authentication API call
        fetch('/api/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    // Store user session data
                    const userData = {
                        username: data.user.username,
                        loginTime: data.user.login_time,
                        rememberMe: rememberMe
                    };

                    if (rememberMe) {
                        localStorage.setItem('studyBotUser', JSON.stringify(userData));
                    } else {
                        sessionStorage.setItem('studyBotUser', JSON.stringify(userData));
                    }

                    showStatus('Login successful! Redirecting...', 'success');
                    setTimeout(() => {
                        window.location.href = '/';
                    }, 1000);
                } else {
                    showStatus(data.message || 'Login failed', 'error');
                    btnText.classList.remove('hidden');
                    btnLoader.classList.add('hidden');
                    loginBtn.disabled = false;
                }
            })
            .catch(error => {
                showStatus('Connection error. Please try again.', 'error');
                btnText.classList.remove('hidden');
                btnLoader.classList.add('hidden');
                loginBtn.disabled = false;
            });
    });

    // Handle Signup Form Submission
    signupForm.addEventListener('submit', function (e) {
        e.preventDefault();

        const name = document.getElementById('signupName').value.trim();
        const email = document.getElementById('signupEmail').value.trim();
        const username = document.getElementById('signupUsername').value.trim();
        const password = document.getElementById('signupPassword').value;
        const agreeTerms = document.getElementById('agreeTerms').checked;

        // Validation
        if (!name || !email || !username || !password) {
            showStatus('Please fill in all fields', 'error');
            return;
        }

        if (!agreeTerms) {
            showStatus('Please agree to the Terms & Conditions', 'error');
            return;
        }

        // Email validation
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(email)) {
            showStatus('Please enter a valid email address', 'error');
            return;
        }

        // Password strength validation
        if (password.length < 6) {
            showStatus('Password must be at least 6 characters long', 'error');
            return;
        }

        // Show loading state
        const signupBtn = document.getElementById('signupBtn');
        const btnText = signupBtn.querySelector('.btn-text');
        const btnLoader = signupBtn.querySelector('.btn-loader');

        btnText.classList.add('hidden');
        btnLoader.classList.remove('hidden');
        signupBtn.disabled = true;

        // Actual signup API call
        fetch('/api/signup', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, email, username, password })
        })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    // Store user session data
                    const userData = {
                        name: data.user.name,
                        username: data.user.username,
                        signupTime: data.user.signup_time
                    };

                    sessionStorage.setItem('studyBotUser', JSON.stringify(userData));

                    showStatus('Account created successfully! Redirecting...', 'success');
                    setTimeout(() => {
                        window.location.href = '/';
                    }, 1000);
                } else {
                    showStatus(data.message || 'Signup failed', 'error');
                    btnText.classList.remove('hidden');
                    btnLoader.classList.add('hidden');
                    signupBtn.disabled = false;
                }
            })
            .catch(error => {
                showStatus('Connection error. Please try again.', 'error');
                btnText.classList.remove('hidden');
                btnLoader.classList.add('hidden');
                signupBtn.disabled = false;
            });
    });

    // Handle Guest Login
    guestBtn.addEventListener('click', function () {
        // Actual guest login API call
        fetch('/api/guest', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    const guestData = {
                        username: data.user.username,
                        isGuest: true,
                        loginTime: data.user.login_time
                    };

                    // Store guest session
                    sessionStorage.setItem('studyBotUser', JSON.stringify(guestData));

                    // Show message
                    showStatus('Continuing as guest...', 'info');

                    // Redirect to main app
                    setTimeout(() => {
                        window.location.href = '/';
                    }, 1000);
                }
            });
    });

    // Check if user is already logged in
    checkExistingSession();

    // Helper Functions
    function showStatus(message, type) {
        statusMessage.textContent = message;
        statusMessage.className = `status-message ${type}`;
        statusMessage.classList.remove('hidden');

        // Auto-hide after 5 seconds for non-success messages
        if (type !== 'success') {
            setTimeout(() => {
                statusMessage.classList.add('hidden');
            }, 5000);
        }
    }

    function checkExistingSession() {
        const localUser = localStorage.getItem('studyBotUser');
        const sessionUser = sessionStorage.getItem('studyBotUser');

        if (localUser || sessionUser) {
            // User already logged in, redirect to main app
            showStatus('Welcome back! Redirecting...', 'success');
            setTimeout(() => {
                window.location.href = '/';
            }, 1000);
        }
    }

    // Add enter key support for forms
    document.querySelectorAll('.form-input').forEach(input => {
        input.addEventListener('keypress', function (e) {
            if (e.key === 'Enter') {
                const form = this.closest('form');
                if (form && !form.classList.contains('hidden')) {
                    form.dispatchEvent(new Event('submit'));
                }
            }
        });
    });

    // Add smooth focus animations
    document.querySelectorAll('.form-input').forEach(input => {
        input.addEventListener('focus', function () {
            this.parentElement.style.transform = 'scale(1.02)';
        });

        input.addEventListener('blur', function () {
            this.parentElement.style.transform = 'scale(1)';
        });
    });

    // Prevent form resubmission on page refresh
    if (window.history.replaceState) {
        window.history.replaceState(null, null, window.location.href);
    }
});

// Add particle effect on mouse move (optional enhancement)
document.addEventListener('mousemove', function (e) {
    const shapes = document.querySelectorAll('.floating-shape');
    const mouseX = e.clientX / window.innerWidth;
    const mouseY = e.clientY / window.innerHeight;

    shapes.forEach((shape, index) => {
        const speed = (index + 1) * 0.5;
        const x = (mouseX - 0.5) * speed * 20;
        const y = (mouseY - 0.5) * speed * 20;

        shape.style.transform = `translate(${x}px, ${y}px)`;
    });
});
