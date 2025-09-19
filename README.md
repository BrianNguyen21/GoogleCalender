# 📅 Google Calendar Integration

A full-stack web application that allows users to add events to their Google Calendar with a single click. Features both preset events and a custom calendar picker for creating personalized events.

![Google Calendar Integration](https://img.shields.io/badge/React-18.2.0-blue) ![Flask](https://img.shields.io/badge/Flask-2.3.3-green) ![Python](https://img.shields.io/badge/Python-3.8%2B-yellow) ![TypeScript](https://img.shields.io/badge/TypeScript-4.9.5-blue)

## 🚀 Features

- **📅 Interactive Calendar Picker** - Beautiful date/time selection interface
- **✏️ Custom Event Creation** - Create events with your own details
- **🔄 Dual Mode Interface** - Toggle between preset and custom events
- **📍 Location Support** - Add locations to custom events
- **👀 Live Preview** - See event details before creating
- **📱 Responsive Design** - Works perfectly on mobile and desktop
- **🔐 Secure OAuth 2.0** - Google account integration
- **⚡ Real-time Feedback** - Success/error messages with details

## 🛠 Tech Stack

### Frontend
- **React 18.2** with TypeScript
- **React DatePicker** for calendar interface
- **CSS3** with modern styling
- **Responsive Design** for all devices

### Backend
- **Python Flask** web framework
- **Google Calendar API** integration
- **OAuth 2.0** authentication
- **Modular architecture** with organized file structure

## 📋 Prerequisites

- **Python 3.8+**
- **Node.js 16+** and **npm**
- **Google Cloud Console** account

## 🔧 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/google-calendar-integration.git
cd google-calendar-integration
```

### 2. Google Cloud Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable the **Google Calendar API**
4. Configure **OAuth consent screen**
5. Create **OAuth 2.0 Client IDs** credentials
6. Set authorized origins: `http://localhost:3000`
7. Set redirect URIs: `http://localhost:5000/oauth2callback`
8. Download credentials and save as `backend/credentials.json`

### 3. Backend Setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 4. Environment Configuration

Create `backend/.env` file:

```env
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret
GOOGLE_REDIRECT_URI=http://localhost:5000/oauth2callback
FLASK_SECRET_KEY=your-super-secret-key
FLASK_ENV=development
FLASK_DEBUG=True
FRONTEND_URL=http://localhost:3000
```

### 5. Frontend Setup

```bash
cd frontend
npm install
```

## 🚀 Running the Application

### Start Backend Server
```bash
cd backend
python app.py
```
Backend runs on: `http://localhost:5000`

### Start Frontend Server
```bash
cd frontend
npm start
```
Frontend runs on: `http://localhost:3000`

## 📖 Usage

### Preset Events Mode
1. Open `http://localhost:3000`
2. Click on any preset event card
3. Authorize with your Google account
4. Event is added to your calendar automatically

### Custom Event Mode
1. Click the **"✏️ Custom Event"** tab
2. Fill in event details:
   - **Title** (required)
   - **Description** (optional)
   - **Location** (optional)
   - **Start Date & Time** (required)
   - **End Date & Time** (required)
3. Use the calendar picker for date/time selection
4. Preview your event details
5. Click **"Add Custom Event to Calendar"**

## 🏗 Project Structure

```
GoogleCalender/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── config.py           # Configuration settings
│   ├── auth.py             # OAuth 2.0 utilities
│   ├── events.py           # Event templates
│   ├── calendar_service.py # Google Calendar API
│   ├── routes.py           # Flask routes
│   ├── requirements.txt    # Python dependencies
│   └── .env               # Environment variables
├── frontend/
│   ├── src/
│   │   ├── App.tsx        # Main React component
│   │   ├── App.css        # Styling
│   │   └── index.tsx      # Entry point
│   ├── public/
│   │   └── index.html     # HTML template
│   └── package.json       # Node.js dependencies
├── README.md              # This file
└── .gitignore            # Git ignore rules
```

## 🎯 Available Preset Events

- **🚀 Project Kick-off Meeting** - Sep 22, 10:00-11:00 AM
- **🏃 Daily Standup Meeting** - Sep 23, 9:00-9:30 AM
- **📺 Product Demo Session** - Sep 24, 2:00-3:00 PM
- **🔄 Sprint Retrospective** - Sep 25, 1:00-2:00 PM
- **📋 Sprint Planning Meeting** - Sep 26, 10:00 AM-12:00 PM
- **🍽️ Team Lunch** - Sep 27, 12:00-1:00 PM

## 🔐 Security Features

- **OAuth 2.0** secure authentication
- **Environment variables** for sensitive data
- **Session management** for user state
- **CORS** protection for API endpoints
- **Input validation** for custom events

## 🐛 Troubleshooting

### Common Issues

**Backend won't start:**
- Check Python version (3.8+)
- Ensure virtual environment is activated
- Verify all dependencies installed

**Frontend won't start:**
- Check Node.js version (16+)
- Run `npm install` to install dependencies
- Clear npm cache if needed

**OAuth errors:**
- Verify Google Cloud Console setup
- Check redirect URIs match exactly
- Ensure Calendar API is enabled

**Calendar events not creating:**
- Check Google account permissions
- Verify internet connection
- Review backend logs for errors

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Google Calendar API** for calendar integration
- **React DatePicker** for the beautiful calendar interface
- **Flask** for the lightweight backend framework
- **Google OAuth 2.0** for secure authentication

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review Google Cloud Console setup
3. Ensure all dependencies are installed
4. Check that both servers are running

---

**Made with ❤️ for seamless calendar integration**