"""
Configuration settings for Gmail Email Sorter
"""
import os
from dotenv import load_dotenv

load_dotenv()

GMAIL_ACCOUNT = "gilsalinas639@gmail.com"

SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/gmail.labels'
]

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

EMAIL_CATEGORIES = {
    'Work': {
        'keywords': ['meeting', 'deadline', 'project', 'report', 'presentation', 'client'],
        'color': 'red',
        'description': 'Work-related emails including meetings, projects, and professional correspondence'
    },
    'Personal': {
        'keywords': ['family', 'friend', 'birthday', 'vacation', 'personal'],
        'color': 'blue',
        'description': 'Personal correspondence with family and friends'
    },
    'Finance': {
        'keywords': ['invoice', 'payment', 'bank', 'credit', 'receipt', 'transaction', 'bill'],
        'color': 'green',
        'description': 'Financial emails including bills, receipts, and bank statements'
    },
    'Shopping': {
        'keywords': ['order', 'delivery', 'shipping', 'purchase', 'amazon', 'ebay', 'cart'],
        'color': 'yellow',
        'description': 'Shopping-related emails including orders and delivery notifications'
    },
    'Social': {
        'keywords': ['facebook', 'twitter', 'linkedin', 'instagram', 'notification', 'comment', 'like'],
        'color': 'purple',
        'description': 'Social media notifications and updates'
    },
    'Newsletters': {
        'keywords': ['newsletter', 'subscribe', 'unsubscribe', 'weekly', 'digest', 'updates'],
        'color': 'gray',
        'description': 'Newsletter subscriptions and regular updates'
    },
    'Travel': {
        'keywords': ['flight', 'hotel', 'booking', 'reservation', 'itinerary', 'airbnb', 'boarding'],
        'color': 'orange',
        'description': 'Travel bookings and itineraries'
    },
    'Education': {
        'keywords': ['course', 'assignment', 'grade', 'lecture', 'university', 'college', 'student'],
        'color': 'cyan',
        'description': 'Educational emails including courses and assignments'
    },
    'Spam': {
        'keywords': ['win', 'prize', 'lottery', 'viagra', 'nigerian prince', 'urgent', 'act now'],
        'color': 'white',
        'description': 'Potential spam or unwanted emails'
    },
    'Important': {
        'keywords': ['urgent', 'important', 'asap', 'critical', 'emergency'],
        'color': 'red',
        'description': 'High priority and urgent emails'
    }
}

MAX_EMAILS_PER_RUN = 50

ENABLE_AI_CATEGORIZATION = True

DRY_RUN = False
