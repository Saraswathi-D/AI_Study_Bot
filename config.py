"""
Configuration file for Study Bot
Customize settings here
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

# OpenAI API Settings
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
OPENAI_ENABLED = bool(OPENAI_API_KEY)

# Content Processing Settings
MIN_CONTENT_LENGTH = 50  # Minimum characters required
MAX_CONTENT_LENGTH = 1000000  # Maximum characters allowed

# MCQ Generation Settings
DEFAULT_NUM_QUESTIONS = 15
MIN_QUESTIONS = 5
MAX_QUESTIONS = 50
QUESTION_DIFFICULTY_LEVELS = ["easy", "medium", "hard"]

# Study Notes Settings
NOTES_FORMATS = ["bullet", "detailed", "outline"]
DEFAULT_NOTES_FORMAT = "detailed"

# Summarization Settings
SUMMARY_LENGTHS = ["short", "medium", "detailed"]
DEFAULT_SUMMARY_LENGTH = "medium"

# Study Plan Settings
DEFAULT_STUDY_DAYS = 7
MIN_STUDY_DAYS = 1
MAX_STUDY_DAYS = 30

# Text Processing Settings
READING_SPEED_WPM = 200  # Words per minute
KEY_TERMS_COUNT = 15
SENTENCES_PER_SUMMARY = {
    "short": 3,
    "medium": 5,
    "detailed": 8
}

# Output Settings
EXPORT_FORMATS = ["json", "txt", "pdf"]
DEFAULT_EXPORT_FORMAT = "json"
ENABLE_MARKDOWN_FORMATTING = True

# API Settings
API_HOST = "0.0.0.0"
API_PORT = 5000
API_DEBUG = True
API_ENABLE_CORS = True

# Database Settings (Future)
DATABASE_ENABLED = False
DATABASE_TYPE = "sqlite"  # sqlite, postgresql, mongodb
DATABASE_PATH = "./study_bot.db"

# Logging Settings
LOGGING_ENABLED = True
LOG_LEVEL = "INFO"
LOG_FILE = "study_bot.log"

# Feature Flags
ENABLE_PDF_SUPPORT = False  # Requires PyPDF2
ENABLE_IMAGE_OCR = False    # Requires pytesseract
ENABLE_TRANSLATION = False  # Requires googletrans
ENABLE_AUDIO = False        # Requires pydub

# Model Settings (For future NLP enhancements)
USE_ADVANCED_NLP = False
NLP_MODEL = "small"  # small, medium, large
CACHE_ENABLED = True
CACHE_SIZE_MB = 100

# Performance Settings
PARALLEL_PROCESSING = True
MAX_WORKERS = 4
REQUEST_TIMEOUT_SECONDS = 30

# Customization
APP_NAME = "Study Bot"
APP_VERSION = "1.0.0"
ORGANIZATION = "Study Bot"
THEME = "light"  # light, dark
LANGUAGE = "en"  # en, ta, hi

# Advanced Settings
STRICT_MODE = True  # Only use provided content, no external knowledge
VALIDATE_CONTENT = True
REMOVE_DUPLICATES = True
NORMALIZE_TEXT = True

def get_config():
    """Get configuration as dictionary"""
    return {
        "content": {
            "min_length": MIN_CONTENT_LENGTH,
            "max_length": MAX_CONTENT_LENGTH,
        },
        "mcq": {
            "default_count": DEFAULT_NUM_QUESTIONS,
            "min": MIN_QUESTIONS,
            "max": MAX_QUESTIONS,
        },
        "notes": {
            "formats": NOTES_FORMATS,
            "default_format": DEFAULT_NOTES_FORMAT,
        },
        "api": {
            "host": API_HOST,
            "port": API_PORT,
            "debug": API_DEBUG,
        },
        "features": {
            "pdf": ENABLE_PDF_SUPPORT,
            "ocr": ENABLE_IMAGE_OCR,
            "translation": ENABLE_TRANSLATION,
        }
    }

if __name__ == "__main__":
    import json
    config = get_config()
    print(json.dumps(config, indent=2))
