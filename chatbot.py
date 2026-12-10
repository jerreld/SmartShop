"""
SmartShop - Rule-Based Customer Service Chatbot

Module: chatbot.py
Purpose: Score each intent in rules.py against the customer's message
(regex patterns + keywords) and return the matching predefined response.
"""

import re
from typing import Dict, List, Tuple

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

        # FIX 1: compile each pattern on its own (re.compile can't take a list)
        self.compiled_rules = {}
        for intent, rule_data in RULES.items():
            self.compiled_rules[intent] = {
                "patterns": [re.compile(p, re.IGNORECASE) for p in rule_data["patterns"]],
                "keywords": rule_data.get("keywords", []),
            }

    def preprocess_input(self, user_input: str) -> str:
        """Lowercase, remove punctuation, and collapse extra spaces."""
        text = user_input.lower()
        text = re.sub(r"[^\w\s]", " ", text)
        return re.sub(r"\s+", " ", text).strip()

    def matched_keyword(self, keyword: str, text: str) -> bool:
        """True if the keyword appears as a whole word or phrase."""
        return re.search(rf"\b{re.escape(keyword)}\b", text) is not None

    def score_intents(self, user_input: str) -> Dict[str, int]:
        """Give every intent a score based on how many patterns/keywords match."""
        # FIX 2: keep the results dict and the running score in separate variables
        scores: Dict[str, int] = {intent: 0 for intent in self.compiled_rules}
        if not user_input or not user_input.strip():
            return scores

        text = self.preprocess_input(user_input)

        for intent, compiled in self.compiled_rules.items():
            score = 0
            for regex in compiled["patterns"]:
                if regex.search(text):
                    score += self.pattern_weight
            for kw in compiled["keywords"]:
                if self.matched_keyword(kw, text):
                    score += self.keyword_weight
            scores[intent] = score

        return scores

    def rank_intents(self, scores: Dict[str, int]) -> List[Tuple[str, int]]:
        return sorted(scores.items(), key=lambda x: x[1], reverse=True)

    def matched_intents(self, user_input: str) -> List[Tuple[str, int]]:
        """Return the top intent plus any others scoring close to it."""
        ranked = [(intent, score)
                  for intent, score in self.rank_intents(self.score_intents(user_input))
                  if score >= self.min_score]
        if not ranked:
            return []

        top_score = ranked[0][1]
        return [(intent, score) for intent, score in ranked
                if score >= top_score * self.multi_intent_threshold]

    # FIX 3: this method was called but never defined
    def get_response(self, intent: str) -> str:
        return self.rules.get(intent, {}).get("response", self.fallback_response)

    def chat(self, user_input: str) -> str:
        """Main entry point used by app.py: message in, reply out."""
        matches = self.matched_intents(user_input)

        if not matches:
            return self.fallback_response

        if len(matches) == 1:
            return self.get_response(matches[0][0])

        # Customer asked about more than one thing: ask them to clarify
        intents_str = ", ".join(f"{intent} (score: {score})" for intent, score in matches)
        return f"Multiple intents detected: {intents_str}. Please clarify your request."


# FIX 4: moved outside the class so it runs as a normal function
def run_cli() -> None:
    bot = SmartShopChatBot()
    print("Welcome to SmartShop ChatBot! Type 'exit' to quit.")

    while True:
        try:
            user_message = input("Customer: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting SmartShop ChatBot. Goodbye!")
            break

        if user_message.lower() == "exit":
            print("Exiting SmartShop ChatBot. Goodbye!")
            break

        scores = {i: s for i, s in bot.score_intents(user_message).items() if s > 0}
        debug_info = ", ".join(f"{name}={pts}" for name, pts in scores.items()) or "fallback"
        print(f"Bot: {bot.chat(user_message)}  (Debug: {debug_info})")


if __name__ == "__main__":
    run_cli()
