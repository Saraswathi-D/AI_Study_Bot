// Study Bot - Main Application JavaScript

class StudyBotApp {
    constructor() {
        this.apiBase = 'http://localhost:5000';
        this.contentLoaded = false;
        this.currentContent = '';
        this.checkUserSession();
        this.initializeEventListeners();
        this.loadTheme();
    }

    // Initialize all event listeners
    initializeEventListeners() {
        // Helper to safely add listeners
        const safeAddListener = (id, event, callback) => {
            const el = document.getElementById(id);
            if (el) {
                el.addEventListener(event, callback);
            } else {
                console.warn(`Element with id "${id}" not found.`);
            }
        };

        // Upload and content
        safeAddListener('uploadBtn', 'click', () => this.uploadContent());
        safeAddListener('clearBtn', 'click', () => this.clearContent());

        // File upload
        safeAddListener('fileUploadBtn', 'click', () => this.triggerFileUpload());
        safeAddListener('fileInput', 'change', (e) => this.handleFileUpload(e));

        // YouTube
        safeAddListener('loadYoutubeBtn', 'click', () => this.processYouTubeLink());

        // Theme
        safeAddListener('themeToggle', 'click', () => this.toggleTheme());

        // Tabs
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const tabName = e.currentTarget.dataset.tab;
                this.switchTab(tabName);
            });
        });

        // Generate buttons
        safeAddListener('generateSummary', 'click', () => this.generateSummary());
        safeAddListener('generateNotes', 'click', () => this.generateNotes());
        safeAddListener('generateMCQs', 'click', () => this.generateMCQs());
        safeAddListener('generateMindMap', 'click', () => this.generateMindMap());
        safeAddListener('generateCheatSheet', 'click', () => this.generateCheatSheet());
        safeAddListener('generateStudyPlan', 'click', () => this.generateStudyPlan());
        safeAddListener('answerQuestion', 'click', () => this.answerQuestion());
        safeAddListener('generateStats', 'click', () => this.generateStats());

        // Export
        safeAddListener('exportPDF', 'click', () => this.exportPDF());
        safeAddListener('exportWord', 'click', () => this.exportWord());
        safeAddListener('exportJSON', 'click', () => this.exportJSON());
        safeAddListener('exportTxt', 'click', () => this.exportToClipboard());
        safeAddListener('printContent', 'click', () => this.printContent());

        // Logout
        safeAddListener('logoutBtn', 'click', () => this.logout());

        // Enter key for question
        const questionInput = document.getElementById('questionInput');
        if (questionInput) {
            questionInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') this.answerQuestion();
            });
        }

        // Language toggle - Modified to ONLY update preference, not translate content
        safeAddListener('setLanguageBtn', 'click', () => {
            // This button might not exist anymore in the new layout, but if we kept it or logic needs to be triggered:
            const lang = document.getElementById('outputLanguage').value;
            this.showStatus(`🌐 Language preference set to: ${lang} (Apply to next generation)`, 'success');
            // We DO NOT call updateDisplayedContent(lang) anymore as per requirements.
        });

        // Settings Toggle Logic
        const settingsToggle = document.getElementById('settingsToggle');
        const settingsPanel = document.getElementById('settingsPanel');
        const closeSettings = document.getElementById('closeSettings');

        if (settingsToggle && settingsPanel) {
            settingsToggle.addEventListener('click', (e) => {
                e.stopPropagation();
                const isHidden = settingsPanel.style.display === 'none';
                settingsPanel.style.display = isHidden ? 'block' : 'none';
            });

            // Close when clicking close button
            if (closeSettings) {
                closeSettings.addEventListener('click', () => {
                    settingsPanel.style.display = 'none';
                });
            }

            // Close when clicking outside
            document.addEventListener('click', (e) => {
                if (settingsPanel.style.display !== 'none' &&
                    !settingsPanel.contains(e.target) &&
                    !settingsToggle.contains(e.target)) {
                    settingsPanel.style.display = 'none';
                }
            });
        }

        // Output Language Change Listener (if user selects from dropdown directly)
        const outputLangSelect = document.getElementById('outputLanguage');
        if (outputLangSelect) {
            outputLangSelect.addEventListener('change', () => {
                const lang = outputLangSelect.value;
                // Just notify, don't translate existing text
                this.showStatus(`🌐 Language set to: ${lang}. Generates summaries/notes in ${lang}.`, 'info');
            });
        }
    }






    // Show loading spinner
    showSpinner() {
        document.getElementById('loadingSpinner').classList.remove('hidden');
    }

    // Hide loading spinner
    hideSpinner() {
        document.getElementById('loadingSpinner').classList.add('hidden');
    }

    // Show status message
    showStatus(message, type = 'info') {
        const statusDiv = document.getElementById('uploadStatus');
        statusDiv.className = `status-message ${type}`;
        statusDiv.textContent = message;
        setTimeout(() => {
            statusDiv.className = 'status-message';
        }, 5000);
    }

    async updateDisplayedContent(language) {
        if (!this.checkContent()) return;

        this.showSpinner();
        try {
            const response = await fetch(`${this.apiBase}/api/translate-text`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    text: this.currentContent,
                    language: language
                })
            });

            const data = await response.json();
            if (data.status === 'success') {
                const contentInput = document.getElementById('contentInput');
                if (contentInput) {
                    contentInput.value = data.translated_text;
                }
            } else {
                this.showStatus('Translation failed: ' + data.message, 'error');
            }
        } catch (error) {
            console.error('Display translation error:', error);
            this.showStatus('Error updating display: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Trigger file input
    triggerFileUpload() {
        document.getElementById('fileInput').click();
    }

    // Handle file upload
    async handleFileUpload(event) {
        const file = event.target.files[0];

        if (!file) {
            return;
        }

        // Validate file size (50 MB max)
        const maxSize = 50 * 1024 * 1024;
        if (file.size > maxSize) {
            this.showStatus(`Error: File too large. Maximum size is 50 MB`, 'error');
            return;
        }

        // Validate file type
        const allowedTypes = ['application/pdf', 'text/plain', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'application/msword'];
        if (!allowedTypes.includes(file.type) && !['pdf', 'txt', 'docx', 'doc'].includes(file.name.split('.').pop().toLowerCase())) {
            this.showStatus('Error: Invalid file type. Allowed: PDF, DOCX, TXT', 'error');
            return;
        }

        // Create FormData and upload
        const formData = new FormData();
        formData.append('file', file);

        this.showSpinner();
        try {
            const response = await fetch(`${this.apiBase}/upload-file`, {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (data.status === 'success') {
                this.contentLoaded = true;
                this.currentContent = data.preview;
                this.showStatus(
                    `✅ File uploaded! ${data.file_type} | ${data.word_count} words | ${data.sentence_count} sentences`,
                    'success'
                );
                document.getElementById('fileInput').value = ''; // Reset file input
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error uploading file: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Process YouTube Link
    async processYouTubeLink() {
        const urlInput = document.getElementById('youtubeUrl');
        const url = urlInput.value.trim();
        const language = document.getElementById('outputLanguage').value;

        if (!url) {
            this.showStatus('Please enter a YouTube URL', 'error');
            return;
        }

        const youtubeStatus = document.getElementById('youtubeStatus');
        if (youtubeStatus) {
            youtubeStatus.textContent = 'Processing video transcript...';
            youtubeStatus.className = 'status-message info';
        }

        this.showSpinner();
        try {
            const response = await fetch(`${this.apiBase}/api/youtube-process`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url, language })
            });

            const data = await response.json();

            if (data.status === 'success') {
                this.contentLoaded = true;
                this.currentContent = data.transcript_preview;

                if (youtubeStatus) {
                    youtubeStatus.textContent = '✅ Analysis complete!';
                    youtubeStatus.className = 'status-message success';
                }

                const summaryOutput = document.getElementById('summaryOutput');
                const notesOutput = document.getElementById('notesOutput');

                if (summaryOutput) summaryOutput.innerHTML = data.summary.replace(/\n/g, '<br>');
                if (notesOutput) notesOutput.innerHTML = data.notes.replace(/\n/g, '<br>');

                this.switchTab('summary');
                this.showStatus('✅ YouTube resource added topic-wise', 'success');
                urlInput.value = '';
            } else {
                if (youtubeStatus) {
                    youtubeStatus.textContent = '❌ Error: ' + data.message;
                    youtubeStatus.className = 'status-message error';
                }
                this.showStatus('YouTube error: ' + data.message, 'error');
            }
        } catch (error) {
            if (youtubeStatus) {
                youtubeStatus.textContent = '❌ Error: ' + error.message;
                youtubeStatus.className = 'status-message error';
            }
            this.showStatus('Error processing YouTube: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }





    // Upload content
    async uploadContent() {
        const content = document.getElementById('contentInput').value.trim();

        if (!content) {
            this.showStatus('Please enter some content', 'error');
            return;
        }

        if (content.length < 50) {
            this.showStatus('Content must be at least 50 characters', 'error');
            return;
        }

        this.showSpinner();
        try {
            const response = await fetch(`${this.apiBase}/upload`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ content })
            });

            const data = await response.json();

            if (data.status === 'success') {
                this.contentLoaded = true;
                this.currentContent = content;
                this.showStatus(`✅ Content loaded! ${data.word_count} words, ${data.sentence_count} sentences`, 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error uploading content: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Clear content
    clearContent() {
        document.getElementById('contentInput').value = '';
        this.contentLoaded = false;
        this.currentContent = '';
        document.getElementById('uploadStatus').className = 'status-message';
        this.showStatus('Content cleared', 'info');
    }

    // Switch tab
    switchTab(tabName) {
        if (!tabName) return;

        // Hide all tabs
        document.querySelectorAll('.tab-pane').forEach(pane => {
            pane.classList.remove('active');
        });
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.classList.remove('active');
            // Add active class to corresponding button
            if (btn.dataset.tab === tabName) {
                btn.classList.add('active');
            }
        });

        // Show selected tab
        const tab = document.getElementById(tabName);
        if (tab) {
            tab.classList.add('active');
        }
    }

    // Check if content is loaded
    checkContent() {
        if (!this.contentLoaded) {
            this.showStatus('Please upload content first!', 'error');
            return false;
        }
        return true;
    }

    // Generate summary
    async generateSummary() {
        if (!this.checkContent()) return;

        const length = document.querySelector('input[name="summaryLength"]:checked').value;
        const language = document.getElementById('outputLanguage').value;
        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/summarize`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ length, language })
            });


            const data = await response.json();

            if (data.status === 'success') {
                document.getElementById('summaryOutput').textContent = data.summary;
                this.showStatus('✅ Summary generated', 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Generate notes
    async generateNotes() {
        if (!this.checkContent()) return;

        const format = document.querySelector('input[name="notesFormat"]:checked').value;
        const language = document.getElementById('outputLanguage').value;
        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/generate-notes`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ format, language })
            });


            const data = await response.json();

            if (data.status === 'success') {
                document.getElementById('notesOutput').textContent = data.notes;
                this.showStatus('✅ Study notes generated', 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Generate MCQs
    async generateMCQs() {
        if (!this.checkContent()) return;

        const numQuestions = parseInt(document.getElementById('mcqCount').value) || 15;
        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/generate-mcqs`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ num_questions: numQuestions })
            });

            const data = await response.json();

            if (data.status === 'success') {
                const output = document.getElementById('mcqsOutput');
                output.innerHTML = '';

                data.mcqs.forEach((mcq, index) => {
                    const mcqDiv = document.createElement('div');
                    mcqDiv.className = 'mcq-item';
                    mcqDiv.dataset.id = mcq.id;
                    mcqDiv.dataset.correct = mcq.correct;

                    mcqDiv.innerHTML = `
                        <div class="mcq-question">Q${index + 1}. ${mcq.question}</div>
                        <div class="mcq-options">
                            ${Object.entries(mcq.options).map(([key, option]) => `
                                <div class="mcq-option" data-key="${key}">
                                    <strong>${key})</strong> <span class="option-text">${option}</span>
                                </div>
                            `).join('')}
                        </div>
                        <div class="mcq-result-area hidden">
                            <div class="mcq-feedback"></div>
                            <div class="mcq-correct-info">
                                <strong>✅ Correct Answer: ${mcq.correct}</strong>
                            </div>
                            <div class="mcq-explanation">
                                📝 ${mcq.explanation}
                            </div>
                        </div>
                    `;

                    // Add click listeners to options
                    mcqDiv.querySelectorAll('.mcq-option').forEach(option => {
                        option.addEventListener('click', () => this.handleMCQSelection(mcqDiv, option));
                    });

                    output.appendChild(mcqDiv);
                });

                this.showStatus(`✅ ${data.total_questions} MCQs generated. Click an option to answer!`, 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    handleMCQSelection(mcqDiv, selectedOption) {
        // Prevent multiple selections
        if (mcqDiv.classList.contains('answered')) return;
        mcqDiv.classList.add('answered');

        const selectedKey = selectedOption.dataset.key;
        const correctKey = mcqDiv.dataset.correct;
        const resultArea = mcqDiv.querySelector('.mcq-result-area');
        const feedback = mcqDiv.querySelector('.mcq-feedback');

        // Highlight selected
        selectedOption.classList.add('selected');

        if (selectedKey === correctKey) {
            selectedOption.classList.add('correct-selection');
            feedback.innerHTML = '<span style="color: var(--success-color); font-size: 1.2rem; font-weight: bold;">🌟 Correct!</span>';
        } else {
            selectedOption.classList.add('wrong-selection');
            // Find and highlight correct answer
            const correctOption = mcqDiv.querySelector(`.mcq-option[data-key="${correctKey}"]`);
            if (correctOption) correctOption.classList.add('correct-selection');
            feedback.innerHTML = `<span style="color: var(--danger-color); font-size: 1.2rem; font-weight: bold;">❌ Incorrect</span> (You chose ${selectedKey}, but the right answer is ${correctKey})`;
        }

        // Show result area
        resultArea.classList.remove('hidden');
    }

    // Generate Mind Map
    async generateMindMap() {
        if (!this.checkContent()) return;

        this.showSpinner();
        try {
            const response = await fetch(`${this.apiBase}/mind-map`);
            const data = await response.json();

            if (data.status === 'success') {
                this.renderMindMap(data.data);
                this.showStatus('✅ Mind Map generated', 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    renderMindMap(graphData) {
        const container = document.getElementById('mindMapContainer');
        const options = {
            nodes: {
                shape: 'dot',
                size: 20,
                font: { size: 16, strokeWidth: 2, strokeColor: '#ffffff' },
                borderWidth: 2,
                shadow: true,
                color: { border: '#2B7CE9', background: '#97C2FC', highlight: { border: '#2B7CE9', background: '#D2E5FF' } }
            },
            edges: {
                width: 2,
                shadow: true,
                smooth: { type: 'cubicBezier', forceDirection: 'horizontal', roundness: 0.4 },
                color: { color: '#848484', highlight: '#848484' }
            },
            layout: {
                hierarchical: {
                    direction: 'LR',
                    sortMethod: 'directed',
                    levelSeparation: 200,
                    nodeSpacing: 100
                }
            },
            groups: {
                root: {
                    shape: 'box',
                    color: { background: '#6c5ce7', border: '#5b4bc4' },
                    font: { size: 24, color: '#ffffff' },
                    margin: 10
                },
                branch: {
                    shape: 'ellipse',
                    color: { background: '#00b894', border: '#00a383' },
                    font: { size: 18, color: '#ffffff' }
                },
                leaf: {
                    shape: 'dot',
                    color: { background: '#fab1a0', border: '#e17055' },
                    font: { size: 14 }
                }
            },
            physics: {
                hierarchicalRepulsion: {
                    nodeDistance: 150
                }
            },
            interaction: { hover: true, navigationButtons: true }
        };

        new vis.Network(container, graphData, options);
    }

    // Generate cheat sheet
    async generateCheatSheet() {
        if (!this.checkContent()) return;

        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/cheat-sheet`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' }
            });

            const data = await response.json();

            if (data.status === 'success') {
                document.getElementById('cheatSheetOutput').textContent = data.cheat_sheet;
                this.showStatus('✅ Cheat sheet generated', 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Generate study plan
    async generateStudyPlan() {
        if (!this.checkContent()) return;

        const days = parseInt(document.getElementById('studyDays').value) || 7;
        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/study-plan`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ days })
            });

            const data = await response.json();

            if (data.status === 'success') {
                document.getElementById('studyPlanOutput').textContent = data.study_plan;
                this.showStatus(`✅ ${data.duration_days}-day study plan generated`, 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Answer question
    async answerQuestion() {
        if (!this.checkContent()) return;

        const question = document.getElementById('questionInput').value.trim();

        if (!question) {
            this.showStatus('Please enter a question', 'error');
            return;
        }

        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/answer-question`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question })
            });

            const data = await response.json();

            if (data.status === 'success') {
                document.getElementById('qaOutput').textContent = data.answer;
                this.showStatus('✅ Answer generated', 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Generate statistics
    async generateStats() {
        if (!this.checkContent()) return;

        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/statistics`);
            const data = await response.json();

            if (data.status === 'success') {
                const stats = data.statistics;
                const output = document.getElementById('statsOutput');
                output.innerHTML = `
                    <div class="stat-item">
                        <div class="stat-label">Characters</div>
                        <div class="stat-value">${stats.total_characters.toLocaleString()}</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Words</div>
                        <div class="stat-value">${stats.total_words.toLocaleString()}</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Sentences</div>
                        <div class="stat-value">${stats.total_sentences.toLocaleString()}</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Avg Word Length</div>
                        <div class="stat-value">${stats.average_word_length.toFixed(1)}</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Reading Time</div>
                        <div class="stat-value">${stats.reading_time_minutes} min</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Unique Words</div>
                        <div class="stat-value">${stats.unique_words.toLocaleString()}</div>
                    </div>
                `;
                this.showStatus('✅ Statistics generated', 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Export as JSON
    async exportJSON() {
        if (!this.checkContent()) return;

        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/export`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' }
            });

            const data = await response.json();

            if (data.status === 'success') {
                const dataStr = JSON.stringify(data.materials, null, 2);
                const dataBlob = new Blob([dataStr], { type: 'application/json' });
                const url = URL.createObjectURL(dataBlob);
                const link = document.createElement('a');
                link.href = url;
                link.download = `study-bot-${new Date().toISOString().split('T')[0]}.json`;
                link.click();
                URL.revokeObjectURL(url);
                this.showStatus('✅ Exported as JSON', 'success');
            } else {
                this.showStatus('Error: ' + data.message, 'error');
            }
        } catch (error) {
            this.showStatus('Error: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Export as PDF
    async exportPDF() {
        if (!this.checkContent()) return;

        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/download-report`);

            if (response.ok) {
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.style.display = 'none';
                a.href = url;

                // Get filename from header or default
                const disposition = response.headers.get('Content-Disposition');
                let fileName = 'StudyReport.pdf';
                if (disposition && disposition.indexOf('attachment') !== -1) {
                    const matches = /filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/.exec(disposition);
                    if (matches != null && matches[1]) {
                        fileName = matches[1].replace(/['"]/g, '');
                    }
                }

                a.download = fileName;
                document.body.appendChild(a);
                a.click();

                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);

                this.showStatus('✅ Exported as PDF', 'success');
            } else {
                const err = await response.text();
                this.showStatus('Error: ' + err, 'error');
            }
        } catch (error) {
            this.showStatus('Error exporting PDF: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Export as Word
    async exportWord() {
        if (!this.checkContent()) return;

        this.showSpinner();

        try {
            const response = await fetch(`${this.apiBase}/download-docx`);

            if (response.ok) {
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.style.display = 'none';
                a.href = url;

                // Get filename from header or default
                const disposition = response.headers.get('Content-Disposition');
                let fileName = 'StudyReport.docx';
                if (disposition && disposition.indexOf('attachment') !== -1) {
                    const matches = /filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/.exec(disposition);
                    if (matches != null && matches[1]) {
                        fileName = matches[1].replace(/['"]/g, '');
                    }
                }

                a.download = fileName;
                document.body.appendChild(a);
                a.click();

                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);

                this.showStatus('✅ Exported as Word', 'success');
            } else {
                const err = await response.text();
                this.showStatus('Error: ' + err, 'error');
            }
        } catch (error) {
            this.showStatus('Error exporting Word: ' + error.message, 'error');
        } finally {
            this.hideSpinner();
        }
    }

    // Export to clipboard
    async exportToClipboard() {
        if (!this.checkContent()) return;

        const allContent = [
            '=== STUDY BOT EXPORT ===',
            '',
            'SUMMARY:',
            document.getElementById('summaryOutput').textContent || '[Not generated]',
            '',
            'NOTES:',
            document.getElementById('notesOutput').textContent || '[Not generated]',
            '',
            'CHEAT SHEET:',
            document.getElementById('cheatSheetOutput').textContent || '[Not generated]'
        ].join('\n');

        try {
            if (navigator.clipboard && navigator.clipboard.writeText) {
                await navigator.clipboard.writeText(allContent);
                this.showStatus('✅ Copied to clipboard', 'success');
            } else {
                // Fallback for non-secure contexts or unsupported browsers
                const textArea = document.createElement("textarea");
                textArea.value = allContent;
                document.body.appendChild(textArea);
                textArea.select();
                try {
                    document.execCommand('copy');
                    this.showStatus('✅ Copied to clipboard (fallback)', 'success');
                } catch (err) {
                    throw new Error('Fallback copy failed');
                }
                document.body.removeChild(textArea);
            }
        } catch (error) {
            console.error('Clipboard error:', error);
            this.showStatus('Error copying to clipboard: ' + error.message, 'error');
        }
    }

    // Print content
    printContent() {
        window.print();
    }

    // Toggle theme
    toggleTheme() {
        const isDark = document.body.classList.toggle('dark-mode');
        localStorage.setItem('theme', isDark ? 'dark' : 'light');
        document.getElementById('themeToggle').textContent = isDark ? '☀️' : '🌙';
    }

    // Load theme from localStorage
    loadTheme() {
        const theme = localStorage.getItem('theme') || 'light';
        if (theme === 'dark') {
            document.body.classList.add('dark-mode');
            document.getElementById('themeToggle').textContent = '☀️';
        }
    }

    // Check user session
    checkUserSession() {
        const localUser = localStorage.getItem('studyBotUser');
        const sessionUser = sessionStorage.getItem('studyBotUser');

        if (localUser || sessionUser) {
            const userData = JSON.parse(localUser || sessionUser);
            this.displayUserProfile(userData);
        }
    }

    // Display user profile
    displayUserProfile(userData) {
        const userProfile = document.getElementById('userProfile');
        const userName = document.getElementById('userName');

        if (userProfile && userName) {
            const displayName = userData.name || userData.username || 'Guest';
            userName.textContent = `👤 ${displayName}`;
            userProfile.style.display = 'flex';
            userProfile.style.alignItems = 'center';
        }
    }

    // Logout
    async logout() {
        // Clear local storage
        localStorage.removeItem('studyBotUser');
        sessionStorage.removeItem('studyBotUser');

        // Call logout API
        try {
            await fetch(`${this.apiBase}/api/logout`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' }
            });
        } catch (error) {
            console.error('Logout error:', error);
        }

        // Redirect to login page
        window.location.href = '/login';
    }
}

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.app = new StudyBotApp();
});
