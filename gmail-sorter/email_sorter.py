"""
Main Gmail Email Sorter Application
"""
import base64
import time
from typing import List, Dict, Optional
from gmail_auth import GmailAuth
from email_categorizer import EmailCategorizer
from label_manager import LabelManager
import config

class GmailEmailSorter:
    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run
        self.gmail_auth = GmailAuth(config.SCOPES)
        self.service = None
        self.categorizer = None
        self.label_manager = None
        self.stats = {
            'processed': 0,
            'categorized': 0,
            'errors': 0,
            'categories': {}
        }
    
    def initialize(self):
        """Initialize all components"""
        print("Initializing Gmail Email Sorter...")
        print(f"Account: {config.GMAIL_ACCOUNT}")
        print(f"Dry run mode: {self.dry_run}")
        
        self.service = self.gmail_auth.authenticate()
        print("✓ Gmail authentication successful")
        
        self.categorizer = EmailCategorizer(
            use_ai=config.ENABLE_AI_CATEGORIZATION,
            openai_api_key=config.OPENAI_API_KEY
        )
        print(f"✓ Email categorizer initialized (AI: {config.ENABLE_AI_CATEGORIZATION})")
        
        self.label_manager = LabelManager(self.service)
        print("✓ Label manager initialized")
        
        print("\nAvailable categories:")
        for category, info in config.EMAIL_CATEGORIES.items():
            print(f"  - {category}: {info['description']}")
    
    def get_unread_emails(self, max_results: int = None) -> List[Dict]:
        """Fetch unread emails from inbox"""
        try:
            max_results = max_results or config.MAX_EMAILS_PER_RUN
            
            results = self.service.users().messages().list(
                userId='me',
                q='is:unread -in:trash -in:spam',
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            print(f"\nFound {len(messages)} unread emails to process")
            
            return messages
            
        except Exception as e:
            print(f"Error fetching emails: {e}")
            return []
    
    def get_email_details(self, email_id: str) -> Optional[Dict]:
        """Get detailed information about an email"""
        try:
            message = self.service.users().messages().get(
                userId='me',
                id=email_id,
                format='full'
            ).execute()
            
            headers = message['payload']['headers']
            
            subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), 'No Subject')
            sender = next((h['value'] for h in headers if h['name'].lower() == 'from'), 'Unknown')
            snippet = message.get('snippet', '')
            
            body = self._extract_body(message['payload'])
            
            return {
                'id': email_id,
                'subject': subject,
                'sender': sender,
                'snippet': snippet,
                'body': body
            }
            
        except Exception as e:
            print(f"Error getting email details for {email_id}: {e}")
            return None
    
    def _extract_body(self, payload: Dict) -> str:
        """Extract email body from payload"""
        body = ""
        
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    if 'data' in part['body']:
                        body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8', errors='ignore')
                        break
        elif 'body' in payload and 'data' in payload['body']:
            body = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8', errors='ignore')
        
        return body[:1000]
    
    def process_email(self, email_data: Dict) -> bool:
        """Process a single email: categorize and apply labels"""
        try:
            email_id = email_data['id']
            subject = email_data['subject']
            sender = email_data['sender']
            snippet = email_data['snippet']
            body = email_data['body']
            
            print(f"\n📧 Processing: {subject[:60]}...")
            print(f"   From: {sender[:50]}")
            
            categories = self.categorizer.categorize_email(subject, sender, snippet, body)
            
            print(f"   Categories: {', '.join(categories)}")
            
            if not self.dry_run:
                colors = {cat: self.categorizer.get_category_color(cat) for cat in categories}
                success = self.label_manager.apply_labels_to_email(email_id, categories, colors)
                
                if success:
                    print("   ✓ Labels applied successfully")
                else:
                    print("   ✗ Failed to apply labels")
                    return False
            else:
                print("   [DRY RUN] Would apply labels:", categories)
            
            for category in categories:
                self.stats['categories'][category] = self.stats['categories'].get(category, 0) + 1
            
            self.stats['categorized'] += 1
            return True
            
        except Exception as e:
            print(f"   ✗ Error processing email: {e}")
            self.stats['errors'] += 1
            return False
    
    def run(self, max_emails: Optional[int] = None):
        """Main execution flow"""
        try:
            self.initialize()
            
            print("\n" + "="*60)
            print("Starting email sorting process...")
            print("="*60)
            
            emails = self.get_unread_emails(max_emails)
            
            if not emails:
                print("\n✓ No unread emails to process")
                return
            
            for idx, email_msg in enumerate(emails, 1):
                self.stats['processed'] += 1
                
                print(f"\n[{idx}/{len(emails)}]", end=" ")
                
                email_data = self.get_email_details(email_msg['id'])
                
                if email_data:
                    self.process_email(email_data)
                else:
                    self.stats['errors'] += 1
                
                if idx < len(emails):
                    time.sleep(0.5)
            
            self.print_summary()
            
        except KeyboardInterrupt:
            print("\n\nProcess interrupted by user")
            self.print_summary()
        except Exception as e:
            print(f"\nFatal error: {e}")
            self.print_summary()
    
    def print_summary(self):
        """Print processing summary"""
        print("\n" + "="*60)
        print("PROCESSING SUMMARY")
        print("="*60)
        print(f"Total emails processed: {self.stats['processed']}")
        print(f"Successfully categorized: {self.stats['categorized']}")
        print(f"Errors: {self.stats['errors']}")
        
        if self.stats['categories']:
            print("\nCategories applied:")
            for category, count in sorted(self.stats['categories'].items(), key=lambda x: x[1], reverse=True):
                print(f"  {category}: {count}")
        
        print("="*60)

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Gmail Email Sorter - Automatically categorize and label emails')
    parser.add_argument('--dry-run', action='store_true', help='Run without making actual changes')
    parser.add_argument('--max-emails', type=int, default=None, help='Maximum number of emails to process')
    
    args = parser.parse_args()
    
    sorter = GmailEmailSorter(dry_run=args.dry_run or config.DRY_RUN)
    sorter.run(max_emails=args.max_emails)

if __name__ == '__main__':
    main()
