import json
import random
import re
import os
from typing import Dict, List, Optional

class AdvancedNumerologyLLM:
    """
    Advanced Expert System for Numerology.
    Uses regex-based token matching and a rich external JSON knowledge base
    to mimic a high-intelligence conversational AI.
    """
    
    def __init__(self, model_path: str = "../models/fine_tuned_model"):
        self.data_path = os.path.join(os.path.dirname(__file__), 'data', 'knowledge.json')
        self.kb = self._load_knowledge_base()
        print("✅ Advanced Expert System AI (Version 2.0) initialized successfully!")

    def _load_knowledge_base(self) -> Dict:
        """Load comprehensive numerology knowledge base from JSON"""
        try:
            with open(self.data_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"⚠️ Could not load external knowledge base: {e}. Using fallback.")
            return {
                "greetings": ["Hello! System ready."],
                "fallbacks": ["I am ready to help with numerology."],
                "concepts": {},
                "numbers": {}
            }

    def generate_response(self, input_text: str, max_length: int = 50) -> str:
        """
        Generate a 'ChatGPT-like' context-aware response using smart pattern matching.
        """
        query = input_text.lower().strip()
        
        # 0. Precise Greeting Detection (Whole word only)
        # Prevents "relationship" matching "hi"
        if self._check_greeting(query):
            return random.choice(self.kb['greetings'])

        # 1. Direct Number Info (e.g. "tell me about 7")
        number_match = re.search(r'\b(\d{1,2})\b', query)
        if number_match:
            number = number_match.group(1)
            if number in self.kb['numbers']:
                return self.kb['numbers'][number]

        # 2. Concept Matching (Topic based)
        best_match_response = self._find_best_concept_match(query)
        if best_match_response:
            return best_match_response

        # 3. Smart Fallback / Conversation Pivot
        return random.choice(self.kb['fallbacks'])

    def _check_greeting(self, query: str) -> bool:
        """Check for greetings using precise word boundaries"""
        greeting_patterns = [
            r'\bhi\b', r'\bhello\b', r'\bhey\b', r'\bstart\b', 
            r'\bgreetings\b', r'\bhowdy\b', r'\bsup\b'
        ]
        return any(re.search(pattern, query) for pattern in greeting_patterns)

    def _find_best_concept_match(self, query: str) -> Optional[str]:
        """Find the most relevant concept based on keyword overlap"""
        best_score = 0
        best_response = None

        if 'concepts' not in self.kb:
            return None

        for concept, data in self.kb['concepts'].items():
            keywords = data.get('keywords', [])
            score = 0
            for kw in keywords:
                # Whole word match for short keywords, loose match for long ones
                if len(kw) < 4:
                    if re.search(rf'\b{re.escape(kw)}\b', query):
                        score += 5
                else:
                    if kw in query:
                        score += 3
            
            if score > best_score:
                best_score = score
                best_response = data['response']

        # Threshold to avoid weak matches
        return best_response if best_score > 0 else None

    # Mock methods to maintain API compatibility
    def train(self, *args, **kwargs):
        return {"status": "success", "message": "Expert system knowledge updated"}
        
    def save_model(self, *args, **kwargs):
        pass

    def load_model(self, *args, **kwargs):
        pass

class HybridNumerologyExpert:
    """Hybrid system combining rule-based and Expert System approaches"""
    
    def __init__(self):
        self.expert_system = AdvancedNumerologyLLM()
        # We can keep specific logic here or delegate fully to the enhanced expert system
        # For now, let's keep it simple and delegate mostly, but handle the "calculation result" context.
    
    def process_query(self, user_query: str, user_context: Dict) -> str:
        """Process query using smart engine"""
        
        # Get core response
        response = self.expert_system.generate_response(user_query)
        
        # Post-Process: Add context if relevant
        # If the user asks about "my number" or "my life path", try to use the stored number
        query_lower = user_query.lower()
        if ('my' in query_lower or 'i ' in query_lower) and user_context.get('life_path_number'):
            lp_num = str(user_context['life_path_number'])
            
            # If the response was generic fallback, FORCE a pivot to their number
            if response in self.expert_system.kb['fallbacks']:
                response = f"I see you're a Life Path {lp_num}. {self.expert_system.kb['numbers'].get(lp_num, '')}"
            
            # If response is about Life Path general info, personalize it
            elif "Life Path Number" in response and str(lp_num) not in response:
                 response += f"\n\n**For you specifically:** You are a **Life Path {lp_num}**! {self.expert_system.kb['numbers'].get(lp_num, '')}"

        return response
