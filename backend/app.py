from flask import Flask, render_template, request, redirect, session, g, url_for, jsonify, send_from_directory, flash
import sqlite3, os, json
from deep_translator import GoogleTranslator
from typing import Optional, List, Tuple, Any, Union
from functools import wraps
from world_cities import WORLD_CITIES
# Import API Blueprints
from api.chat import chat_bp
from api.emergency import emergency_bp
from api.feedback import feedback_bp
from api.translation import translation_bp
app = Flask(__name__,
    template_folder='../frontend/templates',
    static_folder='../frontend/static'
)
app.secret_key = os.environ.get('FLASK_SECRET', 'supersecretkey')
# Register API Blueprints
app.register_blueprint(chat_bp)
app.register_blueprint(emergency_bp)
app.register_blueprint(feedback_bp)
app.register_blueprint(translation_bp)
DATABASE = os.path.join(os.path.dirname(__file__), 'database.db')
EMERGENCY_DATA_PATH = os.path.join(os.path.dirname(__file__), 'src', 'data', 'emergencyNumbers.json')
try:
    with open(EMERGENCY_DATA_PATH, 'r', encoding='utf-8') as f:
        emergency_data = json.load(f)
except FileNotFoundError:
    emergency_data = {"countries": {}}
def get_db():
    """
    Get database connection from Flask's g object (request-scoped).
    Creates connection if doesn't exist.
    """
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db
def translate_text(s: str, to_lang: Optional[str] = None):
    """
    Translate text to specified language using Google Translator.    
    If to_lang is not provided, uses user's session language (defaults to 'en').
    Supported languages (codes):
    - 'en': English
    - 'te': Telugu
    - 'hi': Hindi
    - 'ta': Tamil
    - 'kn': Kannada
    Args:
        s (str): Text to translate
        to_lang (str): Target language code. If None, reads from session['language']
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
        translator = GoogleTranslator(source='auto', target=target)
        return translator.translate(s)
    except Exception as e:
        try:
            translator = GoogleTranslator(source_language='auto', target_language=target)
            return translator.translate(s)
        except Exception as e:
            return s
def translate_filter(s: str, to_lang: Optional[str] = None):
    """Jinja2 filter wrapper that reads from session."""
    try:
        if to_lang is None:
            to_lang = session.get('language', 'en')
    except:
        to_lang = 'en'
    to_lang = str(to_lang) if to_lang is not None else 'en'
    return translate_text(s, to_lang)
app.jinja_env.filters['trans'] = translate_filter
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
    from src.chatbot.intent_recognition import ChatbotIntentRecognizer
    recognizer = ChatbotIntentRecognizer(
        emergency_data_path=os.path.join(os.path.dirname(__file__), 'src', 'data', 'emergencyNumbers.json')
    )
    # Use the enhanced intent recognition system
    intent = recognizer.identify_intent(text_en)
    response = recognizer.generate_response(intent, text_en)
    return response
def query_db(query, args=(), one=False) -> Union[Tuple[Any, ...], List[Tuple[Any, ...]], None]:
    """
    Execute a database query and return results.
    Args:
        query (str): SQL query string
        args (tuple): Query parameters
        one (bool): If True, return single row; else return all rows
    Returns:
        tuple or list: Single row, all rows, or None
    """
    cur = get_db().cursor()
    cur.execute(query, args)
    rv = cur.fetchall()
    get_db().commit()
    cur.close()
    return (rv[0] if rv else None) if one else rv
@app.route('/set_language', methods=['POST'])
def set_language():
    """Set user's preferred language in session."""
    lang = (request.get_json() or {}).get('language', 'en')
    if lang in ['en', 'te', 'hi', 'ta', 'kn']:
        session['language'] = lang
    return jsonify({'status': 'ok', 'language': session.get('language', 'en')})
