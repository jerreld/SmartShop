"""Fixed, manually labeled evaluation set; run from repository root."""
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean, median
from time import perf_counter_ns
from chatbot import SmartShopChatBot
from rules import RULES, FALLBACK_RESPONSE

CASES = {
    'returns': ['Can I get my money back?', 'I need to send these shoes back.', 'What is the deadline for exchanges?', 'REFUND please!!!', 'Can I return my order?', 'I changed my mind about this product.', 'Can I get reimbursed?', 'How long until my refund arrives?'],
    'shipping': ['What does delivery cost?', 'Is express shipping an option?', 'How much to ship a jacket?', 'FREE SHIPPING???', 'Do you deliver on weekends?', 'How long before my parcel gets here?', 'What are your postage charges?', 'Can you ship products overseas?'],
    'orders': ['Where did my package go?', 'I need a tracking number.', 'Please cancel my order.', 'Can I update my order?', 'My parcel never showed up.', "It hasn't arrived yet.", 'Where is my shipped order?', 'How do I place an order?'],
    'products': ['Do you carry headphones?', 'Is the blue jacket in stock?', 'When will you restock?', 'What sizes are there?', 'OUT OF STOCK?', 'Can I buy a toaster here?', 'Is the red one available?', 'What kind of merchandise do you offer?'],
    'store_hours': ['When do you open?', 'What are your holiday hours?', 'Are you closed on Sundays?', 'What time do you close?', 'Are you open on weekends?', 'What are your customer service hours?', 'When can I reach a representative?', 'STORE   HOURS!!!'],
    'store_info': ['How can I contact you?', 'What is your email address?', 'Can I speak to a human?', 'Where are you located?', 'Tell me about SmartShop.', 'Is there a number I can call?', 'How do I reach someone?', 'CUSTOMER SERVICE please'],
    'clarify': ['Can I get a refund and track my package?', 'What are your shipping fees and return policy?', 'Do you have a phone number and what are your hours?', 'Can I exchange this and check product availability?', 'Tell me about delivery and refunds.', 'Can I cancel my order and get a refund?'],
    'fallback': ['What is the capital of France?', 'Tell me a joke.', 'How do I bake bread?', 'What is the weather tomorrow?', 'Can you solve 2 + 2?', 'Who won the basketball game?'],
}

def main():
    bot = SmartShopChatBot()
    rows = []
    counts = defaultdict(lambda: [0, 0])
    for expected, queries in CASES.items():
        for query in queries:
            matches = bot.matched_intents(query)
            actual = 'fallback' if not matches else 'clarify' if len(matches)>1 else matches[0][0]
            reply = bot.chat(query)
            correct = actual == expected
            response_ok = (reply == FALLBACK_RESPONSE if expected == 'fallback' else ('Please clarify' in reply if expected == 'clarify' else reply == RULES[expected]['response']))
            counts[expected][0] += correct
            counts[expected][1] += 1
            rows.append(dict(query=query, expected=expected, actual=actual, correct=correct, response_routing_correct=response_ok, scores=str(bot.score_intents(query)), reply=reply))
    for row in rows:
        if not row['correct']:
            print(f"MISS: {row['query']} | expected {row['expected']} | got {row['actual']}")
    print('\nAccuracy by category:')
    for label, (ok, total) in counts.items():
        print(f'{label:15} {ok}/{total} ({ok/total:.1%})')
    total = len(rows)
    ok = sum(r['correct'] for r in rows)
    single = [r for r in rows if r['expected'] in RULES]
    print(f'Overall: {ok}/{total} ({ok/total:.1%})')
    print(f'Single-intent: {sum(r["correct"] for r in single)}/{len(single)} ({sum(r["correct"] for r in single)/len(single):.1%})')
    print(f'Response routing: {sum(r["response_routing_correct"] for r in rows)}/{total}')
    # Warm engine; time only chat(), not scoring diagnostics, printing or Flask.
    times = []
    for _ in range(30):
        for row in rows:
            start = perf_counter_ns()
            bot.chat(row['query'])
            times.append((perf_counter_ns()-start)/1e6)
    print(f'Latency ({len(times)} calls): mean {mean(times):.3f} ms; median {median(times):.3f} ms')
    with Path('performance_results.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)

if __name__ == '__main__':
    main()
