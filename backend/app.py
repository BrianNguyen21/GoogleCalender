"""
Main Flask application for Google Calendar Integration
Refactored version with organized file structure
"""
from flask import Flask
from routes import configure_routes
from config import FLASK_SECRET_KEY, FLASK_DEBUG, FRONTEND_URL, REDIRECT_URI

def create_app():
    """Application factory pattern"""
    app = Flask(__name__)
    app.secret_key = FLASK_SECRET_KEY
    
    # Configure CORS for development
    try:
        from flask_cors import CORS
        CORS(app, origins=[FRONTEND_URL])
        print("✅ CORS enabled")
    except ImportError:
        print("ℹ️  flask-cors not installed. CORS not enabled.")
    
    # Configure routes
    app = configure_routes(app)
    
    return app

if __name__ == '__main__':
    app = create_app()
    
    # Display configuration info
    print("\n" + "="*50)
    print("🚀 Google Calendar Integration Backend (Refactored)")
    print("="*50)
    
    import os
    if os.environ.get('GOOGLE_CLIENT_ID') and os.environ.get('GOOGLE_CLIENT_SECRET'):
        print("✅ Using environment variables for OAuth")
    elif os.path.exists('credentials.json'):
        print("✅ Using credentials.json for OAuth")
    else:
        print("❌ No OAuth configuration found!")
        print("   Set environment variables or add credentials.json")
    
    print(f"📡 Backend URL: http://localhost:5000")
    print(f"🎨 Frontend URL: {FRONTEND_URL}")
    print(f"🔄 Redirect URI: {REDIRECT_URI}")
    print("📅 Available endpoints:")
    print("   GET  /           - API status")
    print("   GET  /events     - List available events")
    print("   GET  /authorize  - Start OAuth flow")
    print("   GET  /oauth2callback - OAuth callback")
    print("   GET  /revoke     - Revoke credentials")
    print("="*50 + "\n")
    
    # Run the Flask development server
    app.run(
        debug=FLASK_DEBUG,
        host='localhost',
        port=5000
    )