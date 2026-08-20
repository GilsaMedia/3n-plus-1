"""
Email categorization logic
"""
import re
from typing import Dict, List, Optional
import config

class EmailCategorizer:
    def __init__(self, use_ai: bool = False, openai_api_key: Optional[str] = None):
        self.use_ai = use_ai and openai_api_key
        self.categories = config.EMAIL_CATEGORIES
        
        if self.use_ai:
            try:
                from openai import OpenAI
                self.openai_client = OpenAI(api_key=openai_api_key)
            except Exception as e:
                print(f"Warning: Could not initialize OpenAI client: {e}")
                self.use_ai = False
    
    def categorize_email(self, subject: str, sender: str, snippet: str, body: str = "") -> List[str]:
        """
        Categorize an email based on its content
        Returns a list of category names that apply
        """
        if self.use_ai:
            return self._categorize_with_ai(subject, sender, snippet, body)
        else:
            return self._categorize_with_rules(subject, sender, snippet, body)
    
    def _categorize_with_rules(self, subject: str, sender: str, snippet: str, body: str) -> List[str]:
        """Rule-based categorization using keywords"""
        matched_categories = []
        
        combined_text = f"{subject} {sender} {snippet} {body}".lower()
        
        for category, config_data in self.categories.items():
            keywords = config_data.get('keywords', [])
            for keyword in keywords:
                if re.search(r'\b' + re.escape(keyword.lower()) + r'\b', combined_text):
                    matched_categories.append(category)
                    break
        
        if not matched_categories:
            matched_categories.append('Uncategorized')
        
        return matched_categories
    
    def _categorize_with_ai(self, subject: str, sender: str, snippet: str, body: str) -> List[str]:
        """AI-based categorization using OpenAI"""
        try:
            categories_list = ", ".join(self.categories.keys())
            
            prompt = f"""Analyze this email and categorize it into one or more of these categories: {categories_list}

Email Details:
From: {sender}
Subject: {subject}
Preview: {snippet}

Return only the category names as a comma-separated list. If multiple categories apply, include them all.
If no category fits well, return 'Uncategorized'."""

            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an email categorization assistant. Analyze emails and assign them to appropriate categories."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=50,
                temperature=0.3
            )
            
            result = response.choices[0].message.content.strip()
            categories = [cat.strip() for cat in result.split(',')]
            
            valid_categories = [cat for cat in categories if cat in self.categories or cat == 'Uncategorized']
            
            return valid_categories if valid_categories else ['Uncategorized']
            
        except Exception as e:
            print(f"AI categorization failed: {e}. Falling back to rule-based.")
            return self._categorize_with_rules(subject, sender, snippet, body)
    
    def get_category_color(self, category: str) -> str:
        """Get the color for a category"""
        return self.categories.get(category, {}).get('color', 'gray')
