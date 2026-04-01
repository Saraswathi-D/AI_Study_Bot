"""
Web Interface for Study Bot - Flask Web Application
Access at http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify, send_file, session, redirect, url_for
from jinja2 import FileSystemLoader
from flask_cors import CORS
from study_bot import StudyBot
from utilities import TextProcessor, ExamPrep, ReportGenerator
import json
from datetime import datetime
import io
import os
from werkzeug.utils import secure_filename
import PyPDF2
from docx import Document
from openai import OpenAI
from translator import translate_text
import youtube_processor
from dotenv import load_dotenv

# Force load environment variables from .env
load_dotenv(override=True)

OPENROUTER_MODEL = os.getenv("OPENAI_MODEL", "mistralai/mistral-7b-instruct")





basedir = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, 
            template_folder=os.path.join(basedir, 'templates'), 
            static_folder=os.path.join(basedir, 'static'))
app.secret_key = 'your-secret-key-change-this-in-production-12345'  # Change this in production!
CORS(app)

# Configuration for file uploads
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx', 'doc'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Global study bot instance
study_bot = None

# Initialize OpenAI client for OpenRouter
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def get_response(user_question):
    context = search_pdf_content(user_question)

    if is_relevant(context):
        print("MODE: PDF Research Mode")
        return ask_ai_with_context(context, user_question), "PDF Research Mode"
    else:
        print("MODE: General Chat Mode")
        return ask_general_ai(user_question), "General Chat Mode"


def search_pdf_content(query, max_chars=1500):
    """
    Search inside uploaded content for relevant text
    Simple keyword-based retrieval
    """
    if not study_bot or not study_bot.content:
        return ""

    content = study_bot.content.lower()
    query_words = query.lower().split()

    matched_sentences = []
    sentences = study_bot.extract_sentences()

    for sentence in sentences:
        for word in query_words:
            if word in sentence.lower():
                matched_sentences.append(sentence)
                break

    context = " ".join(matched_sentences)
    return context[:max_chars]


def ask_general_ai(question):
    """ChatGPT-style mode (no PDF context)"""
    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant. Always respond in clear, simple English, regardless of the user's language."}
,
                {"role": "user", "content": question}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        if "quota" in str(e).lower() or "429" in str(e):
            return "ERROR: OpenAI Quota Exceeded. Please check your billing/plan at platform.openai.com."
        return f"ERROR: {str(e)}"


def ask_ai_with_context(context, question):
    """Hybrid Mode: Priority document context, fallback to general knowledge"""
    prompt = f"""
You are a helpful study assistant. 
Use the following context as your primary source of information. 
If the answer is not in the context, you MUST still answer the question using your general knowledge, 
but clearly mention if the information comes from the document or your general training.

IMPORTANT: Always respond in the SAME language as the user's question.

Context:
{context}

Question:
{question}
"""
    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )
        return response.choices[0].message.content
    except Exception as e:
        if "quota" in str(e).lower() or "429" in str(e):
            return "ERROR: OpenAI Quota Exceeded. Please check your billing/plan at platform.openai.com. Research Mode requires a valid OpenAI API key with available credits."
        return f"ERROR: {str(e)}"


def ask_ai_for_mcqs(content, num_questions=15):
    """Generate MCQs using AI with detailed 'why' explanations"""
    prompt = f"""
Generate {num_questions} Multiple Choice Questions based on the following content.
For each question, provide:
1. The question text.
2. 4 options (A, B, C, D).
3. The correct answer key.
4. A detailed 'Explanation' that explains why the correct answer is right AND why the other options are wrong based on the context.

Format the output strictly as a JSON object with a key "mcqs" containing a list of objects:
{{
  "mcqs": [
    {{
      "id": 1,
      "question": "Question text here",
      "options": {{"A": "...", "B": "...", "C": "...", "D": "..."}},
      "correct": "A",
      "explanation": "Detailed explanation here..."
    }}
  ]
}}

