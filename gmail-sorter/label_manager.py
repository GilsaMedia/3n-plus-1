"""
Gmail label management
"""
from typing import Dict, List, Optional

class LabelManager:
    def __init__(self, service):
        self.service = service
        self.labels_cache = {}
        self._load_existing_labels()
    
    def _load_existing_labels(self):
        """Load existing Gmail labels into cache"""
        try:
            results = self.service.users().labels().list(userId='me').execute()
            labels = results.get('labels', [])
            
            for label in labels:
                self.labels_cache[label['name']] = label['id']
            
            print(f"Loaded {len(self.labels_cache)} existing labels")
        except Exception as e:
            print(f"Error loading labels: {e}")
    
    def get_or_create_label(self, label_name: str, color: Optional[str] = None) -> str:
        """Get existing label ID or create new label"""
        if label_name in self.labels_cache:
            return self.labels_cache[label_name]
        
        return self._create_label(label_name, color)
    
    def _create_label(self, label_name: str, color: Optional[str] = None) -> str:
        """Create a new Gmail label"""
        try:
            label_object = {
                'name': label_name,
                'labelListVisibility': 'labelShow',
                'messageListVisibility': 'show'
            }
            
            if color:
                color_map = {
                    'red': {'backgroundColor': '#fb4c2f', 'textColor': '#ffffff'},
                    'orange': {'backgroundColor': '#ffad47', 'textColor': '#000000'},
                    'yellow': {'backgroundColor': '#fad165', 'textColor': '#000000'},
                    'green': {'backgroundColor': '#16a766', 'textColor': '#ffffff'},
                    'cyan': {'backgroundColor': '#43d692', 'textColor': '#000000'},
                    'blue': {'backgroundColor': '#4a86e8', 'textColor': '#ffffff'},
                    'purple': {'backgroundColor': '#a479e2', 'textColor': '#ffffff'},
                    'gray': {'backgroundColor': '#e3e3e3', 'textColor': '#000000'},
                    'white': {'backgroundColor': '#ffffff', 'textColor': '#000000'}
                }
                
                if color in color_map:
                    label_object['color'] = color_map[color]
            
            label = self.service.users().labels().create(
                userId='me',
                body=label_object
            ).execute()
            
            label_id = label['id']
            self.labels_cache[label_name] = label_id
            
            print(f"Created new label: {label_name}")
            return label_id
            
        except Exception as e:
            print(f"Error creating label '{label_name}': {e}")
            return None
    
    def apply_labels_to_email(self, email_id: str, label_names: List[str], colors: Dict[str, str] = None) -> bool:
        """Apply labels to an email"""
        try:
            label_ids = []
            
            for label_name in label_names:
                color = colors.get(label_name) if colors else None
                label_id = self.get_or_create_label(label_name, color)
                if label_id:
                    label_ids.append(label_id)
            
            if not label_ids:
                return False
            
            self.service.users().messages().modify(
                userId='me',
                id=email_id,
                body={'addLabelIds': label_ids}
            ).execute()
            
            return True
            
        except Exception as e:
            print(f"Error applying labels to email {email_id}: {e}")
            return False
    
    def remove_labels_from_email(self, email_id: str, label_names: List[str]) -> bool:
        """Remove labels from an email"""
        try:
            label_ids = [self.labels_cache[name] for name in label_names if name in self.labels_cache]
            
            if not label_ids:
                return False
            
            self.service.users().messages().modify(
                userId='me',
                id=email_id,
                body={'removeLabelIds': label_ids}
            ).execute()
            
            return True
            
        except Exception as e:
            print(f"Error removing labels from email {email_id}: {e}")
            return False
