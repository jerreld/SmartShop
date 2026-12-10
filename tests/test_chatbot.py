import unittest
from unittest.mock import patch
from chatbot import SmartShopChatBot
from rules import RULES, FALLBACK_RESPONSE

class TestChatbot(unittest.TestCase):
    def setUp(self):
        self.bot = SmartShopChatBot()

    def test_preprocessing(self):
        self.assertEqual(self.bot.preprocess_input('  HELLO,   WORLD! '), 'hello world')
        self.assertEqual(self.bot.preprocess_input("hasn't"), 'hasn t')

    def test_keywords(self):
        for rule in RULES.values():
            for kw in rule['keywords']:
                with self.subTest(keyword=kw):
                    self.assertTrue(self.bot.matched_keyword(kw, 'please ' + kw + ' now'))
                    self.assertFalse(self.bot.matched_keyword(kw, 'x' + kw + 'x'))

    def test_weights(self):
        self.assertEqual(self.bot.score_intents('return')['returns'], 5)
        self.assertEqual(self.bot.score_intents('returning')['returns'], 3)
        self.assertEqual(self.bot.score_intents('cancel')['orders'], 2)
        self.assertEqual(SmartShopChatBot(pattern_weight=4, keyword_weight=1).score_intents('return')['returns'], 5)

    def test_repetition(self):
        self.assertEqual(self.bot.score_intents('return return'), self.bot.score_intents('return'))

    def test_ranking(self):
        self.assertEqual(self.bot.rank_intents({'a': 2, 'b': 8, 'c': 4}), [('b',8),('c',4),('a',2)])

    def test_threshold_boundary(self):
        with patch.object(self.bot, 'score_intents', return_value={'returns': 8, 'shipping': 6, 'orders': 5}):
            self.assertEqual(self.bot.matched_intents('query'), [('returns',8),('shipping',6)])

    def test_minimum_score(self):
        self.assertEqual(SmartShopChatBot(min_score=6).matched_intents('return'), [])

    def test_all_responses(self):
        for intent, query in zip(RULES, ['refund', 'free shipping', 'tracking number', 'restock', 'store hours', 'phone']):
            with self.subTest(intent=intent):
                self.assertEqual(self.bot.chat(query), RULES[intent]['response'])
                self.assertEqual(self.bot.get_response(intent), RULES[intent]['response'])

    def test_fallback(self):
        for query in ['', '   ', '!!!', 'zebra piano galaxy']:
            with self.subTest(query=query):
                self.assertEqual(self.bot.chat(query), FALLBACK_RESPONSE)
        self.assertEqual(self.bot.get_response('unknown'), FALLBACK_RESPONSE)

    def test_clarification(self):
        reply = self.bot.chat('refund and delivery')
        self.assertIn('Please clarify', reply)
        self.assertIn('returns', reply)
        self.assertIn('shipping', reply)
