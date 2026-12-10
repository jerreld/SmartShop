import re
import unittest
from rules import RULES, FALLBACK_RESPONSE

EXAMPLES = {
    'returns': ['returning', 'refunded', 'exchanged', 'money back', 'send it back', 'return policy'],
    'shipping': ['shipped', 'deliveries', 'ship', 'how long until it arrives'.replace('arrives','arrive'), 'shipping rates', 'free shipping', 'express shipping', 'standard shipping', 'delivery fee'],
    'orders': ['where is my package', 'tracking', 'order status', 'cancel my order', 'place an order', "hasn't arrived", 'update my order'],
    'products': ['products', 'out of stock', 'restocking', 'sizes', 'do you carry', 'availability'],
    'store_hours': ['hours', 'opening', 'closing', 'what time', 'weekends'],
    'store_info': ['contact', 'call', 'email', 'address', 'located', 'customer service', 'speak to a human', 'about smartshop'],
}

class TestRules(unittest.TestCase):
    def test_intents(self):
        self.assertEqual(set(RULES), set(EXAMPLES))

    def test_schema(self):
        for intent, rule in RULES.items():
            with self.subTest(intent=intent):
                for key in ('keywords', 'patterns'):
                    self.assertIsInstance(rule[key], list)
                    self.assertTrue(rule[key])
                    self.assertTrue(all(isinstance(x, str) and x.strip() for x in rule[key]))
                    self.assertEqual(len(rule[key]), len(set(rule[key])))
                self.assertIsInstance(rule['response'], str)
                self.assertTrue(rule['response'].strip())

    def test_every_regex(self):
        for intent, examples in EXAMPLES.items():
            self.assertEqual(len(examples), len(RULES[intent]['patterns']))
            for pattern, example in zip(RULES[intent]['patterns'], examples):
                with self.subTest(intent=intent, pattern=pattern):
                    regex = re.compile(pattern, re.IGNORECASE)
                    self.assertIsNotNone(regex.search(example.upper()))
                    self.assertIsNone(regex.search('zebra piano galaxy'))
                    self.assertIsNone(regex.search(''))

    def test_responses(self):
        responses = [r['response'] for r in RULES.values()]
        self.assertEqual(len(set(responses)), len(responses))
        self.assertIsInstance(FALLBACK_RESPONSE, str)
        self.assertTrue(FALLBACK_RESPONSE.strip())
        self.assertNotIn(FALLBACK_RESPONSE, responses)
