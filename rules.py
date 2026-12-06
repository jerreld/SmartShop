
"""
SmartShop - Rule-Based Customer Service Chatbot

Module: rules.py
Purpose: Define chatbot intents, keywords, regular
expressions, and predefined customer service responses.
"""

RULES = {
    "returns": {
        "keywords": [
            "return",
            "returns",
            "refund",
            "refunds",
            "exchange",
            "exchanges",
            "money back"
        ],
    
        "patterns": [
            r"\breturn(?:s|ing|ed)?\b",
            r"\brefund(?:s|ing|ed)?\b",
            r"\bexchang(?:e|es|ing|ed)\b",
            r"\bmoney\s+back\b",
            r"\bsend\b.*\bback\b",
            r"\breturn\s+policy\b"
        ],

        "response": (
            "Items can be returned or exchanged within "
            "30 days of delivery. Refunds are processed "
            "within 5-7 business days after the return "
            "is approved. Please have your order number "
            "ready when contacting customer service."
        )
    },
    "shipping": {
        "keywords": [
            "shipping",
            "delivery",
            "shipping cost",
            "shipping fee",
            "free shipping",
            "standard shipping",
            "express shipping",
            "shipping time"
        ],

        "patterns": [
            r"\bshipp(?:ing|ed)\b",
            r"\bdeliver(?:y|ies|ed|ing)?\b",
            r"\bship\b",
            r"\bhow long\b.*\b(?:arrive|arrival)\b",
            r"\bshipping\s+(?:cost|fee|rates?)\b",
            r"\bfree\s+shipping\b",
            r"\bexpress\s+shipping\b",
            r"\bstandard\s+shipping\b",
            r"\bdelivery\s+(?:time|cost|fee)\b"
        ],

        "response": (
            "Standard shipping takes 3-5 business days "
            "and costs $5.99. Standard shipping is free "
            "on orders of $50 or more. Express shipping "
            "is also available and takes 1-2 business days."
        )
    }

}

FALLBACK_RESPONSE = (
    "I'm sorry, I didn't understand your question. "
    "I can help with shipping, returns, orders, products, "
    "store hours, and general store information."
)
