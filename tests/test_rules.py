
import re
import unittest

from rules import RULES


class TestReturnRules(unittest.TestCase):

    def test_return_patterns(self):
        questions = [
            "How do I return an item?",
            "What is your return policy?",
            "Can I get a refund?",
            "I want to exchange my purchase.",
            "How do I get my money back?",
            "Can I send this item back?",
            "I am returning my purchase.",
            "Can I RETURN my order?"
        ]

        patterns = RULES["returns"]["patterns"]

        for question in questions:
            with self.subTest(question=question):
                matched = any(
                    re.search(pattern, question, re.IGNORECASE)
                    for pattern in patterns
                )

                self.assertTrue(matched)

    def test_unrelated_questions(self):
        questions = [
            "What are your store hours?",
            "How much does shipping cost?",
            "Where is my package?",
            "Is this product in stock?"
        ]

        patterns = RULES["returns"]["patterns"]

        for question in questions:
            with self.subTest(question=question):
                matched = any(
                    re.search(pattern, question, re.IGNORECASE)
                    for pattern in patterns
                )

                self.assertFalse(matched)


if __name__ == "__main__":
    unittest.main()
