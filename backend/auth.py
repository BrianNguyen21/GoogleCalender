"""
OAuth 2.0 authentication utilities for Google Calendar
"""
import os
from google_auth_oauthlib.flow import Flow

def credentials_to_dict(credentials):
    """Convert credentials to dictionary format"""
    return {
        'token': credentials.token,
        'refresh_token': credentials.refresh_token,
        'token_uri': credentials.token_uri,
        'client_id': credentials.client_id,
        'client_secret': credentials.client_secret,
        'scopes': credentials.scopes
    }

def get_oauth_flow():
    """Create OAuth flow using either environment variables or credentials.json"""
    
    # Import config values locally to avoid circular imports
    from config import (
        SCOPES, GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, 
        REDIRECT_URI, CLIENT_SECRETS_FILE
    )
    
    # Try environment variables first
    if GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET:
        print("🔑 Using OAuth credentials from environment variables")
        
        # Create client config from environment variables
        client_config = {
            "web": {
                "client_id": GOOGLE_CLIENT_ID,
                "client_secret": GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [REDIRECT_URI]
            }
        }
        
        flow = Flow.from_client_config(
            client_config,
            scopes=SCOPES,
            redirect_uri=REDIRECT_URI
        )
        return flow
    
    # Fallback to credentials.json file
    elif os.path.exists(CLIENT_SECRETS_FILE):
        print("📄 Using OAuth credentials from credentials.json file")
        
        flow = Flow.from_client_secrets_file(
            CLIENT_SECRETS_FILE,
            scopes=SCOPES,
            redirect_uri=REDIRECT_URI
        )
        return flow
    
    else:
        raise FileNotFoundError(
            "No OAuth credentials found. Please either:\n"
            "1. Set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET environment variables, OR\n"
            "2. Place credentials.json file in the backend directory"
        )
