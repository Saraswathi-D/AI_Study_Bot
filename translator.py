from deep_translator import GoogleTranslator
from langdetect import detect
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def translate_text(text, target_lang):
    """
    Modular translation helper:
    1. Detects source language automatically.
    2. Skips translation if target is 'Original' or matches source.
    3. Handles long text via chunking.
    4. Provides robust error handling.
    """
    if not text or not text.strip():
        return text

    if target_lang == "Original":
        return text

    try:
        # Detect source language
        try:
            source_lang = detect(text)
        except Exception as e:
            logger.warning(f"Language detection failed: {e}")
            source_lang = 'auto' # Fallback for deep-translator

        # Skip if already in target language
        if source_lang == target_lang:
            return text

        # Handle long text by chunking (GoogleTranslator limit is usually 5000 chars)
        max_chunk = 4500
        translator = GoogleTranslator(source=source_lang, target=target_lang)
        
        if len(text) > max_chunk:
            chunks = [text[i:i+max_chunk] for i in range(0, len(text), max_chunk)]
            translated_chunks = []
            for chunk in chunks:
                translated_chunks.append(translator.translate(chunk))
            return " ".join(translated_chunks)
        else:
            return translator.translate(text)

    except Exception as e:
        logger.error(f"Translation error (Target: {target_lang}): {e}")
        # Return original text on failure to avoid breaking the application
        return text