Content:
{content[:15000]} # Limit content to avoid token limits
"""
    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": "You are a teacher creating a study guide. Format everything as valid JSON."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" }
        )
        data = json.loads(response.choices[0].message.content)
        return data.get('mcqs', [])
    except Exception as e:
        print(f"Error generating AI MCQs: {e}")
        return None

def ask_ai_for_summary(content, length, language="English"):
    """Generate summary in specific language using AI"""
    length_map = {
        "short": "very brief (1-2 paragraphs)",
        "medium": "moderate (3-4 paragraphs)",
        "detailed": "comprehensive and detailed (5+ paragraphs)"
    }
    
    display_language = "the same language as the content" if language == "Original" else language
    
    prompt = f"""
Summarize the following content in {display_language}.
The summary should be {length_map.get(length, "medium")}.
Use clear headings and bullet points where appropriate.

Content:
{content[:15000]}
"""
    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": f"You are an expert academic assistant. Respond in {display_language}."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating AI summary: {e}")
        return None

def ask_ai_for_notes(content, format_type, language="English"):
    """Generate study notes in specific language using AI"""
    format_map = {
        "bullet": "concise bullet points",
        "detailed": "detailed structured notes with explanations",
        "outline": "hierarchical outline with sections and sub-sections"
    }
    
    display_language = "the same language as the content" if language == "Original" else language

    prompt = f"""
Generate structured study notes for the following content in {display_language}.
The format should be: {format_map.get(format_type, "detailed")}.
Include key concepts, definitions, and important takeaways.

Content:
{content[:15000]}
"""
    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": f"You are an expert academic tutor. Respond in {display_language}."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating AI notes: {e}")
        return None


def generate_topic_summary(text, language="English"):
    """Generate topic-wise summary from transcript"""
    display_language = "the same language as the content" if language == "Original" else language
    
    prompt = f"""
Analyze the following video transcript and break it into logical topics or sections.
For each topic, provide:
1. A Topic Title (e.g., Topic 1: Introduction)
2. A short explanation paragraph summarizing the topic.

Do NOT provide a single long paragraph. Use structured topic-wise format.
Respond in {display_language}.

Transcript:
{text[:15000]}
"""
    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": f"You are an academic expert. Break content into logical topics with summaries. Respond in {display_language}."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating topic summary: {e}")
        return None

def generate_topic_notes(text, language="English"):
    """Generate topic-wise notes from transcript"""
    display_language = "the same language as the content" if language == "Original" else language
    
    prompt = f"""
Analyze the following video transcript and generate structured study notes for each detected topic.
For each topic:
1. Include the Topic Title.
2. Provide key points in bullet form.
3. Include important terms or concepts with short definitions.

Detect topic shifts automatically and structure the output clearly.
Respond in {display_language}.

Transcript:
{text[:15000]}
"""
    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": f"You are a master tutor. Create structured bulleted notes by topic. Respond in {display_language}."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating topic notes: {e}")
        return None


def is_relevant(context, min_length=100):
    """
    If PDF search returns very little text,
    assume it's NOT relevant
    """
    return context and len(context.strip()) > min_length

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_text_from_pdf(file_path):
    """Extract text from PDF file"""
    text = []
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text.append(page.extract_text())
        return '\n'.join(text)
    except Exception as e:
        raise Exception(f"Error reading PDF: {str(e)}")


def extract_text_from_docx(file_path):
    """Extract text from DOCX file"""
    try:
        doc = Document(file_path)
        text = []
        for paragraph in doc.paragraphs:
            text.append(paragraph.text)
        return '\n'.join(text)
    except Exception as e:
        raise Exception(f"Error reading DOCX: {str(e)}")


def extract_text_from_txt(file_path):
    """Extract text from TXT file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        raise Exception(f"Error reading TXT: {str(e)}")


def chat_with_gpt(prompt):
    """
    Send a prompt to OpenAI GPT and get response
    Compatible with OpenAI API v1.0+
    """
    if not os.getenv("OPENAI_API_KEY"):
        return None
    
    try:
        # Use the global client initialized with OpenRouter base_url
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        # Extract and return the response
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        print(f"OpenAI API Error: {e}")
        return None


