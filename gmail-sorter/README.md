# Gmail Email Sorter

An intelligent email sorting agent that automatically categorizes and labels your Gmail emails to help you stay organized.

## Features

- 🏷️ **Automatic Labeling**: Creates and applies color-coded labels based on email content
- 🤖 **Smart Categorization**: Uses rule-based or AI-powered categorization (with OpenAI)
- 📊 **Multiple Categories**: Work, Personal, Finance, Shopping, Social, Newsletters, Travel, Education, and more
- 🔒 **Secure**: Uses OAuth2 for Gmail authentication
- 🧪 **Dry Run Mode**: Test the system without making actual changes
- ⚡ **Batch Processing**: Process multiple emails efficiently

## Categories

The system automatically sorts emails into these categories:

- **Work**: Professional emails, meetings, projects
- **Personal**: Family and friends correspondence
- **Finance**: Bills, receipts, bank statements
- **Shopping**: Orders, deliveries, purchases
- **Social**: Social media notifications
- **Newsletters**: Subscriptions and digests
- **Travel**: Flight bookings, hotel reservations
- **Education**: Courses, assignments, academic emails
- **Important**: Urgent and high-priority emails
- **Spam**: Potential spam detection

## Setup Instructions

### 1. Install Dependencies

```bash
cd gmail-sorter
pip install -r requirements.txt
```

### 2. Set Up Gmail API Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Gmail API:
   - Navigate to "APIs & Services" → "Library"
   - Search for "Gmail API"
   - Click "Enable"
4. Create OAuth2 credentials:
   - Go to "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "OAuth client ID"
   - Select "Desktop app" as the application type
   - Download the credentials JSON file
5. Rename the downloaded file to `credentials.json` and place it in the `gmail-sorter` directory

### 3. Configure Environment (Optional)

For AI-powered categorization, create a `.env` file:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your_api_key_here
```

### 4. First Run Authentication

The first time you run the application, it will open a browser window for Gmail authentication:

```bash
python email_sorter.py --dry-run
```

- Log in with your Gmail account (gilsalinas639@gmail.com)
- Grant the requested permissions
- The authentication token will be saved for future use

## Usage

### Basic Usage

Process unread emails with default settings:

```bash
python email_sorter.py
```

### Dry Run Mode

Test without making actual changes:

```bash
python email_sorter.py --dry-run
```

### Limit Number of Emails

Process a specific number of emails:

```bash
python email_sorter.py --max-emails 10
```

### Combined Options

```bash
python email_sorter.py --dry-run --max-emails 25
```

## Configuration

Edit `config.py` to customize:

- **EMAIL_CATEGORIES**: Add/modify categories and keywords
- **MAX_EMAILS_PER_RUN**: Default number of emails to process
- **ENABLE_AI_CATEGORIZATION**: Toggle AI vs rule-based categorization
- **DRY_RUN**: Enable dry run mode by default

## How It Works

1. **Authentication**: Connects to Gmail using OAuth2
2. **Fetch Emails**: Retrieves unread emails from your inbox
3. **Categorization**: Analyzes each email using keywords or AI
4. **Label Management**: Creates labels if needed (with colors)
5. **Apply Labels**: Tags emails with appropriate categories
6. **Summary**: Displays statistics about processed emails

## Scheduling (Optional)

To run automatically, set up a cron job (Linux/Mac) or Task Scheduler (Windows):

### Linux/Mac (crontab)

Run every hour:
```bash
0 * * * * cd /path/to/gmail-sorter && python email_sorter.py >> sorter.log 2>&1
```

### Windows (Task Scheduler)

1. Open Task Scheduler
2. Create a new task
3. Set trigger (e.g., hourly)
4. Set action: Run `python.exe` with argument `email_sorter.py`
5. Set start directory to the gmail-sorter folder

## Security Notes

- `credentials.json` and `token.pickle` contain sensitive data - never commit them to version control
- The `.gitignore` file is configured to exclude these files
- Store your OpenAI API key securely in the `.env` file
- Only grant necessary Gmail permissions

## Troubleshooting

### Authentication Issues

If you get authentication errors:
1. Delete `token.pickle`
2. Run the script again to re-authenticate
3. Make sure `credentials.json` is in the correct location

### No Emails Processed

- Check that you have unread emails in your inbox
- Verify the script has proper Gmail permissions
- Check for error messages in the output

### Labels Not Applied

- Ensure you're not in dry-run mode
- Check Gmail API quota limits
- Verify label creation permissions

## Customization

### Adding New Categories

Edit `config.py` and add to `EMAIL_CATEGORIES`:

```python
'YourCategory': {
    'keywords': ['keyword1', 'keyword2'],
    'color': 'blue',
    'description': 'Description of your category'
}
```

### Adjusting Keyword Matching

Modify the keyword lists in `config.py` to better match your email patterns.

### Using AI Categorization

1. Set `ENABLE_AI_CATEGORIZATION = True` in `config.py`
2. Add your OpenAI API key to `.env`
3. The system will use GPT-3.5 for more accurate categorization

## Requirements

- Python 3.7+
- Gmail account
- Google Cloud project with Gmail API enabled
- (Optional) OpenAI API key for AI categorization

## Support

For issues or questions about:
- Gmail API setup: [Google Gmail API Documentation](https://developers.google.com/gmail/api)
- OAuth2 authentication: [Google OAuth2 Guide](https://developers.google.com/identity/protocols/oauth2)
- OpenAI integration: [OpenAI API Documentation](https://platform.openai.com/docs)

## License

This project is provided as-is for personal use.
