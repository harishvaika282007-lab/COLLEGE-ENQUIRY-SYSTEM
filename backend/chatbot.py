import json
import re
from difflib import SequenceMatcher
from typing import Dict, List, Tuple
import os

class StudentChatbot:
    def __init__(self, faq_path: str):
        """Initialize the chatbot with FAQ data"""
        self.faq_path = faq_path
        self.faqs = []
        self.load_faqs()
        
    def load_faqs(self):
        """Load FAQ data from JSON file"""
        try:
            with open(self.faq_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.faqs = data.get('faqs', [])
        except FileNotFoundError:
            print(f"Error: FAQ file not found at {self.faq_path}")
            self.faqs = []
    
    def preprocess_text(self, text: str) -> str:
        """Preprocess user input"""
        text = text.lower().strip()
        text = re.sub(r'[^\w\s]', '', text)  # Remove special characters
        return text
    
    def extract_keywords(self, text: str) -> List[str]:
        """Extract keywords from user input"""
        keywords = text.split()
        return keywords
    
    def calculate_similarity(self, user_input: str, question: str) -> float:
        """Calculate similarity between user input and FAQ question using SequenceMatcher"""
        user_input = self.preprocess_text(user_input)
        question = self.preprocess_text(question)
        
        similarity = SequenceMatcher(None, user_input, question).ratio()
        return similarity
    
    def keyword_matching(self, user_input: str, faq: Dict) -> float:
        """Calculate keyword match score"""
        user_keywords = set(self.extract_keywords(self.preprocess_text(user_input)))
        faq_keywords = set(faq.get('keywords', []))
        
        if not user_keywords or not faq_keywords:
            return 0.0
        
        matches = len(user_keywords.intersection(faq_keywords))
        max_possible = len(user_keywords.union(faq_keywords))
        
        return matches / max_possible if max_possible > 0 else 0.0
    
    def find_best_match(self, user_input: str, threshold: float = 0.4) -> Tuple[Dict, float]:
        """Find the best matching FAQ for user input"""
        best_faq = None
        best_score = 0
        
        user_input_processed = self.preprocess_text(user_input)
        
        for faq in self.faqs:
            # Combine multiple scoring methods
            similarity_score = self.calculate_similarity(user_input, faq.get('question', ''))
            keyword_score = self.keyword_matching(user_input_processed, faq)
            
            # Weighted combination
            combined_score = (similarity_score * 0.6) + (keyword_score * 0.4)
            
            if combined_score > best_score:
                best_score = combined_score
                best_faq = faq
        
        if best_score >= threshold:
            return best_faq, best_score
        else:
            return None, best_score
    
    def get_response(self, user_input: str) -> Dict:
        """Get chatbot response for user input"""
        if not user_input.strip():
            return {
                'response': 'Please ask me a question about Sri Eshwar College of Engineering. I can help with information about admissions, fees, placements, accreditations, and infrastructure.',
                'confidence': 0,
                'matched_faq': None
            }
        
        best_match, confidence = self.find_best_match(user_input)
        
        if best_match:
            return {
                'response': best_match.get('answer', 'I did not find a suitable answer.'),
                'confidence': round(confidence * 100, 2),
                'matched_faq': best_match.get('id'),
                'intent': best_match.get('intent', 'GENERAL')
            }
        else:
            return {
                'response': 'I could not find a specific answer to your question. However, I can help with:\n- Admissions and Eligibility\n- Fee Structure\n- Accreditations\n- Placements\n- Infrastructure and Facilities\n\nPlease contact our admissions office for more specific queries: admissions@sece.edu.in',
                'confidence': 0,
                'matched_faq': None
            }
    
    def get_suggestions(self, user_input: str, limit: int = 3) -> List[Dict]:
        """Get suggested FAQs based on user input"""
        suggestions = []
        
        for faq in self.faqs:
            similarity_score = self.calculate_similarity(user_input, faq.get('question', ''))
            keyword_score = self.keyword_matching(self.preprocess_text(user_input), faq)
            combined_score = (similarity_score * 0.6) + (keyword_score * 0.4)
            
            suggestions.append({
                'question': faq.get('question', ''),
                'score': round(combined_score * 100, 2),
                'faq_id': faq.get('id')
            })
        
        suggestions.sort(key=lambda x: x['score'], reverse=True)
        return suggestions[:limit]


def initialize_chatbot(faq_path: str = None) -> StudentChatbot:
    """Initialize and return chatbot instance"""
    if faq_path is None:
        # Try to find faq_data.json in the data directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        faq_path = os.path.join(current_dir, '..', 'data', 'faq_data.json')
    
    return StudentChatbot(faq_path)