@app.route('/login')
def login():
    """Login page"""
    return render_template('login.html')


@app.route('/')
def home():
    """Home page with web interface - requires login"""
    # Enforce login
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')


@app.route('/api/login', methods=['POST'])
def api_login():
    """Handle login API request"""
    try:
        data = request.json
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        # For demo purposes, accept any credentials
        # In production, validate against a database
        if username and password:
            session['user'] = {
                'username': username,
                'login_time': datetime.now().isoformat()
            }
            return {
                'status': 'success',
                'message': 'Login successful',
                'user': session['user']
            }
        else:
            return {
                'status': 'error',
                'message': 'Invalid credentials'
            }, 401
    except Exception as e:
        return {'status': 'error', 'message': str(e)}, 500


@app.route('/api/signup', methods=['POST'])
def api_signup():
    """Handle signup API request"""
    try:
        data = request.json
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        # For demo purposes, accept any registration
        # In production, save to database and validate
        if name and email and username and password:
            session['user'] = {
                'name': name,
                'email': email,
                'username': username,
                'signup_time': datetime.now().isoformat()
            }
            return {
                'status': 'success',
                'message': 'Account created successfully',
                'user': session['user']
            }
        else:
            return {
                'status': 'error',
                'message': 'All fields are required'
            }, 400
    except Exception as e:
        return {'status': 'error', 'message': str(e)}, 500


@app.route('/api/logout', methods=['POST'])
def api_logout():
    """Handle logout"""
    session.pop('user', None)
    return {
        'status': 'success',
        'message': 'Logged out successfully'
    }


@app.route('/api/guest', methods=['POST'])
def api_guest():
    """Handle guest login"""
    session['user'] = {
        'username': 'Guest',
        'is_guest': True,
        'login_time': datetime.now().isoformat()
    }
    return {
        'status': 'success',
        'message': 'Continuing as guest',
        'user': session['user']
    }


@app.route('/api')
def api_home():
    """API documentation"""
    return {
        "status": "success",
        "message": "Welcome to Study Bot API",
        "version": "1.0.0",
        "web_interface": "Access at http://localhost:5000/",
        "endpoints": {
            "POST /upload": "Upload content (JSON with 'content' field)",
            "POST /upload-file": "Upload file (PDF, DOCX, TXT)",
            "POST /summarize": "Generate summary",
            "POST /generate-notes": "Generate study notes",
            "POST /generate-mcqs": "Generate MCQs",
            "POST /cheat-sheet": "Generate cheat sheet",
            "POST /study-plan": "Generate study plan",
            "POST /answer-question": "Answer specific question",
            "GET /statistics": "Get content statistics",
            "POST /export": "Export all materials"
        }
    }


@app.route('/upload-file', methods=['POST'])
def upload_file():
    """Upload and process file (PDF, DOCX, TXT)"""
    global study_bot
    
    try:
        # Check if file is in request
        if 'file' not in request.files:
            return {
                "status": "error",
                "message": "No file provided. Please upload a file."
            }, 400
        
        file = request.files['file']
        
        # Check if file is empty
        if file.filename == '':
            return {
                "status": "error",
                "message": "No file selected"
            }, 400
        
        # Check file extension
        if not allowed_file(file.filename):
            return {
                "status": "error",
                "message": f"File type not allowed. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
            }, 400
        
        # Save file temporarily
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_")
        filename = timestamp + filename
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Extract text based on file type
        file_extension = filename.rsplit('.', 1)[1].lower()
        
        if file_extension == 'pdf':
            content = extract_text_from_pdf(file_path)
        elif file_extension in ['docx', 'doc']:
            content = extract_text_from_docx(file_path)
        elif file_extension == 'txt':
            content = extract_text_from_txt(file_path)
        else:
            return {
                "status": "error",
                "message": "Unsupported file format"
            }, 400
        
        # Validate extracted content
        if not content or len(content.strip()) < 50:
            return {
                "status": "error",
                "message": "File content too short. Minimum 50 characters required."
            }, 400
        
        # Process content with StudyBot
        study_bot = StudyBot()
        if study_bot.load_from_text(content):
            return {
                "status": "success",
                "message": "File uploaded and processed successfully",
                "filename": filename,
                "file_type": file_extension.upper(),
                "content_length": len(content),
                "character_count": len(content),
                "word_count": len(content.split()),
                "sentence_count": len(study_bot.extract_sentences()),
                "preview": content[:200] + "..." if len(content) > 200 else content
            }
        else:
            return {
                "status": "error",
                "message": "Failed to process file content"
            }, 400
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error processing file: {str(e)}"
        }, 500


