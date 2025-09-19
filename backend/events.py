"""
Event definitions and templates for Google Calendar
"""

PREDEFINED_EVENTS = {
    'kickoff': {
        'summary': 'Project Kick-off Meeting',
        'description': 'Initial planning and strategy session for the new project.',
        'start': {
            'dateTime': '2025-09-22T10:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'end': {
            'dateTime': '2025-09-22T11:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'attendees': [],
        'reminders': {
            'useDefault': True,
        },
    },
    'standup': {
        'summary': 'Daily Standup Meeting',
        'description': 'Daily team sync and progress update meeting.',
        'start': {
            'dateTime': '2025-09-23T09:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'end': {
            'dateTime': '2025-09-23T09:30:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'attendees': [],
        'reminders': {
            'useDefault': True,
        },
    },
    'demo': {
        'summary': 'Product Demo Session',
        'description': 'Demonstration of new features and functionality to stakeholders.',
        'start': {
            'dateTime': '2025-09-24T14:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'end': {
            'dateTime': '2025-09-24T15:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'attendees': [],
        'reminders': {
            'useDefault': True,
        },
    },
    'retrospective': {
        'summary': 'Sprint Retrospective',
        'description': 'Team retrospective meeting to discuss what went well and areas for improvement.',
        'start': {
            'dateTime': '2025-09-25T13:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'end': {
            'dateTime': '2025-09-25T14:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'attendees': [],
        'reminders': {
            'useDefault': True,
        },
    },
    'planning': {
        'summary': 'Sprint Planning Meeting',
        'description': 'Planning session for the next sprint, including story estimation and task assignment.',
        'start': {
            'dateTime': '2025-09-26T10:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'end': {
            'dateTime': '2025-09-26T12:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'attendees': [],
        'reminders': {
            'useDefault': True,
        },
    },
    'lunch': {
        'summary': 'Team Lunch',
        'description': 'Casual team lunch to build relationships and discuss ideas.',
        'start': {
            'dateTime': '2025-09-27T12:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'end': {
            'dateTime': '2025-09-27T13:00:00-07:00',
            'timeZone': 'America/Los_Angeles',
        },
        'attendees': [],
        'reminders': {
            'useDefault': True,
        },
    }
}

def get_event_by_id(event_id: str):
    """Get event template by ID"""
    return PREDEFINED_EVENTS.get(event_id)

def get_all_events():
    """Get all available event templates"""
    return PREDEFINED_EVENTS

def get_event_list():
    """Get a simplified list of events for the frontend"""
    return [
        {
            'id': event_id,
            'title': event_data['summary'],
            'description': event_data['description'],
            'date': event_data['start']['dateTime'][:10],  # Extract date part
            'time': f"{event_data['start']['dateTime'][11:16]} - {event_data['end']['dateTime'][11:16]}",
            'emoji': get_event_emoji(event_id)
        }
        for event_id, event_data in PREDEFINED_EVENTS.items()
    ]

def get_event_emoji(event_id: str) -> str:
    """Get emoji for event type"""
    emoji_map = {
        'kickoff': '🚀',
        'standup': '🏃',
        'demo': '📺',
        'retrospective': '🔄',
        'planning': '📋',
        'lunch': '🍽️'
    }
    return emoji_map.get(event_id, '📅')
