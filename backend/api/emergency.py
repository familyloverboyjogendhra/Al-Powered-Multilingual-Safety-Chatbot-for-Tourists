"""
Emergency API endpoints for the Safety Chatbot.
Handles emergency contact information and related functionality.
"""

from flask import Blueprint, request, jsonify, session
import os
import json

# Create Blueprint for emergency routes
emergency_bp = Blueprint('emergency', __name__)


# Load emergency data
EMERGENCY_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'src', 'data', 'emergencyNumbers.json')
try:
    with open(EMERGENCY_DATA_PATH, 'r', encoding='utf-8') as f:
        emergency_data = json.load(f)
except FileNotFoundError:
    emergency_data = {"countries": {}}


def login_required(f):
    """
    Decorator to require user login for specific routes.
    """
    from functools import wraps
    from flask import redirect, url_for
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('user') and not session.get('admin'):
            return redirect(url_for('home', login_required='true'))
        return f(*args, **kwargs)
    return decorated_function


@emergency_bp.route('/api/emergency/countries')
@login_required
def api_emergency_countries():
    """Return JSON list of countries available in emergency data."""
    countries = sorted(list(emergency_data.get('countries', {}).keys()))
    return jsonify({'countries': countries})


@emergency_bp.route('/api/emergency/cities')
@login_required
def api_emergency_cities():
    """Return JSON mapping of city aliases to their country name."""
    return jsonify({'cityAliases': emergency_data.get('cityAliases', {})})


@emergency_bp.route('/api/emergency/places')
@login_required
def api_emergency_places():
    """Return JSON list of places from the database with mapped country and emergency numbers."""
    import sys
    import os
    # Add parent directory to path to allow imports
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
    from app import query_db
    
    try:
        db_places = query_db('SELECT * FROM places') or []
        result = []
        for p in db_places:
            name = p[1]
            mapped_country = None
            mapped_city = None
            for city_alias, country in emergency_data.get('cityAliases', {}).items():
                if city_alias.lower() in name.lower():
                    mapped_city = city_alias
                    mapped_country = country
                    break
            if not mapped_country:
                for country in emergency_data.get('countries', {}).keys():
                    if country.lower() in name.lower():
                        mapped_country = country
                        break
            numbers = emergency_data.get('countries', {}).get(mapped_country, {})
            result.append({
                'place': name,
                'city': mapped_city,
                'country': mapped_country,
                'police': numbers.get('police', 'Not available'),
                'ambulance': numbers.get('ambulance', 'Not available'),
                'fire': numbers.get('fire', 'Not available'),
                'general': numbers.get('general', 'Not available')
            })
        return jsonify({'places': result})
    except Exception as e:
        print(f"Error in /api/emergency/places: {e}")
        return jsonify({'error': 'Failed to load places from database'}), 500


@emergency_bp.route('/api/emergency/place')
@login_required
def api_emergency_place():
    """Return emergency numbers for a given place (city or country)."""
    import sys
    import os
    # Add parent directory to path to allow imports
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
    from app import query_db
    
    place = (request.args.get('place') or '').strip()
    if not place:
        return jsonify({'error': 'Missing place parameter'}), 400

    try:
        db_place = query_db('SELECT * FROM places WHERE LOWER(name) = ?', (place.lower(),), one=True)
        if db_place:
            place_name = str(db_place[1])  # Ensure it's a string
            mapped_country = None
            mapped_city = None
            for city_alias, country in emergency_data.get('cityAliases', {}).items():
                if city_alias.lower() in place_name.lower():
                    mapped_city = city_alias
                    mapped_country = country
                    break
            if not mapped_country:
                for country in emergency_data.get('countries', {}).keys():
                    if country.lower() in place_name.lower():
                        mapped_country = country
                        break
            numbers = emergency_data.get('countries', {}).get(mapped_country, {})
            return jsonify({
                'place': place_name,
                'country': mapped_country or 'Unknown',
                'city': mapped_city,
                'police': numbers.get('police', 'Not available'),
                'ambulance': numbers.get('ambulance', 'Not available'),
                'fire': numbers.get('fire', 'Not available'),
                'general': numbers.get('general', 'Not available')
            })

        if place in emergency_data.get('cityAliases', {}):
            country_name = emergency_data['cityAliases'][place]
            numbers = emergency_data['countries'].get(country_name, {})
            return jsonify({
                'place': place,
                'country': country_name,
                'police': numbers.get('police', 'Not available'),
                'ambulance': numbers.get('ambulance', 'Not available'),
                'fire': numbers.get('fire', 'Not available'),
                'general': numbers.get('general', 'Not available')
            })

        if place in emergency_data.get('countries', {}):
            numbers = emergency_data['countries'][place]
            return jsonify({
                'place': place,
                'country': place,
                'police': numbers.get('police', 'Not available'),
                'ambulance': numbers.get('ambulance', 'Not available'),
                'fire': numbers.get('fire', 'Not available'),
                'general': numbers.get('general', 'Not available')
            })

        if place in emergency_data.get('historicalCountries', {}):
            mapped = emergency_data['historicalCountries'][place]
            if mapped in emergency_data.get('countries', {}):
                numbers = emergency_data['countries'][mapped]
                return jsonify({
                    'place': f"{place} (now {mapped})",
                    'country': mapped,
                    'police': numbers.get('police', 'Not available'),
                    'ambulance': numbers.get('ambulance', 'Not available'),
                    'fire': numbers.get('fire', 'Not available'),
                    'general': numbers.get('general', 'Not available')
                })
            elif mapped == "Multiple countries in Central America":
                return jsonify({
                    'place': place,
                    'country': 'Multiple countries',
                    'police': 'Varies by country',
                    'ambulance': 'Varies by country',
                    'fire': 'Varies by country',
                    'general': 'Varies by country',
                    'note': 'Historical federation that included present-day Costa Rica, El Salvador, Guatemala, Honduras, and Nicaragua.'
                })

        normalized = place.lower()
        for city, country in emergency_data.get('cityAliases', {}).items():
            if normalized in city.lower():
                numbers = emergency_data['countries'].get(country, {})
                return jsonify({
                    'place': city,
                    'country': country,
                    'police': numbers.get('police', 'Not available'),
                    'ambulance': numbers.get('ambulance', 'Not available'),
                    'fire': numbers.get('fire', 'Not available'),
                    'general': numbers.get('general', 'Not available')
                })
        for country, numbers in emergency_data.get('countries', {}).items():
            if normalized in country.lower():
                return jsonify({
                    'place': country,
                    'country': country,
                    'police': numbers.get('police', 'Not available'),
                    'ambulance': numbers.get('ambulance', 'Not available'),
                    'fire': numbers.get('fire', 'Not available'),
                    'general': numbers.get('general', 'Not available')
                })

        return jsonify({'error': f"No emergency numbers found for '{place}'."}), 404
    except Exception as e:
        print(f"Error in /api/emergency/place: {e}")
        return jsonify({'error': 'Database error occurred while fetching emergency details'}), 500