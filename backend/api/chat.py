"""
Chat API endpoints for the Safety Chatbot.
Handles chatbot interactions and message processing.
"""

from flask import Blueprint, request, jsonify, session
import os
from typing import Optional

# Create Blueprint for chat routes
chat_bp = Blueprint('chat', __name__)
from src.chatbot.intent_recognition import ChatbotIntentRecognizer
import os


def detect_and_translate_to_english(text: str) -> str:
    """
    Detect the language of input text and translate to English if needed.
    
    Args:
        text (str): Input text in any language
        
    Returns:
        str: Text translated to English
    """
    if not text:
        return text
    
    try:
        from deep_translator import GoogleTranslator
        translator = GoogleTranslator(source='auto', target='english')
        return translator.translate(text)
    except Exception as e:
        return text


def is_request_unsafe(text_en: str):
    """
    Check if user input contains harmful keywords.
    
    Args:
        text_en (str): Text in English (already translated from user's language)
    
    Returns:
        bool: True if harmful content detected, False otherwise
    """
    bad_keywords = [
        'suicide','kill','murder','bomb','terror','attack','rape','porn','sex','explosive'
    ]
    t = text_en.lower()
    for kw in bad_keywords:
        if kw in t:
            return True
    return False


def generate_ai_reply(text_en: str):
    """
    Enhanced AI reply generator that handles location-specific queries in addition to emergencies and harmful content.
    """
    t = text_en.strip()
    low = t.lower()

    # Handle harmful content
    if any(k in low for k in ['suicide','kill','murder','rape','bomb','terror','explode','porn']):
        return "Sorry, I can't assist with that."

    # Handle emergency situations
    if any(k in low for k in ['emergency','help','ambulance','police','danger','injury','bleed']):
        return "If you are in immediate danger, call your local emergency services right away."

    # Import the enhanced intent recognizer
    recognizer = ChatbotIntentRecognizer(
        emergency_data_path=os.path.join(os.path.dirname(__file__), '..', 'src', 'data', 'emergencyNumbers.json')
    )
    
    # Use the enhanced intent recognition system
    intent = recognizer.identify_intent(text_en)
    response = recognizer.generate_response(intent, text_en)
    
    return response


def translate_text(s: str, to_lang: Optional[str] = None) -> str:
    """
    Translate text to specified language using Google Translator.
    
    Args:
        s (str): Text to translate
        to_lang (Optional[str]): Target language code. If None, reads from session['language']
    
    Returns:
        str: Translated text, or original if translation fails
    """
    if not s:
        return s

    if to_lang is None:
        try:
            to_lang = session.get('language', 'en')
        except:
            to_lang = 'en'
    
    to_lang = str(to_lang) if to_lang is not None else 'en'

    if to_lang == 'en':
        return s

    lang_map = {
        'en': 'english',
        'hi': 'hindi',
        'te': 'telugu',
        'ta': 'tamil',
        'kn': 'kannada',
        'es': 'spanish',
        'fr': 'french',
        'de': 'german',
        'ja': 'japanese',
        'zh': 'chinese',
        'ru': 'russian',
        'ar': 'arabic',
        'pt': 'portuguese',
        'it': 'italian',
        'ko': 'korean',
        'af': 'afrikaans',
        'sq': 'albanian',
        'am': 'amharic',
        'hy': 'armenian',
        'az': 'azerbaijani',
        'eu': 'basque',
        'be': 'belarusian',
        'bn': 'bengali',
        'bs': 'bosnian',
        'bg': 'bulgarian',
        'ca': 'catalan',
        'ceb': 'cebuano',
        'ny': 'chichewa',
        'zh-CN': 'chinese (simplified)',
        'zh-TW': 'chinese (traditional)',
        'co': 'corsican',
        'hr': 'croatian',
        'cs': 'czech',
        'da': 'danish',
        'nl': 'dutch',
        'eo': 'esperanto',
        'et': 'estonian',
        'tl': 'filipino',
        'fi': 'finnish',
        'fy': 'frisian',
        'gl': 'galician',
        'ka': 'georgian',
        'el': 'greek',
        'gu': 'gujarati',
        'ht': 'haitian creole',
        'ha': 'hausa',
        'haw': 'hawaiian',
        'iw': 'hebrew',
        'he': 'hebrew',
        'mr': 'marathi',
        'pa': 'punjabi',
        'ml': 'malayalam',
        'or': 'odia',
        'sd': 'sindhi',
        'ur': 'urdu',
        'ne': 'nepali',
        'si': 'sinhala',
        'my': 'myanmar',
        'km': 'khmer',
        'lo': 'lao',
        'th': 'thai',
        'vi': 'vietnamese',
        'id': 'indonesian',
        'ms': 'malay',
        'jw': 'javanese',
        'su': 'sundanese',
        'hu': 'hungarian',
        'is': 'icelandic',
        'ga': 'irish',
        'kk': 'kazakh',
        'ky': 'kyrgyz',
        'ku': 'kurdish',
        'lb': 'luxembourgish',
        'mk': 'macedonian',
        'mg': 'malagasy',
        'mt': 'maltese',
        'mi': 'maori',
        'mn': 'mongolian',
        'ps': 'pashto',
        'fa': 'persian',
        'pl': 'polish',
        'ro': 'romanian',
        'sm': 'samoan',
        'gd': 'scots gaelic',
        'sr': 'serbian',
        'st': 'sesotho',
        'sn': 'shona',
        'sk': 'slovak',
        'sl': 'slovenian',
        'so': 'somali',
        'sw': 'swahili',
        'sv': 'swedish',
        'tg': 'tajik',
        'tt': 'tatar',
        'tr': 'turkish',
        'tk': 'turkmen',
        'uk': 'ukrainian',
        'ug': 'uyghur',
        'uz': 'uzbek',
        'cy': 'welsh',
        'xh': 'xhosa',
        'yi': 'yiddish',
        'yo': 'yoruba',
        'zu': 'zulu'
    }
    target = lang_map.get(to_lang, 'english')
    
    try:
        from deep_translator import GoogleTranslator
        translator = GoogleTranslator(source='auto', target=target)
        return translator.translate(s)
    except Exception as e:
        try:
            from deep_translator import GoogleTranslator
            translator = GoogleTranslator(source_language='auto', target_language=target)
            return translator.translate(s)
        except Exception as e:
            return s


@chat_bp.route('/chat_api', methods=['POST'])
def chat_api():
    """Chat API: handle user messages and generate safety-checked replies."""
    data = request.get_json() or {}
    msg = (data.get('message') or '').strip()
    
    if not msg:
        return jsonify({'reply': '', 'error': 'No message provided'}), 400

    try:
        msg_en = detect_and_translate_to_english(msg)
    except Exception as e:
        msg_en = msg
        print(f"Language detection error: {e}")

    if is_request_unsafe(msg_en):
        reply_en = "Sorry, I can't assist with that."
    else:
        reply_en = generate_ai_reply(msg_en)
    
    user_language = session.get('language', 'en')
    if user_language != 'en':
        try:
            reply = translate_text(reply_en, user_language)
        except Exception as e:
            reply = reply_en
    else:
        reply = reply_en

    return jsonify({
        'reply': reply,
        'detected_language': 'en',
        'user_language': user_language
    })