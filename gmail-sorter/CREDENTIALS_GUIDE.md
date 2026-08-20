# Gmail API Credentials Setup Guide

This guide will walk you through creating Gmail API credentials step-by-step with screenshots descriptions.

## Why Do You Need This?

The Gmail Email Sorter needs permission to access your Gmail account. Google requires OAuth2 authentication for security. You'll create credentials that allow the app to access your Gmail safely.

## Step-by-Step Instructions

### Step 1: Go to Google Cloud Console

1. Open your browser and go to: **https://console.cloud.google.com/**
2. Sign in with your Google account (gilsalinas639@gmail.com)

### Step 2: Create a New Project

1. Click on the **project dropdown** at the top of the page (next to "Google Cloud")
2. Click **"NEW PROJECT"** in the top right
3. Enter project name: **"Gmail Email Sorter"**
4. Leave organization as-is (or select if you have one)
5. Click **"CREATE"**
6. Wait a few seconds for the project to be created
7. Make sure your new project is selected in the dropdown

### Step 3: Enable Gmail API

1. In the left sidebar, click **"APIs & Services"** → **"Library"**
   - Or use the search bar at the top and search for "Gmail API"
2. In the API Library, search for: **"Gmail API"**
3. Click on **"Gmail API"** in the results
4. Click the blue **"ENABLE"** button
5. Wait for it to enable (a few seconds)

### Step 4: Configure OAuth Consent Screen

Before creating credentials, you need to configure the consent screen:

1. In the left sidebar, go to **"APIs & Services"** → **"OAuth consent screen"**
2. Select **"External"** user type (unless you have a Google Workspace)
3. Click **"CREATE"**

**OAuth Consent Screen Configuration:**

- **App name**: Gmail Email Sorter
- **User support email**: gilsalinas639@gmail.com (select from dropdown)
- **App logo**: (optional, skip for now)
- **Application home page**: (optional, leave blank)
- **Authorized domains**: (leave blank for now)
- **Developer contact information**: gilsalinas639@gmail.com

4. Click **"SAVE AND CONTINUE"**

**Scopes Page:**
5. Click **"ADD OR REMOVE SCOPES"**
6. Search for and select these scopes:
   - `.../auth/gmail.modify`
   - `.../auth/gmail.labels`
7. Click **"UPDATE"**
8. Click **"SAVE AND CONTINUE"**

**Test Users Page:**
9. Click **"+ ADD USERS"**
10. Enter your email: **gilsalinas639@gmail.com**
11. Click **"ADD"**
12. Click **"SAVE AND CONTINUE"**

**Summary Page:**
13. Review and click **"BACK TO DASHBOARD"**

### Step 5: Create OAuth 2.0 Credentials

1. In the left sidebar, go to **"APIs & Services"** → **"Credentials"**
2. Click **"+ CREATE CREDENTIALS"** at the top
3. Select **"OAuth client ID"**

**Configure OAuth Client:**

- **Application type**: Select **"Desktop app"** from the dropdown
- **Name**: Gmail Sorter Desktop Client

4. Click **"CREATE"**

### Step 6: Download Credentials

1. A popup will appear with your client ID and secret
2. Click **"DOWNLOAD JSON"** (the download button)
3. Save the file to your computer
4. **IMPORTANT**: Rename this file to exactly: **`credentials.json`**
5. Move `credentials.json` to your `gmail-sorter` folder

**File location should be:**
```
gmail-sorter/
  ├── credentials.json  ← This file!
  ├── email_sorter.py
  ├── config.py
  └── ...
```

### Step 7: Verify Setup

Your `credentials.json` file should look something like this:

```json
{
  "installed": {
    "client_id": "123456789-abcdefg.apps.googleusercontent.com",
    "project_id": "gmail-email-sorter-123456",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_secret": "GOCSPX-xxxxxxxxxxxxxx",
    "redirect_uris": ["http://localhost"]
  }
}
```

**Security Note**: This file contains secrets! Never share it or commit it to public repositories.

## First Time Authentication

When you run the app for the first time:

```bash
python email_sorter.py --dry-run
```

**What will happen:**

1. A browser window will open automatically
2. You'll see "Sign in with Google"
3. Log in with **gilsalinas639@gmail.com**
4. You'll see a warning: "Google hasn't verified this app"
   - Click **"Advanced"**
   - Click **"Go to Gmail Email Sorter (unsafe)"**
   - This is safe because YOU created the app!
5. Review the permissions:
   - Read, compose, send, and permanently delete emails
   - Manage labels
6. Click **"Continue"**
7. You'll see "Authentication successful"
8. Close the browser

A file called `token.pickle` will be created in the gmail-sorter folder. This stores your authentication so you don't have to log in every time.

## Troubleshooting

### "Access blocked: This app's request is invalid"

**Solution**: Make sure you added yourself as a test user in the OAuth consent screen (Step 4, section 9-11).

### "The app is in testing mode"

**Solution**: This is normal! Your app is in testing mode which is perfect for personal use. To use it:
1. Make sure you added your email as a test user
2. When you see the warning, click "Advanced" → "Go to Gmail Email Sorter"

### "credentials.json not found"

**Solution**: 
- Make sure you renamed the downloaded file to exactly `credentials.json`
- Make sure it's in the gmail-sorter folder (not in a subfolder)
- Check the file isn't named `credentials.json.json`

### "Invalid client secrets"

**Solution**:
- Download the credentials again from Google Cloud Console
- Make sure you selected "Desktop app" not "Web application"
- Verify the JSON file is valid (not corrupted)

### Need to Reset Authentication?

If something goes wrong, you can start fresh:
1. Delete `token.pickle` from the gmail-sorter folder
2. Run the app again to re-authenticate

## Security Best Practices

✅ **DO:**
- Keep `credentials.json` private
- Keep `token.pickle` private
- Add them to `.gitignore` (already done)
- Use a strong password for your Google account
- Enable 2-factor authentication on your Google account

❌ **DON'T:**
- Share these files with anyone
- Commit them to public repositories
- Email them or upload them anywhere
- Use credentials on untrusted computers

## Need Help?

- **Google's official guide**: https://developers.google.com/gmail/api/quickstart/python
- **OAuth2 documentation**: https://developers.google.com/identity/protocols/oauth2
- **Gmail API reference**: https://developers.google.com/gmail/api/reference/rest

---

Once you have `credentials.json` set up, you're ready to run the Gmail Email Sorter!

Return to **QUICKSTART.md** to continue.
