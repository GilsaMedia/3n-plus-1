# Quick Start Guide

Get your Gmail Email Sorter up and running in 5 minutes!

## Prerequisites

- Python 3.7 or higher
- Gmail account (gilsalinas639@gmail.com)
- Internet connection

## Step-by-Step Setup

### Step 1: Install Python Dependencies

```bash
cd gmail-sorter
pip install -r requirements.txt
```

If you don't have pip, install it first:
- **Windows**: `python -m ensurepip --upgrade`
- **Mac/Linux**: `sudo apt-get install python3-pip` or `brew install python3`

### Step 2: Get Gmail API Credentials

**This is the most important step!**

1. **Go to Google Cloud Console**: https://console.cloud.google.com/
   
2. **Create a Project**:
   - Click "Select a project" at the top
   - Click "New Project"
   - Name it "Gmail Sorter" (or anything you like)
   - Click "Create"

3. **Enable Gmail API**:
   - In the left menu, go to "APIs & Services" → "Library"
   - Search for "Gmail API"
   - Click on it and press "Enable"

4. **Create OAuth Credentials**:
   - Go to "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "OAuth client ID"
   - If prompted, configure the OAuth consent screen:
     - Choose "External" user type
     - Fill in app name: "Gmail Sorter"
     - Add your email (gilsalinas639@gmail.com)
     - Click "Save and Continue" (skip optional fields)
   - Back to creating OAuth client ID:
     - Application type: "Desktop app"
     - Name: "Gmail Sorter Desktop"
     - Click "Create"

5. **Download Credentials**:
   - Click the download button (⬇️) next to your newly created OAuth client
   - Save the file as `credentials.json` in the `gmail-sorter` folder

### Step 3: First Run (Authentication)

Run the application in dry-run mode to test:

```bash
python email_sorter.py --dry-run
```

**What happens**:
1. A browser window opens
2. Log in with gilsalinas639@gmail.com
3. Grant permissions to the app
4. You'll see "Authentication successful"
5. The app will analyze a few emails and show what it would do

### Step 4: Run for Real

Once you're happy with the dry run results:

```bash
python email_sorter.py
```

This will:
- Process up to 50 unread emails
- Categorize them
- Create colored labels in Gmail
- Apply labels to emails

### Step 5: Check Gmail

Open Gmail and you'll see:
- New labels in the left sidebar
- Your emails tagged with categories
- Color-coded for easy identification

## Optional: Enable AI Categorization

For smarter email categorization:

1. Get an OpenAI API key from https://platform.openai.com/
2. Create a `.env` file in the gmail-sorter folder:
   ```bash
   cp .env.example .env
   ```
3. Edit `.env` and add your key:
   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```
4. In `config.py`, ensure `ENABLE_AI_CATEGORIZATION = True`

## Daily Usage

### Process New Emails

```bash
python email_sorter.py
```

### Process Limited Batch

```bash
python email_sorter.py --max-emails 10
```

### Test Before Applying

```bash
python email_sorter.py --dry-run
```

## Automatic Scheduling

### Mac/Linux (cron)

Edit crontab:
```bash
crontab -e
```

Add this line to run every hour:
```
0 * * * * cd /path/to/gmail-sorter && python email_sorter.py
```

### Windows (Task Scheduler)

1. Open Task Scheduler
2. "Create Basic Task"
3. Name: "Gmail Sorter"
4. Trigger: Daily, repeat every 1 hour
5. Action: Start a program
   - Program: `python.exe`
   - Arguments: `email_sorter.py`
   - Start in: `C:\path\to\gmail-sorter`

## Common Issues

### "credentials.json not found"
→ Make sure you downloaded the OAuth credentials and named it exactly `credentials.json`

### "Authentication failed"
→ Delete `token.pickle` and run again to re-authenticate

### "No emails processed"
→ Check that you have unread emails in your inbox

### "Permission denied"
→ During OAuth setup, make sure you grant all requested permissions

## What's Next?

- **Customize Categories**: Edit `config.py` to add your own categories
- **Adjust Keywords**: Modify keyword lists to match your email patterns
- **Schedule Runs**: Set up automatic processing (see above)
- **Monitor Results**: Check the summary output after each run

## Getting Help

- Check the full README.md for detailed documentation
- Review error messages in the console output
- Make sure your Gmail API is enabled and credentials are correct

---

**Enjoy your organized inbox! 📧✨**