@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()
def login_required(f):
    """
    Decorator to require user login for specific routes.
    Redirects to home page with login_required parameter if user not logged in.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('user') and not session.get('admin'):
            return redirect(url_for('home', login_required='true'))
        return f(*args, **kwargs)
    return decorated_function
@app.route('/')
def home():
    return render_template('home.html')
@app.route('/register', methods=['GET','POST'])
def register():
    alert = request.args.get('alert')
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        existing_user = query_db('SELECT * FROM users WHERE email=?', (email,), one=True)
        if existing_user:
            return render_template('register.html', error='Email already registered')
        result = query_db('INSERT INTO users(name,email,password) VALUES(?,?,?)', (name,email,password))        
        new_user = query_db('SELECT id FROM users WHERE email=? ORDER BY id DESC LIMIT 1', (email,), one=True)
        if new_user:
            user_id = new_user[0]
            query_db('INSERT INTO registration_activity(user_id, name, email, ip_address) VALUES(?,?,?,?)', 
                    (user_id, name, email, request.remote_addr))        
        return redirect(url_for('home', registered='true'))
    return render_template('register.html', alert=alert)
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = query_db('SELECT * FROM users WHERE email=? AND password=?', (email,password), one=True)
        if user:
            session['user'] = {'id': user[0], 'name': user[1], 'email': user[2]}
            query_db('INSERT INTO login_activity(user_id, email, ip_address) VALUES(?,?,?)', 
                    (user[0], user[2], request.remote_addr))
            return redirect(url_for('home'))
        return render_template('login.html', error='Invalid Credentials')
    return render_template('login.html')
@app.route('/admin', methods=['GET','POST'])
def admin_login():
    if request.method == 'POST':
        if request.form['email'] == 'admin@gmail.com' and request.form['password'] == 'admin':
            session['admin'] = True
            return redirect('/admin/dashboard')
        return render_template('admin_login.html', error='Invalid Admin Login')
    return render_template('admin_login.html')
@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin'):
        return redirect('/admin')
    return render_template('admin_dashboard.html')
@app.route('/admin/cities', methods=['GET','POST'])
def manage_cities():
    if not session.get('admin'):
        return redirect('/admin')
    if request.method == 'POST':
        city = request.form['city']
        query_db('INSERT INTO cities(name) VALUES(?)', (city,))
    cities = query_db('SELECT * FROM cities')
    return render_template('manage_cities.html', cities=cities)
@app.route('/admin/places', methods=['GET','POST'])
def manage_places():
    if not session.get('admin'):
        return redirect('/admin')
    if request.method == 'POST':
        name = request.form['name']
        link = request.form['link']
        timing = request.form['timing']
        cost = request.form['cost']
        dos = request.form['dos']
        nodos = request.form['nodos']
        query_db('INSERT INTO places(name, link, timing, cost, dos, nodos) VALUES(?,?,?,?,?,?)',
                 (name, link, timing, cost, dos, nodos))
    places = query_db('SELECT * FROM places')
    return render_template('manage_places.html', places=places)
@app.route('/admin/hotels', methods=['GET','POST'])
def manage_hotels():
    if not session.get('admin'):
        return redirect('/admin')
    if request.method == 'POST':
        name = request.form['name']
        location = request.form['location']
        price = request.form['price']
        query_db('INSERT INTO hotels(name,location,price) VALUES(?,?,?)', (name, location, price))
    hotels = query_db('SELECT * FROM hotels')
    return render_template('manage_hotels.html', hotels=hotels)
@app.route('/admin/emergency', methods=['GET','POST'])
def manage_emergency():
    if not session.get('admin'):
        return redirect('/admin')
    if request.method == 'POST':
        type_ = request.form['type']
        number = request.form['number']
        query_db('INSERT INTO emergency(type,number) VALUES(?,?)', (type_, number))
    data = query_db('SELECT * FROM emergency')
    return render_template('manage_emergency.html', data=data)
@app.route('/admin/feedbacks')
def view_feedbacks():
    if not session.get('admin'):
        return redirect('/admin')
    feedbacks = query_db('SELECT * FROM feedback')
    return render_template('view_feedbacks.html', feedbacks=feedbacks)
@app.route('/admin/users')
def view_users():
    if not session.get('admin'):
        return redirect('/admin')
    users = query_db('SELECT * FROM users')
    login_activities = query_db('''SELECT la.*, u.name FROM login_activity la 
                                  LEFT JOIN users u ON la.user_id = u.id 
                                  ORDER BY la.login_time DESC LIMIT 50''')
    registration_activities = query_db('''SELECT ra.*, u.name FROM registration_activity ra 
                                          LEFT JOIN users u ON ra.user_id = u.id 
                                          ORDER BY ra.registration_time DESC LIMIT 50''')
    return render_template('admin_users.html', 
                          users=users, 
                          login_activities=login_activities, 
                          registration_activities=registration_activities)
@app.route('/cities', methods=['GET', 'POST'])
@login_required
def cities_view():
    search_query = request.args.get('search', '').strip()
    selected_city = request.args.get('city', '').strip()
    cities = []
    selected_city_details = None
    if selected_city:
        selected_city_results = query_db('SELECT * FROM cities WHERE name = ?', (selected_city,))
        if selected_city_results:
            city_row = selected_city_results[0]
            selected_city_details = {
                'name': city_row[1],
                'description': city_row[4] if len(city_row) > 4 else None,
                'country': city_row[5] if len(city_row) > 5 else None,
                'region': city_row[6] if len(city_row) > 6 else None,
                'population': city_row[7] if len(city_row) > 7 else None,
                'highlights': city_row[8] if len(city_row) > 8 else None,
                'safety_info': city_row[9] if len(city_row) > 9 else None,
                'infrastructure': city_row[10] if len(city_row) > 10 else None,
                'project_integration': city_row[11] if len(city_row) > 11 else None
            }
        else:
            selected_city_details = {
                'name': selected_city,
                'description': None,
                'country': None,
                'region': None,
                'population': None,
                'highlights': None,
                'safety_info': None,
                'infrastructure': None,
                'project_integration': None
            }
        cities = [(0, selected_city)]
    elif search_query:
        if len(search_query) == 1 and search_query.isalpha():
            filtered_cities = [city for city in WORLD_CITIES if city.lower().startswith(search_query.lower())]
            cities = [(0, city) for city in filtered_cities]
        else:
            cities = query_db('SELECT * FROM cities WHERE name LIKE ?', ('%' + search_query + '%',))
            if not cities:
                cities = [(0, search_query)]
    else:
        cities = query_db('SELECT * FROM cities')
    
    return render_template('cities.html', cities=cities, search_query=search_query, 
                         selected_city=selected_city, world_cities=WORLD_CITIES,
                         selected_city_details=selected_city_details)
@app.route('/places')
@login_required
def places_view():
    search_query = request.args.get('search', '').strip()
    selected_place = request.args.get('place', '').strip()
    places = []
    selected_place_details = None
    if selected_place:
        selected_place_results = query_db('SELECT * FROM places WHERE name = ?', (selected_place,))
        if selected_place_results:
            place_row = selected_place_results[0]
            selected_place_details = {
                'name': place_row[1],
                'link': place_row[2] if len(place_row) > 2 else None,
                'timing': place_row[3] if len(place_row) > 3 else None,
                'cost': place_row[4] if len(place_row) > 4 else None,
                'dos': place_row[5] if len(place_row) > 5 else None,
                'nodos': place_row[6] if len(place_row) > 6 else None
            }
        else:
            selected_place_details = {
                'name': selected_place,
                'link': None,
                'timing': None,
                'cost': None,
                'dos': None,
                'nodos': None
            }
        places = [(0, selected_place)]
    elif search_query:
        db_places = query_db('SELECT * FROM places WHERE name LIKE ?', ('%' + search_query + '%',))
        places = [(place[0], place[1]) for place in (db_places or [])]
        places.sort(key=lambda x: x[1].lower())
        if not places:
            places = [(0, search_query)]
    else:
        db_places = query_db('SELECT * FROM places')
        places = [(place[0], place[1]) for place in (db_places or [])]
        places.sort(key=lambda x: x[1].lower())
    return render_template('places.html', places=places, search_query=search_query, 
                         selected_place=selected_place, selected_place_details=selected_place_details)
@app.route('/places/<city_name>')
@login_required
def places_by_city(city_name):
    all_places = query_db('SELECT * FROM places') or []
    filtered_places = []
    city_name_lower = city_name.lower()
    if city_name_lower == "srikakulam":
        for place in all_places:
            if "srikakulam" in place[1].lower():
                filtered_places.append(place)
    else:
        filtered_places = []
    
    return render_template('places.html', places=filtered_places, city_name=city_name)
@app.route('/hotels')
@login_required
def hotels_view():
    near_place = request.args.get('near', '').strip()
    search_query = request.args.get('search', '').strip()
    selected_hotel_id = request.args.get('hotel_id', '').strip()
    if selected_hotel_id:
        selected_hotel = query_db('SELECT * FROM hotels WHERE id = ?', (selected_hotel_id,))
        if selected_hotel:
            hotel = selected_hotel[0]
            return render_template('hotels.html', 
                                 selected_hotel=True,
                                 selected_hotel_name=hotel[1],
                                 selected_hotel_location=hotel[2])
        else:
            pass
    if near_place:
        if search_query:
            hotels = query_db('SELECT * FROM hotels WHERE name LIKE ? OR location LIKE ?', 
                            ('%' + search_query + '%', '%' + search_query + '%'))
            return render_template('hotels.html', hotels=hotels, near_place=near_place, search_query=search_query)
        else:
            hotels = query_db('SELECT * FROM hotels')
            return render_template('hotels.html', hotels=hotels, near_place=near_place)
    else:
        if search_query:
            hotels = query_db('SELECT * FROM hotels WHERE name LIKE ? OR location LIKE ?', 
                            ('%' + search_query + '%', '%' + search_query + '%'))
            return render_template('hotels.html', hotels=hotels, search_query=search_query)
        else:
            hotels = query_db('SELECT * FROM hotels')
            return render_template('hotels.html', hotels=hotels)
@app.route('/emergency')
@login_required
def emergency_view():
    search_query = request.args.get('search', '').strip()
    if search_query:
        emergency_contacts = []
        if search_query in emergency_data.get('cityAliases', {}):
            country_name = emergency_data['cityAliases'][search_query]
            if country_name in emergency_data['countries']:
                numbers = emergency_data['countries'][country_name]
                emergency_contacts.append({
                    'country': search_query,
                    'police': numbers.get('police', 'Not available'),
                    'ambulance': numbers.get('ambulance', 'Not available'),
                    'fire': numbers.get('fire', 'Not available'),
                    'general': numbers.get('general', 'Not available')
                })
        else:
            if search_query in emergency_data['countries']:
                numbers = emergency_data['countries'][search_query]
                emergency_contacts.append({
                    'country': search_query,
                    'police': numbers.get('police', 'Not available'),
                    'ambulance': numbers.get('ambulance', 'Not available'),
                    'fire': numbers.get('fire', 'Not available'),
                    'general': numbers.get('general', 'Not available')
                })
            elif search_query in emergency_data.get('historicalCountries', {}):
                mapped_country = emergency_data['historicalCountries'][search_query]
                if mapped_country in emergency_data['countries']:
                    numbers = emergency_data['countries'][mapped_country]
                    emergency_contacts.append({
                        'country': f"{search_query} (now {mapped_country})",
                        'police': numbers.get('police', 'Not available'),
                        'ambulance': numbers.get('ambulance', 'Not available'),
                        'fire': numbers.get('fire', 'Not available'),
                        'general': numbers.get('general', 'Not available')
                    })
                elif mapped_country == "Multiple countries in Central America":
                    emergency_contacts.append({
                        'country': search_query,
                        'police': "Varies by country",
                        'ambulance': "Varies by country",
                        'fire': "Varies by country",
                        'general': "Varies by country",
                        'note': "Historical federation that included present-day Costa Rica, El Salvador, Guatemala, Honduras, and Nicaragua. Each country now has its own emergency numbers."
                    })
            else:
                city_matches = []
                for city, country in emergency_data.get('cityAliases', {}).items():
                    if search_query.lower() in city.lower():
                        city_matches.append((city, country))
                country_matches = []
                for country in emergency_data['countries']:
                    if search_query.lower() in country.lower():
                        country_matches.append(country)
                historical_matches = []
                for historical_country, modern_country in emergency_data.get('historicalCountries', {}).items():
                    if search_query.lower() in historical_country.lower():
                        historical_matches.append((historical_country, modern_country))
                for city, country_name in city_matches:
                    if country_name in emergency_data['countries']:
                        numbers = emergency_data['countries'][country_name]
                        emergency_contacts.append({
                            'country': city,
                            'police': numbers.get('police', 'Not available'),
                            'ambulance': numbers.get('ambulance', 'Not available'),
                            'fire': numbers.get('fire', 'Not available'),
                            'general': numbers.get('general', 'Not available')
                        })
                for country_name in country_matches:
                    numbers = emergency_data['countries'][country_name]
                    emergency_contacts.append({
                        'country': country_name,
                        'police': numbers.get('police', 'Not available'),
                        'ambulance': numbers.get('ambulance', 'Not available'),
                        'fire': numbers.get('fire', 'Not available'),
                        'general': numbers.get('general', 'Not available')
                    })
                for historical_country, modern_country in historical_matches:
                    if modern_country in emergency_data['countries']:
                        numbers = emergency_data['countries'][modern_country]
                        emergency_contacts.append({
                            'country': f"{historical_country} (now {modern_country})",
                            'police': numbers.get('police', 'Not available'),
                            'ambulance': numbers.get('ambulance', 'Not available'),
                            'fire': numbers.get('fire', 'Not available'),
                            'general': numbers.get('general', 'Not available')
                        })
                    elif modern_country == "Multiple countries in Central America":
                        emergency_contacts.append({
                            'country': historical_country,
                            'police': "Varies by country",
                            'ambulance': "Varies by country",
                            'fire': "Varies by country",
                            'general': "Varies by country",
                            'note': "Historical federation that included present-day Costa Rica, El Salvador, Guatemala, Honduras, and Nicaragua. Each country now has its own emergency numbers."
                        })
        return render_template('emergency.html', 
                             search_query=search_query,
                             emergency_contacts=emergency_contacts)
    else:
        return render_template('emergency.html')
@app.route('/emergency/all')
@login_required
def emergency_all_view():
    """Display all emergency contact names (countries, cities, historical countries, places)"""
    countries = sorted(list(emergency_data.get('countries', {}).keys()))
    city_aliases = sorted(list(emergency_data.get('cityAliases', {}).keys()))
    historical_countries = sorted(list(emergency_data.get('historicalCountries', {}).keys()))
    db_places = query_db('SELECT * FROM places') or []
    places = sorted([p[1] for p in db_places])
    return render_template('emergency_all.html', 
                         countries=countries,
                         city_aliases=city_aliases,
                         historical_countries=historical_countries,
                         places=places)
@app.route('/api/emergency/countries')
@login_required
def api_emergency_countries():
    """Return JSON list of countries available in emergency data."""
    countries = sorted(list(emergency_data.get('countries', {}).keys()))
    return jsonify({'countries': countries})
@app.route('/api/emergency/cities')
@login_required
def api_emergency_cities():
    """Return JSON mapping of city aliases to their country name."""
    return jsonify({'cityAliases': emergency_data.get('cityAliases', {})})
@app.route('/chat')
@login_required
def chat():
    """Render chatbot UI page."""
    return render_template('chat.html')
@app.route('/translator')
@login_required
def translator():
    """Render universal translator page."""
    return render_template('translator.html')
@app.route('/feedback')
@login_required
def feedback():
    """Render feedback page."""
    return render_template('feedback.html')
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')
@app.route('/sw.js')
def serve_sw():
    return send_from_directory('../frontend/static', 'sw.js')
@app.route('/offline.html')
def serve_offline():
    return send_from_directory('../frontend/static', 'offline.html')
if __name__ == '__main__':
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute("""CREATE TABLE users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password TEXT
        )""")
        c.execute("""CREATE TABLE cities(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            latitude REAL,
            longitude REAL,
            description TEXT,
            country TEXT,
            region TEXT,
            population TEXT,
            highlights TEXT,
            safety_info TEXT,
            infrastructure TEXT,
            project_integration TEXT
        )""")
        c.execute("""CREATE TABLE places(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            link TEXT,
            timing TEXT,
            cost TEXT,
            dos TEXT,
            nodos TEXT
        )""")
        c.execute("""CREATE TABLE hotels(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            location TEXT,
            price TEXT
        )""")
        c.execute("""CREATE TABLE emergency(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            number TEXT
        )""")
        c.execute("""CREATE TABLE IF NOT EXISTS feedback(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT,
            rating INTEGER DEFAULT 0
        )""")
        c.execute("""CREATE TABLE login_activity(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            email TEXT,
            login_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            ip_address TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )""")
        c.execute("""CREATE TABLE registration_activity(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT,
            email TEXT,
            registration_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            ip_address TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )""")
        conn.commit()
        conn.close()
    app.run(debug=True, host='0.0.0.0')