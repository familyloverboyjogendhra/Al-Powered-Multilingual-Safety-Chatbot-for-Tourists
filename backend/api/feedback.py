"""
Feedback API endpoints for the Safety Chatbot.
Handles user feedback submission and management.
"""

from flask import Blueprint, request, jsonify, session

# Create Blueprint for feedback routes
feedback_bp = Blueprint('feedback', __name__)


def login_required(f):
    """
    Decorator to require user login for specific routes.
    Returns JSON for API/AJAX requests, redirects for regular requests.
    """
    from functools import wraps
    from flask import redirect, url_for, jsonify
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('user') and not session.get('admin'):
            # Check if this is an API/AJAX request
            if request.is_json or request.headers.get('X-Requested-With') == 'XMLHttpRequest' or request.headers.get('Content-Type') == 'application/json':
                return jsonify({'success': False, 'error': 'Authentication required. Please log in to submit feedback.'}), 401
            # For regular browser requests, redirect to home with login prompt
            return redirect(url_for('home', login_required='true'))
        return f(*args, **kwargs)
    return decorated_function


@feedback_bp.route('/api/feedback', methods=['POST'])
@login_required
def api_feedback():
    """API endpoint to submit feedback."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'success': False, 'error': 'No data provided'}), 400
        
        name = data.get('name', '')
        email = data.get('email', '')
        rating = data.get('rating', 0)
        message = data.get('message', '')
        
        if not message:
            return jsonify({'success': False, 'error': 'Message is required'}), 400
        
        if not rating or not isinstance(rating, int) or rating < 1 or rating > 5:
            return jsonify({'success': False, 'error': 'Valid rating (1-5) is required'}), 400
        
        # Import with proper path setup to avoid relative import issues
        import sys
        import os
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
        from app import query_db
        
        try:
            query_db('''
                INSERT INTO feedback (name, email, rating, message)
                VALUES (?, ?, ?, ?)
            ''', (name, email, rating, message))
        except Exception as db_error:
            print(f"Database error: {db_error}")
            return jsonify({'success': False, 'error': 'Failed to save feedback to database'}), 500
        
        return jsonify({'success': True, 'message': 'Feedback submitted successfully'})
        
    except Exception as e:
        print(f"Error submitting feedback: {e}")
        # Return JSON error for API requests
        if request.is_json or request.headers.get('Content-Type') == 'application/json':
            return jsonify({'success': False, 'error': f'Server error: {str(e)}'}), 500
        # For non-AJAX requests, redirect to login
        from flask import redirect, url_for
        return redirect(url_for('home', login_required='true'))