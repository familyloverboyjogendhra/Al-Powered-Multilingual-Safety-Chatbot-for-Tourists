"""
Translation API endpoints for the Safety Chatbot.
Handles text translation functionality.
"""

from flask import Blueprint, request, jsonify

# Create Blueprint for translation routes
translation_bp = Blueprint('translation', __name__)


@translation_bp.route('/api/translate/universal', methods=['POST'])
def universal_translate():
    """
    Universal translation API endpoint that handles text translation.
    Supports auto-detection of source language.
    
    Expected JSON payload:
    {
        "text": "text to translate",
        "source_language": "auto" or language code,
        "target_language": "target language code"
    }
    
    Returns:
    {
        "original_text": "original text",
        "translated_text": "translated text",
        "detected_source": "detected language code"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'Missing text parameter'}), 400
        
        text = data['text'].strip()
        source_lang = data.get('source_language', 'auto')
        target_lang = data.get('target_language', 'en')
        
        if not text:
            return jsonify({'error': 'Empty text provided'}), 400
        
        if not target_lang:
            return jsonify({'error': 'Target language required'}), 400
        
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
            'zh-CN': 'chinese-simplified',
            'zh-TW': 'chinese-traditional',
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
            'my': 'myanmar (burmese)',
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
            'gd': 'scottish gaelic',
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
        
        # Fallback mapping for edge cases
        fallback_lang_map = {
            'chinese (simplified)': 'chinese-simplified',
            'chinese (traditional)': 'chinese-traditional',
            'myanmar': 'myanmar (burmese)',
            'scots gaelic': 'scottish gaelic'
        }
        
        target_full = lang_map.get(target_lang, 'english')
        
        # Apply fallback mapping if needed
        if target_full in fallback_lang_map:
            target_full = fallback_lang_map[target_full]
        
        source_full = lang_map.get(source_lang, 'auto') if source_lang != 'auto' else 'auto'
        if source_full and source_full in fallback_lang_map:
            source_full = fallback_lang_map[source_full]
        
        try:
            from deep_translator import GoogleTranslator
            
            if source_lang == 'auto':
                translator = GoogleTranslator(source='auto', target=target_full)
                translated_text = translator.translate(text)
                detected_source = 'auto'
            else:
                # Try with source language if provided
                try:
                    translator = GoogleTranslator(source=source_full, target=target_full)
                    translated_text = translator.translate(text)
                    detected_source = source_lang
                except Exception as e:
                    # If source language fails, fall back to auto-detection
                    translator = GoogleTranslator(source='auto', target=target_full)
                    translated_text = translator.translate(text)
                    detected_source = 'auto'
        
        except Exception as translate_error:
            # Provide more detailed error information
            error_msg = str(translate_error)
            print(f"Translation error for {source_lang} -> {target_lang}: {error_msg}")
            
            # Check for common errors
            if 'not supported' in error_msg.lower() or 'language' in error_msg.lower():
                return jsonify({
                    'error': f'Translation not available for this language pair. Please try a different target language.'
                }), 400
            elif 'network' in error_msg.lower() or 'connection' in error_msg.lower():
                return jsonify({
                    'error': 'Network error. Please check your internet connection.'
                }), 503
            else:
                return jsonify({'error': 'Translation service unavailable. Please try again.'}), 500
        
        return jsonify({
            'original_text': text,
            'translated_text': translated_text,
            'detected_source': detected_source
        })
        
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500