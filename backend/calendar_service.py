"""
Google Calendar API service functions
"""
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from events import get_event_by_id
from datetime import datetime

def create_calendar_event(credentials, event_id='kickoff'):
    """Create a predefined event in the user's Google Calendar"""
    try:
        # Build the Calendar API service
        service = build('calendar', 'v3', credentials=credentials)
        
        # Get the event template
        event_template = get_event_by_id(event_id)
        if not event_template:
            return False, f"Event template '{event_id}' not found"
        
        # Insert the event into the primary calendar
        event_result = service.events().insert(calendarId='primary', body=event_template).execute()
        
        print(f'Event created: {event_result.get("htmlLink")}')
        return True, {
            'id': event_result.get('id'),
            'link': event_result.get('htmlLink'),
            'summary': event_template['summary']
        }
        
    except HttpError as error:
        print(f'An error occurred: {error}')
        return False, str(error)
    except Exception as error:
        print(f'An unexpected error occurred: {error}')
        return False, str(error)

def create_custom_event(credentials, event_data):
    """Create a custom event in the user's Google Calendar"""
    try:
        # Build the Calendar API service
        service = build('calendar', 'v3', credentials=credentials)
        
        # Create event object from custom data
        event = {
            'summary': event_data['title'],
            'description': event_data.get('description', ''),
            'start': {
                'dateTime': event_data['start_datetime'],
                'timeZone': 'America/Los_Angeles',
            },
            'end': {
                'dateTime': event_data['end_datetime'],
                'timeZone': 'America/Los_Angeles',
            },
            'attendees': [],
            'reminders': {
                'useDefault': True,
            },
        }
        
        # Add location if provided
        if event_data.get('location'):
            event['location'] = event_data['location']
        
        # Insert the event into the primary calendar
        event_result = service.events().insert(calendarId='primary', body=event).execute()
        
        print(f'Custom event created: {event_result.get("htmlLink")}')
        return True, {
            'id': event_result.get('id'),
            'link': event_result.get('htmlLink'),
            'summary': event['summary']
        }
        
    except HttpError as error:
        print(f'An error occurred: {error}')
        return False, str(error)
    except Exception as error:
        print(f'An unexpected error occurred: {error}')
        return False, str(error)

def list_upcoming_events(credentials, max_results=10):
    """List upcoming events from the user's calendar"""
    try:
        service = build('calendar', 'v3', credentials=credentials)
        
        # Call the Calendar API
        events_result = service.events().list(
            calendarId='primary',
            maxResults=max_results,
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        
        events = events_result.get('items', [])
        return True, events
        
    except HttpError as error:
        print(f'An error occurred: {error}')
        return False, str(error)
    except Exception as error:
        print(f'An unexpected error occurred: {error}')
        return False, str(error)
