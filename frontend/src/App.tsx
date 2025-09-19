import React, { useState, useEffect } from 'react';
import DatePicker from 'react-datepicker';
import 'react-datepicker/dist/react-datepicker.css';
import './App.css';

interface StatusMessage {
  type: 'success' | 'error' | null;
  text: string;
}

interface CustomEvent {
  title: string;
  description: string;
  startDate: Date;
  endDate: Date;
  location?: string;
}

interface PresetEvent {
  id: string;
  title: string;
  description: string;
  date: string;
  time: string;
  emoji: string;
}

const App: React.FC = () => {
  const [statusMessage, setStatusMessage] = useState<StatusMessage>({ type: null, text: '' });
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [showCalendar, setShowCalendar] = useState<boolean>(false);
  const [presetEvents, setPresetEvents] = useState<PresetEvent[]>([]);
  
  // Custom event form state
  const [customEvent, setCustomEvent] = useState<CustomEvent>({
    title: '',
    description: '',
    startDate: new Date(),
    endDate: new Date(Date.now() + 60 * 60 * 1000), // 1 hour later
    location: ''
  });

  useEffect(() => {
    // Fetch preset events from backend
    fetchPresetEvents();
    
    // Check URL parameters for status
    const urlParams = new URLSearchParams(window.location.search);
    const status = urlParams.get('status');
    const message = urlParams.get('message');
    const eventSummary = urlParams.get('summary');

    if (status === 'success') {
      setStatusMessage({
        type: 'success',
        text: `"${eventSummary || 'Event'}" successfully added to your Google Calendar! 🎉`
      });
      window.history.replaceState({}, document.title, window.location.pathname);
    } else if (status === 'error') {
      let errorText = 'Failed to add event. Please try again.';
      
      switch (message) {
        case 'credentials_missing':
          errorText = 'Backend configuration error: credentials missing.';
          break;
        case 'authorization_failed':
          errorText = 'Authorization failed. Please try again.';
          break;
        case 'invalid_state':
          errorText = 'Security validation failed. Please try again.';
          break;
        case 'event_creation_failed':
          errorText = 'Failed to create calendar event. Please check your permissions.';
          break;
        case 'callback_failed':
          errorText = 'OAuth callback failed. Please try again.';
          break;
        default:
          errorText = 'An unexpected error occurred. Please try again.';
      }

      setStatusMessage({
        type: 'error',
        text: errorText
      });
      window.history.replaceState({}, document.title, window.location.pathname);
    }
  }, []);

  const fetchPresetEvents = async () => {
    try {
      const response = await fetch('http://localhost:5000/events');
      const data = await response.json();
      setPresetEvents(data.events || []);
    } catch (error) {
      console.error('Failed to fetch preset events:', error);
      setPresetEvents([]);
    }
  };

  const handlePresetEventClick = (eventId: string): void => {
    setIsLoading(true);
    setStatusMessage({ type: null, text: '' });
    window.location.href = `http://localhost:5000/authorize?event_id=${eventId}`;
  };

  const handleCustomEventSubmit = (): void => {
    if (!customEvent.title.trim()) {
      setStatusMessage({
        type: 'error',
        text: 'Please enter an event title.'
      });
      return;
    }

    if (customEvent.startDate >= customEvent.endDate) {
      setStatusMessage({
        type: 'error',
        text: 'End time must be after start time.'
      });
      return;
    }

    setIsLoading(true);
    setStatusMessage({ type: null, text: '' });
    
    // Create URL with custom event parameters
    const params = new URLSearchParams({
      event_type: 'custom',
      title: customEvent.title,
      description: customEvent.description,
      start_datetime: customEvent.startDate.toISOString(),
      end_datetime: customEvent.endDate.toISOString(),
      location: customEvent.location || ''
    });
    
    window.location.href = `http://localhost:5000/authorize?${params.toString()}`;
  };

  const handleClearMessage = (): void => {
    setStatusMessage({ type: null, text: '' });
  };

  const formatDateTime = (date: Date) => {
    return date.toLocaleString('en-US', {
      weekday: 'short',
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: 'numeric',
      minute: '2-digit',
      hour12: true
    });
  };

  return (
    <div className="app">
      <div className="container">
        {/* Header */}
        <h1 className="title">Google Calendar Integration</h1>
        <p className="subtitle">
          Choose a preset event or create a custom event for your Google Calendar
        </p>

        {/* Status Message */}
        {statusMessage.type && (
          <div className={`message ${statusMessage.type}`}>
            <p>{statusMessage.text}</p>
            <button className="clear-btn" onClick={handleClearMessage}>
              ×
            </button>
          </div>
        )}

        {/* Mode Toggle */}
        <div className="mode-toggle">
          <button 
            className={`toggle-btn ${!showCalendar ? 'active' : ''}`}
            onClick={() => setShowCalendar(false)}
          >
            📅 Preset Events
          </button>
          <button 
            className={`toggle-btn ${showCalendar ? 'active' : ''}`}
            onClick={() => setShowCalendar(true)}
          >
            ✏️ Custom Event
          </button>
        </div>

        {!showCalendar ? (
          /* Preset Events Section */
          <div className="preset-events">
            <h3>Quick Add Preset Events:</h3>
            <div className="event-grid">
              {presetEvents.map((event) => (
                <div
                  key={event.id}
                  className="event-card"
                  onClick={() => handlePresetEventClick(event.id)}
                >
                  <div className="event-emoji">{event.emoji}</div>
                  <h4>{event.title}</h4>
                  <p className="event-desc">{event.description}</p>
                  <div className="event-time">
                    <span>📅 {event.date}</span>
                    <span>🕐 {event.time}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ) : (
          /* Custom Event Calendar Section */
          <div className="custom-event-section">
            <h3>Create Custom Event:</h3>
            
            <div className="event-form">
              <div className="form-group">
                <label>Event Title *</label>
                <input
                  type="text"
                  value={customEvent.title}
                  onChange={(e) => setCustomEvent({...customEvent, title: e.target.value})}
                  placeholder="Enter event title..."
                  className="form-input"
                />
              </div>

              <div className="form-group">
                <label>Description</label>
                <textarea
                  value={customEvent.description}
                  onChange={(e) => setCustomEvent({...customEvent, description: e.target.value})}
                  placeholder="Enter event description..."
                  className="form-textarea"
                  rows={3}
                />
              </div>

              <div className="form-group">
                <label>Location (Optional)</label>
                <input
                  type="text"
                  value={customEvent.location}
                  onChange={(e) => setCustomEvent({...customEvent, location: e.target.value})}
                  placeholder="Enter location..."
                  className="form-input"
                />
              </div>

              <div className="datetime-row">
                <div className="form-group">
                  <label>Start Date & Time *</label>
                  <DatePicker
                    selected={customEvent.startDate}
                    onChange={(date: Date) => setCustomEvent({...customEvent, startDate: date})}
                    showTimeSelect
                    timeFormat="HH:mm"
                    timeIntervals={15}
                    dateFormat="MMMM d, yyyy h:mm aa"
                    className="form-input datetime-picker"
                    minDate={new Date()}
                  />
                </div>

                <div className="form-group">
                  <label>End Date & Time *</label>
                  <DatePicker
                    selected={customEvent.endDate}
                    onChange={(date: Date) => setCustomEvent({...customEvent, endDate: date})}
                    showTimeSelect
                    timeFormat="HH:mm"
                    timeIntervals={15}
                    dateFormat="MMMM d, yyyy h:mm aa"
                    className="form-input datetime-picker"
                    minDate={customEvent.startDate}
                  />
                </div>
              </div>

              {/* Event Preview */}
              {customEvent.title && (
                <div className="event-preview">
                  <h4>Event Preview:</h4>
                  <div className="preview-content">
                    <div className="preview-row">
                      <span className="preview-icon">📅</span>
                      <span>{customEvent.title}</span>
                    </div>
                    {customEvent.description && (
                      <div className="preview-row">
                        <span className="preview-icon">📝</span>
                        <span>{customEvent.description}</span>
                      </div>
                    )}
                    <div className="preview-row">
                      <span className="preview-icon">🕐</span>
                      <span>{formatDateTime(customEvent.startDate)} - {formatDateTime(customEvent.endDate)}</span>
                    </div>
                    {customEvent.location && (
                      <div className="preview-row">
                        <span className="preview-icon">📍</span>
                        <span>{customEvent.location}</span>
                      </div>
                    )}
                  </div>
                </div>
              )}

              <button
                className={`main-btn ${isLoading ? 'disabled' : ''}`}
                onClick={handleCustomEventSubmit}
                disabled={isLoading || !customEvent.title.trim()}
              >
                {isLoading ? 'Creating Event...' : 'Add Custom Event to Calendar'}
              </button>
            </div>
          </div>
        )}

        {/* Instructions */}
        <div className="instructions">
          <h3>How it works:</h3>
          <p>1. Choose between preset events or create a custom event</p>
          <p>2. For custom events, fill in the details and select date/time</p>
          <p>3. Click the "Add to Calendar" button</p>
          <p>4. Sign in to your Google account and grant permissions</p>
          <p>5. Your event will be added automatically</p>
        </div>
      </div>
    </div>
  );
};

export default App;