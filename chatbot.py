import re
from typing import List, Dict, Optional, Tuple
from rules import RULES, FALLBACK_RESPONSE

class SmartShopChatBot:
    def __init__(self, pattern_weight: int = 3, 
                 keyword_weight: int = 2,
                 min_score: int = 1,
                 multi_intent_threshold: float = 0.75):
        self.rules = RULES
        self.fallback_response = FALLBACK_RESPONSE
        self.pattern_weight = pattern_weight
        self.keyword_weight = keyword_weight
        self.min_score = min_score
        self.multi_intent_threshold = multi_intent_threshold
        self.intent_order: List[str] = list(RULES.keys())
        
        self.compile_rules = {}
        for intent, rule_data in RULES.items():
            patterns = rule_data['patterns']
            keywords = rule_data.get('keywords', [])
            self.compile_rules[intent] = {
                'patterns': re.compile(patterns, re.IGNORECASE),
                'keywords': keywords
            }
            
    def preprocess_input(self, user_input: str) -> str:
        # Convert to lowercase and remove punctuation
        user_input = user_input.lower()
        user_input = re.sub(r'[^\w\s]', '', user_input)
        
        normalized = re.sub(r'\s+', ' ', user_input.strip().lower())
        alum_spaced = re.sub(r'([a-zA-Z])\s+([a-zA-Z])', r'\1 \2', normalized)
        alum_normalized = re.sub(r'([a-zA-Z])\s+([a-zA-Z])', r'\1\2', alum_spaced)
        return user_input, normalized, alum_normalized

    def matched_keyword(self, keyword: str, normalized_input: str, alum_normalized: str) -> bool:
        escaped_keyword = re.escape(keyword)
        pattern = re.compile(rf'\b{escaped_keyword}\b', re.IGNORECASE)
        return bool(pattern.search(normalized_input) or pattern.search(alum_normalized))
    
    def score_intent(self, intent: str, user_input: str, normalized_input: str, alum_normalized: str) -> int:
        scores : Dict[str, int] = {intent: 0 for intent in self.compile_rules}
        if not user_input or not user_input.strip():
            return scores
        
        normalized_txt, alum_txt = self.preprocess_input(user_input)
        
        for intent, compiled in self.compile_rules.items():
            scores = 0
           
            for regex in compiled['patterns']:
                if regex.search(normalized_txt) or regex.search(alum_txt):
                    scores += self.pattern_weight
            
            for kw in compiled['keywords']:
                if self.matched_keyword(kw, normalized_txt, alum_txt):
                    scores += self.keyword_weight
                    
            scores[intent] = scores
        return scores        
    
    def rank_intents(self, scores: Dict[str, int]) -> List[Tuple[str, int]]:
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return ranked               
                   
    def classify_intent(self, user_input: str) -> Optional[str]:
        scores = self.score_intent(user_input, *self.preprocess_input(user_input))
        ranked_intents = self.rank_intents(scores)
        
        if not ranked_intents or ranked_intents[0][1] < self.min_score:
            return None
        
        top_intent, top_score = ranked_intents[0]
        if len(ranked_intents) > 1:
            second_score = ranked_intents[1][1]
            if second_score / top_score >= self.multi_intent_threshold:
                return None
        
        return top_intent, top_score, scores
    
    
    def matched_intent(self, user_input: str) -> Optional[str]:
        scores = self.score_intent(user_input, *self.preprocess_input(user_input))
        ranked = [ (intent, score) for intent, score in self.rank_intents(scores) if score >= self.min_score]
        
        if not ranked:
            return []
        
        top_score = ranked[0][1]
        return [ (intent, score)
                for intent, score in ranked
                if score >= top_score * self.multi_intent_threshold]
        
                       
    def chat(self, user_input: str, allow_multi_intent: bool = True) -> str:
        if allow_multi_intent:
            matched_intents = self.matched_intent(user_input)
            if not matched_intents:
                return self.fallback_response
            elif len(matched_intents) == 1:
                intent, score = matched_intents[0]
                response = self.get_response(intent)
                return response
            else:
                intents_str = ', '.join([f"{intent} (score: {score})" for intent, score in matched_intents])
                return f"Multiple intents detected: {intents_str}. Please clarify your request."
        else:
            intent_info = self.classify_intent(user_input)
            if not intent_info:
                return self.fallback_response
            intent, score, scores = intent_info
        response = self.get_response(user_input)
        return response
    
    def run_cli()-> None:
        bot = SmartShopChatBot()
        print("Welcome to SmartShop ChatBot! Type 'exit' to quit.")
        
        while True: 
            try:
                user_message = input("Customer:").strip()
            except(EOFError, KeyboardInterrupt):
                print("\nExiting SmartShop ChatBot. Goodbye!")
                break
            if user_message.lower() == 'exit':
                print("Exiting SmartShop ChatBot. Goodbye!")
                break
            
            matched = bot.get_matched_intent(user_message)
            reply = bot.get_response(user_message)
            debug_info = ", ".join(f"{name}={pts}" for name, pts in matched.items()) or "fallback"
            
            print(f"Bot: {reply} (Debug: {debug_info})")
            
