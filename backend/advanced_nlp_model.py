"""
Advanced NLP Model for Comprehensive Question Answering
Uses multiple techniques for better understanding and response generation
Integrates with Google Search API for real-time college information
"""

import json
import re
from typing import Dict, List, Tuple, Any
from collections import Counter
from difflib import SequenceMatcher, get_close_matches
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Optional import for Google Search
try:
    from google_search import GoogleSearchAPI, CollegeSearchHelper
    HAS_GOOGLE_SEARCH = True
except ImportError:
    HAS_GOOGLE_SEARCH = False

class AdvancedNLPModel:
    """
    Advanced NLP model that provides context-aware, comprehensive answers
    Uses synonym matching, semantic analysis, and multi-level matching
    """
    
    def __init__(self, faq_path: str):
        """Initialize the advanced NLP model"""
        self.faq_path = faq_path
        self.faqs = []
        self.keyword_index = {}
        self.intent_patterns = {}
        self.synonym_dict = self._create_synonym_dictionary()
        
        # Initialize Google Search integration
        self.google_search = None
        self.search_helper = None
        if HAS_GOOGLE_SEARCH and os.getenv('GOOGLE_API_KEY'):
            try:
                self.google_search = GoogleSearchAPI()
                self.search_helper = CollegeSearchHelper()
            except Exception as e:
                print(f"Warning: Google Search not available: {str(e)}")
        
        self.load_faqs()
        self.build_indices()
        self.create_intent_patterns()
    
    def _create_synonym_dictionary(self) -> Dict[str, List[str]]:
        """Create a dictionary of common synonyms for flexible matching"""
        return {
            'cost': ['fee', 'price', 'expense', 'charge', 'tuition', 'amount'],
            'admission': ['admit', 'enroll', 'join', 'apply', 'registration'],
            'job': ['placement', 'recruit', 'hire', 'recruit', 'career', 'position', 'offer'],
            'facility': ['facility', 'amenity', 'infrastructure', 'lab', 'resource', 'equipment'],
            'hostel': ['accommodation', 'dorm', 'room', 'residence', 'housing'],
            'studying': ['study', 'learn', 'education', 'course', 'program'],
            'good': ['excellent', 'great', 'best', 'top', 'reputed', 'renowned'],
            'requirement': ['require', 'need', 'necessary', 'mandatory', 'qualify'],
            'ranking': ['rank', 'raank', 'rating', 'position', 'nirf'],
            'scholarship': ['fund', 'financial', 'grant', 'aid', 'support'],
        }
    
    def load_faqs(self):
        """Load FAQ data from JSON file"""
        try:
            with open(self.faq_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.faqs = data.get('faqs', [])
                self.college_info = data.get('college_info', {})
        except FileNotFoundError:
            print(f"Error: FAQ file not found at {self.faq_path}")
            self.faqs = []
    
    def build_indices(self):
        """Build keyword index for faster searching"""
        for faq in self.faqs:
            keywords = faq.get('keywords', [])
            for keyword in keywords:
                if keyword not in self.keyword_index:
                    self.keyword_index[keyword] = []
                self.keyword_index[keyword].append(faq.get('id'))
    
    def create_intent_patterns(self):
        """Create regex patterns for common intent detection - IMPROVED with extensive variations"""
        self.intent_patterns = {
            'ADMISSION': r'\b(admission|admit|admit|enroll|enrollment|eligible|eligibility|10\+2|entry|join|apply|register|registration|criteria|qualification|qualify|course|program|study|entrance|selection|intake)\b',
            'FEES': r'\b(fee|fees|cost|price|tuition|payment|scholarship|financial|paid|charge|afford|expensive|discount|grant|fund|expense|budget|price)\b',
            'ACCREDITATION': r'\b(accredit|nba|naac|aicte|rank|nirf|approve|certified|quality|ranking|rating|standard|authorization|affiliate|affiliation|recognition|award)\b',
            'PLACEMENTS': r'\b(placement|job|recruit|package|offer|employ|career|hired|interview|salary|wage|position|work|recruit|opportunity|position|campus)\b',
            'INFRASTRUCTURE': r'\b(infra|infrastructure|facility|facilities|facility|lab|laboratory|campus|class|classroom|hostel|library|equipment|building|room|dormitory|accommodation|wifi|internet|network|computer|computer)\b',
            'GENERAL': r'.*'
        }
    
    def preprocess_text(self, text: str) -> str:
        """Advanced text preprocessing"""
        text = text.lower().strip()
        # Remove special characters but keep spaces
        text = re.sub(r'[^\w\s]', '', text)
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        return text
    
    def extract_intent(self, text: str) -> str:
        """Extract primary intent from user input"""
        text_lower = text.lower()
        
        for intent, pattern in self.intent_patterns.items():
            if intent != 'GENERAL' and re.search(pattern, text_lower):
                return intent
        
        return 'GENERAL'
    
    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """
        Extract entities (numbers, specific terms, etc.) from text
        """
        entities = {
            'numbers': re.findall(r'\d+', text),
            'years': re.findall(r'\b(2024|2025|2026|2023)\b', text.lower()),
            'terms': re.findall(r'\b(b\.?e|b\.?tech|m\.?tech|lateral)\b', text.lower()),
            'location': re.findall(r'\b(tamil|nadu|chennai|campus)\b', text.lower())
        }
        return entities
    
    def calculate_semantic_similarity(self, text1: str, text2: str) -> float:
        """
        Calculate semantic similarity using multiple methods including fuzzy matching
        """
        # Preprocess both texts
        t1 = self.preprocess_text(text1)
        t2 = self.preprocess_text(text2)
        
        # Method 1: Direct similarity using SequenceMatcher
        direct_similarity = SequenceMatcher(None, t1, t2).ratio()
        
        # Method 2: Word overlap similarity with fuzzy matching
        words1 = set(t1.split())
        words2 = set(t2.split())
        
        # Calculate fuzzy word matches (words that are similar but not identical)
        fuzzy_matches = 0
        for w1 in words1:
            close = get_close_matches(w1, words2, n=1, cutoff=0.6)
            if close:
                fuzzy_matches += 1
        
        if not words1 or not words2:
            fuzzy_word_similarity = 0
        else:
            exact_overlap = len(words1 & words2)
            total_matches = exact_overlap + fuzzy_matches
            union = len(words1 | words2)
            fuzzy_word_similarity = total_matches / union if union > 0 else 0
        
        # Method 3: Longest common substring ratio
        def longest_common_substring_ratio(s1, s2):
            if not s1 or not s2:
                return 0
            matches = SequenceMatcher(None, s1, s2).get_matching_blocks()
            longest = max([m.size for m in matches], default=0)
            return longest / max(len(s1), len(s2))
        
        substring_similarity = longest_common_substring_ratio(t1, t2)
        
        # Method 4: Synonym-aware similarity
        synonym_boost = self._calculate_synonym_similarity(t1, t2)
        
        # Weighted combination with emphasis on fuzzy matching
        combined_similarity = (
            direct_similarity * 0.25 +           # Reduced
            fuzzy_word_similarity * 0.35 +       # Increased (most important)
            substring_similarity * 0.15 +        # Reduced
            synonym_boost * 0.25                 # New: Synonym matching
        )
        
        return combined_similarity
    
    def _calculate_synonym_similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity boost based on synonym matches"""
        words1 = set(text1.split())
        words2 = set(text2.split())
        
        synonym_matches = 0
        
        for word1 in words1:
            # Check if word1 has synonyms in our dictionary
            if word1 in self.synonym_dict:
                synonyms = set(self.synonym_dict[word1])
                if synonyms & words2:
                    synonym_matches += 1
            
            # Check if any word2 has word1 as synonym
            for word2 in words2:
                if word2 in self.synonym_dict and word1 in self.synonym_dict[word2]:
                    synonym_matches += 1
                    break
        
        if not words1:
            return 0
        
        return min(synonym_matches / len(words1), 1.0)
    
    def keyword_overlap_score(self, user_input: str, faq: Dict) -> float:
        """
        Calculate how many keywords from user input match FAQ keywords (with fuzzy matching)
        """
        user_keywords = set(self.preprocess_text(user_input).split())
        faq_keywords = set(faq.get('keywords', []))
        
        if not user_keywords or not faq_keywords:
            return 0.0
        
        # Count exact and fuzzy matches
        matches = 0
        
        for user_kw in user_keywords:
            # Exact match
            if user_kw in faq_keywords:
                matches += 1
            else:
                # Fuzzy match (80% similarity is enough)
                close = get_close_matches(user_kw, faq_keywords, n=1, cutoff=0.7)
                if close:
                    matches += 0.7  # Partial credit for fuzzy match
                
                # Check synonyms
                if user_kw in self.synonym_dict:
                    for synonym in self.synonym_dict[user_kw]:
                        if synonym in faq_keywords:
                            matches += 0.8
                            break
        
        # Length consideration - more keywords checked = better
        length_bonus = min(len(user_keywords) / 10, 0.3)  # Small bonus for thorough query
        
        total_score = (matches / max(len(user_keywords), len(faq_keywords))) + length_bonus
        
        return min(total_score, 1.0)
    
    
    def intent_match_score(self, user_input: str, faq: Dict) -> float:
        """
        Calculate score based on intent matching
        """
        user_intent = self.extract_intent(user_input)
        faq_intent = faq.get('intent', 'GENERAL')
        
        if user_intent == faq_intent or faq_intent == 'GENERAL':
            return 1.0
        elif user_intent == 'GENERAL' and faq_intent != 'GENERAL':
            return 0.5
        else:
            return 0.3
    
    def calculate_relevance_score(self, user_input: str, faq: Dict) -> float:
        """
        Calculate comprehensive relevance score using multiple factors
        """
        # Get individual scores
        semantic_score = self.calculate_semantic_similarity(user_input, faq.get('question', ''))
        keyword_score = self.keyword_overlap_score(user_input, faq)
        intent_score = self.intent_match_score(user_input, faq)
        
        # Weighted combination
        total_score = (
            semantic_score * 0.45 +
            keyword_score * 0.35 +
            intent_score * 0.20
        )
        
        return total_score
    
    def find_relevant_faqs(self, user_input: str, top_k: int = 5) -> List[Tuple[Dict, float]]:
        """
        Find top K most relevant FAQs for a given query
        """
        scores = []
        
        for faq in self.faqs:
            score = self.calculate_relevance_score(user_input, faq)
            scores.append((faq, score))
        
        # Sort by score (descending)
        scores.sort(key=lambda x: x[1], reverse=True)
        
        return scores[:top_k]
    
    def generate_comprehensive_answer(self, user_input: str, confidence_threshold: float = 0.20) -> Dict[str, Any]:
        """
        Generate a comprehensive answer by combining multiple relevant FAQs
        IMPROVED: Lower threshold (0.20) and better fallback for unknown questions
        """
        relevant_faqs = self.find_relevant_faqs(user_input, top_k=5)
        
        # Try to find best match
        best_match = None
        for faq, score in relevant_faqs:
            if score >= confidence_threshold:
                best_match = (faq, score)
                break
        
        if best_match:
            best_faq, best_score = best_match
            
            # Get multiple FAQs for combining (more lenient)
            combined_faqs = [faq for faq, score in relevant_faqs if score > (confidence_threshold - 0.05)]
            
            if len(combined_faqs) > 1:
                answer = self._combine_answers(combined_faqs)
            else:
                answer = best_faq.get('answer', '')
            
            return {
                'success': True,
                'response': answer,
                'confidence': round(best_score * 100, 2),
                'intent': best_faq.get('intent', 'GENERAL'),
                'matched_faq_id': best_faq.get('id'),
                'matched_faqs': [faq.get('id') for faq, _ in relevant_faqs[:3]],
                'answer_sources': len(combined_faqs),
                'follow_up_tips': self._generate_follow_up_suggestions(combined_faqs)
            }
        else:
            # IMPROVED: Better fallback - provide HELPFUL information instead of just failing
            intent = self.extract_intent(user_input)
            fallback_answer = self._generate_smart_fallback(user_input, intent, relevant_faqs[:3])
            
            return {
                'success': True,  # Changed to True - we still help!
                'response': fallback_answer['answer'],
                'confidence': fallback_answer['confidence'],
                'intent': intent,
                'matched_faq_id': None,
                'suggestion': fallback_answer['suggestion'],
                'related_topics': fallback_answer['related_topics']
            }
    
    def _generate_smart_fallback(self, user_input: str, intent: str, close_matches: List[Tuple[Dict, float]]) -> Dict:
        """
        Generate smart fallback response that tries to help even when exact match isn't found
        """
        # If we have close matches, reference them
        if close_matches and close_matches[0][1] > 0.15:
            faq, score = close_matches[0]
            answer = f"Based on your question about '{intent.title()}', here's the closest information we found:\n\n{faq.get('answer', '')}"
            confidence = score * 100
            suggestion = "This might not be exactly what you're looking for. You can:\n- Refine your question with more specific terms\n- Browse related topics below"
        else:
            # No close matches, but provide helpful guidance by intent
            answer, suggestion = self._get_intent_based_help(intent)
            confidence = 0
        
        # Get related topics by intent
        related_faqs = [faq for faq in self.faqs if faq.get('intent') == intent][:3]
        related_topics = [f"{faq.get('question', 'Unknown')}" for faq in related_faqs]
        
        return {
            'answer': answer,
            'confidence': confidence,
            'suggestion': suggestion,
            'related_topics': related_topics
        }
    
    def _get_intent_based_help(self, intent: str) -> Tuple[str, str]:
        """Provide helpful information based on detected intent"""
        guidance = {
            'ADMISSION': (
                "It seems you're asking about admissions. Here's what we offer:\n"
                "• B.Tech Admission Requirements\n"
                "• Lateral Entry for Diploma Holders\n"
                "• TNEA Counseling Process\n"
                "• Anna University Affiliation\n\n"
                "Please contact: admissions@sece.edu.in",
                "Try asking about specific admission topics like 'Do I need 10+2?' or 'Lateral entry'"
            ),
            'FEES': (
                "You're asking about fees and costs. We have information on:\n"
                "• B.Tech Annual Fee: ₹1.72 Lakhs\n"
                "• Scholarship Opportunities\n"
                "• Payment Plans & Options\n\n"
                "Contact Finance Office: finance@sece.edu.in",
                "Ask about specific fee-related topics like 'fee structure', 'scholarship', or 'payment'"
            ),
            'PLACEMENTS': (
                "You're interested in placements. Key information:\n"
                "• Highest Package: ₹44 LPA\n"
                "• Average Package: ₹10 LPA\n"
                "• Placement Rate: 90%+\n"
                "• Top Recruiters\n\n"
                "Contact Placement Office",
                "Ask about 'placement statistics', 'average package', or 'top recruiters'"
            ),
            'ACCREDITATION': (
                "You're asking about our accreditations and rankings:\n"
                "• NBA Accredited\n"
                "• NAAC++ Rated\n"
                "• NIRF Ranking: 201-300\n"
                "• AICTE Approved\n\n"
                "Contact Academic Affairs",
                "Ask about 'NBA', 'NIRF ranking', 'accreditation', or 'quality'"
            ),
            'INFRASTRUCTURE': (
                "You're asking about our facilities and infrastructure:\n"
                "• Modern Laboratory Equipment\n"
                "• Hostel Facilities (Boys & Girls)\n"
                "• Sports and Recreation\n"
                "• Library and Digital Resources\n\n"
                "Contact Administration",
                "Ask about 'hostel', 'labs', 'facilities', or 'campus infrastructure'"
            ),
            'GENERAL': (
                "I'm not sure exactly what you're asking. I can help with:\n"
                "• Admissions & Eligibility\n"
                "• Fees & Scholarships\n"
                "• Placements & Careers\n"
                "• Accreditations & Rankings\n"
                "• Infrastructure & Facilities\n\n"
                "General Inquiry: info@sece.edu.in",
                "Be more specific about which topic you're interested in"
            )
        }
        
        return guidance.get(intent, guidance['GENERAL'])
    
    
    def _combine_answers(self, faqs: List[Dict]) -> str:
        """Combine answers from multiple FAQs"""
        if not faqs:
            return ""
        
        if len(faqs) == 1:
            return faqs[0].get('answer', '')
        
        # For multiple FAQs, create a combined answer
        combined = "Here's comprehensive information:\n\n"
        
        for i, faq in enumerate(faqs, 1):
            answer = faq.get('answer', '')
            combined += f"• {answer}\n"
        
        return combined
    
    def _generate_follow_up_suggestions(self, faqs: List[Dict]) -> List[str]:
        """Generate follow-up question suggestions"""
        suggestions = []
        
        # Extract related questions from FAQ questions
        for faq in faqs[:2]:
            question = faq.get('question', '')
            suggestions.append(f"You might also ask: {question}")
        
        return suggestions
    
    def _generate_fallback_response(self, user_input: str) -> str:
        """Generate a helpful fallback response (now improved)"""
        intent = self.extract_intent(user_input)
        answer, _ = self._get_intent_based_help(intent)
        return answer
    
    def get_related_faqs(self, faq_id: int, limit: int = 3) -> List[Dict]:
        """Get FAQs related to a specific FAQ"""
        target_faq = next((f for f in self.faqs if f.get('id') == faq_id), None)
        
        if not target_faq:
            return []
        
        # Find FAQs with similar intent or keywords
        related = []
        target_intent = target_faq.get('intent')
        target_keywords = set(target_faq.get('keywords', []))
        
        for faq in self.faqs:
            if faq.get('id') == faq_id:
                continue
            
            faq_intent = faq.get('intent')
            faq_keywords = set(faq.get('keywords', []))
            
            # Calculate relatedness
            intent_match = 1 if faq_intent == target_intent else 0
            keyword_overlap = len(target_keywords & faq_keywords) / max(len(target_keywords), len(faq_keywords), 1)
            
            relatedness_score = (intent_match * 0.5) + (keyword_overlap * 0.5)
            
            if relatedness_score > 0:
                related.append((faq, relatedness_score))
        
        # Sort and return top results
        related.sort(key=lambda x: x[1], reverse=True)
        return [faq for faq, _ in related[:limit]]
    
    def search_faqs(self, query: str, limit: int = 5) -> List[Dict]:
        """Search FAQs by query"""
        results = []
        
        for faq in self.faqs:
            score = self.calculate_relevance_score(query, faq)
            results.append((faq, score))
        
        results.sort(key=lambda x: x[1], reverse=True)
        return [faq for faq, _ in results[:limit] if faq]


def initialize_advanced_model(faq_path: str = None) -> AdvancedNLPModel:
    """Initialize and return advanced NLP model instance"""
    import os
    
    if faq_path is None:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        faq_path = os.path.join(current_dir, '..', 'data', 'faq_data.json')
    
    return AdvancedNLPModel(faq_path)
