"""
Configuration settings for Google Calendar Integration
"""
import os

# Load environment variables from .env file if it exists
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✅ Loaded environment variables from .env file")
except ImportError:
    print("ℹ️  python-dotenv not installed. Using system environment variables only.")

# Allow insecure transport for local development
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'

# OAuth 2.0 configuration - supports both methods
SCOPES = ['https://www.googleapis.com/auth/calendar']

# Method 1: Environment variables (preferred for production)
GOOGLE_CLIENT_ID = os.environ.get('GOOGLE_CLIENT_ID')
GOOGLE_CLIENT_SECRET = os.environ.get('GOOGLE_CLIENT_SECRET')
REDIRECT_URI = os.environ.get('GOOGLE_REDIRECT_URI', 'http://localhost:5000/oauth2callback')
FRONTEND_URL = os.environ.get('FRONTEND_URL', 'http://localhost:3000')

# Method 2: Fallback to credentials.json file
CLIENT_SECRETS_FILE = 'credentials.json'

# Flask Configuration
FLASK_SECRET_KEY = os.environ.get('FLASK_SECRET_KEY', 'your-secret-key-change-this-in-production')
FLASK_DEBUG = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