@app.route('/upload', methods=['POST'])
def upload_content():
    """Upload and process content"""
    global study_bot
    
    try:
        data = request.json
        content = data.get('content', '').strip()
        
        if not content or len(content) < 50:
            return {
                "status": "error",
                "message": "Content too short. Minimum 50 characters required."
            }, 400
        
        study_bot = StudyBot()
        if study_bot.load_from_text(content):
            return {
                "status": "success",
                "message": "Content loaded successfully",
                "content_length": len(content),
                "character_count": len(content),
                "word_count": len(content.split()),
                "sentence_count": len(study_bot.extract_sentences())
            }
        else:
            return {"status": "error", "message": "Failed to process content"}, 400
    
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/summarize', methods=['POST'])
def summarize():
    """Generate summary"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        data = request.json
        length = data.get('length', 'medium')
        language = data.get('language', 'English')
        
        # Try AI generation first if OpenAI is enabled
        summary = None
        if os.getenv("OPENAI_API_KEY"):
            summary = ask_ai_for_summary(study_bot.content, length, language)
        
        # Fallback to local generation if AI fails or is disabled
        if not summary:
            summary = study_bot.summarize_content(length)
        
        # FINAL DISPLAY LAYER: Translate the result
        if summary:
            summary = translate_text(summary, language)

        return {


            "status": "success",
            "summary": summary,
            "length_type": length,
            "language": language
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/generate-notes', methods=['POST'])
def generate_notes():
    """Generate study notes"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        data = request.json
        format_type = data.get('format', 'detailed')
        language = data.get('language', 'English')
        
        # Try AI generation first if OpenAI is enabled
        notes = None
        if os.getenv("OPENAI_API_KEY"):
            notes = ask_ai_for_notes(study_bot.content, format_type, language)
        
        # Fallback to local generation if AI fails or is disabled
        if not notes:
            notes = study_bot.generate_study_notes(format_type)
        
        # FINAL DISPLAY LAYER: Translate the result
        if notes:
            notes = translate_text(notes, language)

        return {


            "status": "success",
            "notes": notes,
            "format": format_type,
            "language": language
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/api/translate-text', methods=['POST'])
def translate_original_text():
    """Translate arbitrary text (usually original extracted text) for display"""
    try:
        data = request.json
        text = data.get('text', '')
        language = data.get('language', 'Original')
        
        if not text:
            return jsonify({"status": "error", "message": "No text provided"}), 400
            
        translated = translate_text(text, language)
        
        return jsonify({
            "status": "success",
            "translated_text": translated,
            "language": language
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/generate-mcqs', methods=['POST'])
def generate_mcqs():
    """Generate MCQs"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        data = request.json
        num_questions = int(data.get('num_questions', 15))
        
        if num_questions < 5 or num_questions > 50:
            num_questions = 15
        
        # Try AI generation first for better explanations
        mcqs = ask_ai_for_mcqs(study_bot.content, num_questions)
        
        # Fallback to local generation if AI fails (e.g. quota issue)
        if not mcqs:
            mcqs = study_bot.generate_mcqs(num_questions)
        
        return {
            "status": "success",
            "mcqs": mcqs,
            "total_questions": len(mcqs)
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/cheat-sheet', methods=['POST'])
def cheat_sheet():
    """Generate cheat sheet"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        cheatsheet = study_bot.generate_cheat_sheet()
        
        return {
            "status": "success",
            "cheat_sheet": cheatsheet
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/study-plan', methods=['POST'])
def study_plan():
    """Generate study plan"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        data = request.json
        days = int(data.get('days', 7))
        
        plan = study_bot.generate_study_plan(days)
        
        return {
            "status": "success",
            "study_plan": plan,
            "duration_days": days
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/answer-question', methods=['POST'])
def answer_question():
    """Answer a specific question"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        data = request.json
        question = data.get('question', '').strip()
        
        if not question:
            return {"status": "error", "message": "Please provide a question"}, 400
        
        answer,mode = get_response(question)
        
        return {
            "status": "success",
            "mode": mode,
            "question": question,
            "answer": answer
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/mind-map', methods=['GET'])
def get_mind_map_data():
    """Get mind map data"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        data = study_bot.generate_mind_map_data()
        
        return {
            "status": "success",
            "data": data
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/debug-paths')
def debug_paths():
    """Diagnostic route for troubleshooting TemplateNotFound"""
    import sys
    info = {
        "cwd": os.getcwd(),
        "basedir": os.path.dirname(os.path.abspath(__file__)),
        "template_folder": app.template_folder,
        "static_folder": app.static_folder,
        "sys_path": sys.path,
        "env_vars": {k: v for k, v in os.environ.items() if "KEY" not in k and "SECRET" not in k},
        "templates_exists": os.path.exists(app.template_folder),
        "login_exists": os.path.exists(os.path.join(app.template_folder, 'login.html')) if app.template_folder else False
    }
    return jsonify(info)


@app.route('/research')
def research_page():
    """Render research interface"""
    return render_template('research.html')


@app.route('/api/research', methods=['POST'])
def api_research():
    """Perform research/web search or train on URL"""
    global study_bot
    try:
        data = request.json
        query = data.get('query', '').strip()
        if not query:
            return {"status": "error", "message": "No query provided"}, 400
        
        # Check if query is a URL
        is_url = query.lower().startswith(('http://', 'https://'))
        
        if is_url:
            study_bot = StudyBot() # Reset bot for new source
            if study_bot.load_from_url(query):
                # Generate a quick summary after loading
                summary = study_bot.summarize_content("short")
                return {
                    "status": "success",
                    "result": f"✅ **URL Processed Successfully!**\n\nI have learned the content from: {query}\n\n**Quick Summary:**\n{summary}\n\n**You can now ask me any questions about this page!**",
                    "sources": [{"url": query, "title": study_bot.filename}]
                }
            else:
                return {
                    "status": "success",  # Return success but with error message in result to show in UI
                    "result": f"❌ **Failed to load URL**\n\nCould not extract meaningful content from {query}. The site might be blocking bots or have little text.",
                    "sources": []
                }
            
        # Normal query processing
        result_text = ""
        sources = []
        
        # Priority 1: Try OpenAI if enabled
        # HYBRID MODE RESPONSE (PDF + General AI)
        answer, mode = get_response(query)

        result_text = f"🧠 **Mode:** {mode}\n\n{answer}"
        sources.append({
                "url": "Hybrid AI Engine",
                "title": mode
        })


       
        # Priority 2: Use local content if available (or if OpenAI failed)
        if (not result_text or "error" in result_text.lower()) and study_bot and study_bot.content:
            # Answer from local content
            answer = study_bot.answer_question(query)
            result_text = answer
            if getattr(study_bot, 'filename', '').startswith('URL:'):
                 sources.append({"url": "Loaded URL", "title": study_bot.filename})
        
        # Priority 3: Fallback message
        if not result_text or result_text.startswith("⚠️"):
            result_text = f"💡 **Research Query:** '{query}'\n\n" \
                          "**To get AI-powered responses:**\n" \
                          "1. Add your OpenAI API key to `.env` file\n" \
                          "2. Or paste a URL to learn from that webpage\n\n" \
                          "**Tip:** Copy `.env.example` to `.env` and add your API key!"
        
        return {
            "status": "success",
            "result": result_text,
            "sources": sources
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/api/youtube-process', methods=['POST'])
def process_youtube():
    """Handle YouTube link processing for structured content"""
    global study_bot
    try:
        data = request.json
        url = data.get('url', '').strip()
        language = data.get('language', 'English')
        
        if not url:
            return {"status": "error", "message": "No URL provided"}, 400
            
        # Extract transcript
        yt_result = youtube_processor.get_youtube_transcript(url)
        if yt_result['status'] == 'error':
            return yt_result, 400
            
        transcript = yt_result['transcript']
        
        # Load into StudyBot
        study_bot = StudyBot()
        study_bot.load_from_text(transcript)
        study_bot.filename = f"YouTube: {yt_result['video_id']}"
        
        # Generate Structured Content
        summary = generate_topic_summary(transcript, language)
        notes = generate_topic_notes(transcript, language)
        
        if not summary or not notes:
            return {"status": "error", "message": "Failed to generate AI content from transcript"}, 500
            
        return {
            "status": "success",
            "message": "YouTube transcript processed successfully",
            "video_id": yt_result['video_id'],
            "summary": summary,
            "notes": notes,
            "transcript_preview": transcript[:500] + "..."
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/statistics', methods=['GET'])
def statistics():
    """Get content statistics"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        stats = TextProcessor.get_text_statistics(study_bot.content)
        
        return {
            "status": "success",
            "statistics": stats
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/export', methods=['POST'])
def export_materials():
    """Export all study materials"""
    if not study_bot or not study_bot.content:
        return {"status": "error", "message": "Please upload content first"}, 400
    
    try:
        materials = {
            "generated_at": datetime.now().isoformat(),
            "summary": study_bot.summarize_content("medium"),
            "notes": study_bot.generate_study_notes("detailed"),
            "mcqs": study_bot.generate_mcqs(15),
            "cheat_sheet": study_bot.generate_cheat_sheet(),
            "study_plan": study_bot.generate_study_plan(7),
            "key_terms": study_bot.extract_key_terms(15),
            "statistics": TextProcessor.get_text_statistics(study_bot.content)
        }
        
        return {
            "status": "success",
            "message": "All materials generated",
            "materials": materials
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


@app.route('/download-report', methods=['GET'])
def download_report():
    """Download study report as PDF"""
    if not study_bot or not study_bot.content:
        return "Please upload content first", 400
    
    try:
        # Generate materials
        summary = study_bot.summarize_content("medium")
        notes = study_bot.generate_study_notes("detailed")
        mcqs = study_bot.generate_mcqs(15)
        study_plan = study_bot.generate_study_plan(7)
        
        # Create PDF filename
        filename = f"Study_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Generate PDF
        if ReportGenerator.export_report_to_pdf(study_bot.content, summary, mcqs, notes, study_plan, filepath):
            return send_file(filepath, as_attachment=True, download_name=filename)
        else:
            return "Failed to generate PDF report", 500
            
    except Exception as e:
        return str(e), 500


@app.route('/download-docx', methods=['GET'])
def download_docx():
    """Download study report as Word Document"""
    if not study_bot or not study_bot.content:
        return "Please upload content first", 400
    
    try:
        # Generate materials
        summary = study_bot.summarize_content("medium")
        notes = study_bot.generate_study_notes("detailed")
        mcqs = study_bot.generate_mcqs(15)
        study_plan = study_bot.generate_study_plan(7)
        
        # Create DOCX filename
        filename = f"Study_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Generate DOCX
        if ReportGenerator.export_report_to_docx(study_bot.content, summary, mcqs, notes, study_plan, filepath):
            return send_file(filepath, as_attachment=True, download_name=filename)
        else:
            return "Failed to generate Word report", 500
            
    except Exception as e:
        return str(e), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return {
        "status": "error",
        "message": "Endpoint not found",
        "error": str(error)
    }, 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return {
        "status": "error",
        "message": "Internal server error",
        "error": str(error)
    }, 500


if __name__ == '__main__':
    print("Starting Study Bot Web Server...")
    print("Access the API at http://localhost:5000")
    print("API Documentation available at http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
