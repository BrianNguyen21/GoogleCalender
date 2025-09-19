# Google Calendar API Configuration Guide

This guide explains how to configure the Google Calendar API authentication for this application. You have **two options**:

## Option 1: Environment Variables (.env file) - RECOMMENDED

This approach is more secure and flexible, especially for production deployments.

### Step 1: Get Your OAuth Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select your project or create a new one
3. Navigate to **APIs & Services** → **Credentials**
4. Click **"+ Create Credentials"** → **"OAuth 2.0 Client IDs"**
5. Choose **"Web application"**
6. Configure:
   - **Authorized JavaScript origins**: `http://localhost:3000`
   - **Authorized redirect URIs**: `http://localhost:5000/oauth2callback`
7. Click **"Create"**
8. **Copy the Client ID and Client Secret** (don't download the JSON)

### Step 2: Create .env File

Create a `.env` file in the `backend/` directory:

```bash
# Copy env.example to .env
cp env.example .env
```

Edit the `.env` file with your actual values:

```env
# Google OAuth 2.0 Configuration
GOOGLE_CLIENT_ID=your-actual-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-actual-client-secret
GOOGLE_REDIRECT_URI=http://localhost:5000/oauth2callback

# Flask Configuration
FLASK_SECRET_KEY=your-super-secret-key-change-this
FLASK_ENV=development
FLASK_DEBUG=True

# Frontend URL
FRONTEND_URL=http://localhost:3000
```

### Step 3: Use the Enhanced App

Use `app_with_env.py` instead of `app.py`:

```bash
python app_with_env.py
```

---

## Option 2: credentials.json File - SIMPLE

This is the current default approach, simpler for development.

### Step 1: Download credentials.json

1. Follow steps 1-7 from Option 1 above
2. After creating the OAuth client, click the **download button** (⬇️)
3. Save the file as `credentials.json`
4. Place it in the `backend/` directory

### Step 2: Use the Original App

```bash
python app.py
```

---

## Comparison

| Feature | .env Variables | credentials.json |
|---------|----------------|------------------|
| **Security** | ✅ Better (no secrets in files) | ⚠️ File contains secrets |
| **Production** | ✅ Recommended | ❌ Not recommended |
| **Flexibility** | ✅ Easy environment switching | ❌ Need different files |
| **Setup Complexity** | ⚠️ Slightly more complex | ✅ Simple |
| **Version Control** | ✅ Safe (secrets not committed) | ❌ Must exclude from git |

---

## Troubleshooting

### Common Issues

**"No OAuth credentials found"**
- Make sure you have either `.env` with proper values OR `credentials.json` file
- Check that environment variables are loaded correctly

**"Invalid client"**
- Verify your Client ID and Client Secret are correct
- Ensure your redirect URI matches exactly: `http://localhost:5000/oauth2callback`

**"Redirect URI mismatch"**
- Check Google Cloud Console OAuth configuration
- Ensure authorized redirect URI is: `http://localhost:5000/oauth2callback`

### Debug Information

The enhanced app (`app_with_env.py`) shows configuration status at startup:

```
✅ Using environment variables for OAuth
📡 Backend URL: http://localhost:5000
🎨 Frontend URL: http://localhost:3000
🔄 Redirect URI: http://localhost:5000/oauth2callback
```

### Testing Configuration

Visit `http://localhost:5000/` to see configuration status:

```json
{
  "status": "Google Calendar Integration Backend is running",
  "configuration": {
    "env_vars": true,
    "credentials_file": false,
    "dotenv_available": true
  }
}
```

---

## Production Deployment

For production:

1. **Use environment variables** (Option 1)
2. **Set secure FLASK_SECRET_KEY**
3. **Update redirect URIs** to your production domain
4. **Enable HTTPS**
5. **Use a proper secret management system**

Example production `.env`:

```env
GOOGLE_CLIENT_ID=your-prod-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-prod-client-secret
GOOGLE_REDIRECT_URI=https://yourdomain.com/oauth2callback
FLASK_SECRET_KEY=super-secure-random-key-here
FLASK_ENV=production
FLASK_DEBUG=False
FRONTEND_URL=https://yourdomain.com
```
