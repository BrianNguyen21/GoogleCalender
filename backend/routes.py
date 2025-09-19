"""
Flask routes for Google Calendar Integration
"""
import os
from flask import request, redirect, session, jsonify
from google.oauth2.credentials import Credentials

def configure_routes(app):
    """Configure all Flask routes"""
    
    @app.route('/')
    def index():
        """Basic health check endpoint"""
        
        # Import config locally to avoid circular imports
        from config import CLIENT_SECRETS_FILE
        
        # Check configuration status
        config_status = {
            'env_vars': bool(os.environ.get('GOOGLE_CLIENT_ID') and os.environ.get('GOOGLE_CLIENT_SECRET')),
            'credentials_file': os.path.exists(CLIENT_SECRETS_FILE),
            'dotenv_available': 'dotenv' in globals()
        }
        
        return {
            'status': 'Google Calendar Integration Backend is running',
            'configuration': config_status,
            'endpoints': {
                'authorize': '/authorize',
                'callback': '/oauth2callback',
                'events': '/events'
            }
        }

    @app.route('/events')
    def get_events():
        """Get list of available events"""
        from events import get_event_list
        return jsonify({
            'events': get_event_list()
        })

    @app.route('/authorize')
    def authorize():
        """Initiate the OAuth 2.0 authorization flow"""
        try:
            # Import functions locally
            from auth import get_oauth_flow
            from config import FRONTEND_URL
            
            # Check if this is a custom event or preset event
            event_type = request.args.get('event_type', 'preset')
            
            if event_type == 'custom':
                # Store custom event data in session
                custom_event = {
                    'title': request.args.get('title', ''),
                    'description': request.args.get('description', ''),
                    'start_datetime': request.args.get('start_datetime', ''),
                    'end_datetime': request.args.get('end_datetime', ''),
                    'location': request.args.get('location', '')
                }
                session['event_type'] = 'custom'
                session['custom_event'] = custom_event
            else:
                # Get preset event ID from query parameters (default to 'kickoff')
                event_id = request.args.get('event_id', 'kickoff')
                session['event_type'] = 'preset'
                session['event_id'] = event_id
            
            # Get the OAuth flow
            flow = get_oauth_flow()
            
            # Generate the authorization URL
            authorization_url, state = flow.authorization_url(
                access_type='offline',
                prompt='consent',
                include_granted_scopes='true'
            )
            
            # Store the state in the session for security
            session['state'] = state
            
            # Redirect the user to Google's OAuth 2.0 consent screen
            return redirect(authorization_url)
            
        except FileNotFoundError as error:
            print(f"Configuration error: {error}")
            return redirect(f'{FRONTEND_URL}?status=error&message=credentials_missing')
        except Exception as error:
            print(f'Authorization error: {error}')
            return redirect(f'{FRONTEND_URL}?status=error&message=authorization_failed')

    @app.route('/oauth2callback')
    def oauth2callback():
        """Handle the OAuth 2.0 callback from Google"""
        try:
            # Import functions locally
            from auth import get_oauth_flow, credentials_to_dict
            from calendar_service import create_calendar_event, create_custom_event
            from config import FRONTEND_URL
            
            # Verify the state parameter for security
            state = session.get('state')
            if not state or state != request.args.get('state'):
                return redirect(f'{FRONTEND_URL}?status=error&message=invalid_state')
            
            # Get the OAuth flow
            flow = get_oauth_flow()
            flow.state = state
            
            # Fetch the access token using the authorization code
            authorization_response = request.url
            flow.fetch_token(authorization_response=authorization_response)
            
            # Get the credentials
            credentials = flow.credentials
            
            # Store credentials in session (in production, use a more secure method)
            session['credentials'] = credentials_to_dict(credentials)
            
            # Check event type and create appropriate event
            event_type = session.get('event_type', 'preset')
            
            if event_type == 'custom':
                # Create custom event
                custom_event_data = session.get('custom_event', {})
                success, result = create_custom_event(credentials, custom_event_data)
                event_summary = custom_event_data.get('title', 'Custom Event')
            else:
                # Create preset event
                event_id = session.get('event_id', 'kickoff')
                success, result = create_calendar_event(credentials, event_id)
                event_summary = result.get('summary', 'Event') if success else 'Event'
            
            if success:
                print(f'Event created successfully: {result}')
                return redirect(f'{FRONTEND_URL}?status=success&summary={event_summary}')
            else:
                print(f'Failed to create event: {result}')
                return redirect(f'{FRONTEND_URL}?status=error&message=event_creation_failed')
                
        except Exception as error:
            print(f'Callback error: {error}')
            return redirect(f'{FRONTEND_URL}?status=error&message=callback_failed')

    @app.route('/revoke')
    def revoke():
        """Revoke the stored credentials (optional endpoint for cleanup)"""
        if 'credentials' not in session:
            return {'message': 'No credentials to revoke'}
        
        credentials = Credentials(**session['credentials'])
        
        try:
            # Revoke the credentials
            from google.auth.transport.requests import Request
            revoke = Request()
            credentials.revoke(revoke)
            
            # Clear the session
            session.clear()
            
            return {'message': 'Credentials revoked successfully'}
        except Exception as error:
            return {'error': f'Failed to revoke credentials: {error}'}

    return app
