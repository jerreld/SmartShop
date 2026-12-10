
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
    },

    "orders": {
        "keywords": [
            "order status",
            "track",
            "tracking",
            "tracking number",
            "package",
            "cancel",
            "my order",
            "place an order"
        ],

        "patterns": [
            r"\bwhere\b.*\b(?:order|package)\b",
            r"\btrack(?:ing|ed)?\b",
            r"\border\s+status\b",
            r"\bcancel(?:l?ing|l?ed)?\b.*\border\b",
            r"\b(?:place|make)\b.*\border\b",
            r"\bhasn'?t\s+(?:arrived|come)\b",
            r"\b(?:change|update)\b.*\border\b"
        ],

        "response": (
            "You can check your order status anytime by "
            "logging into your account and selecting "
            "'My Orders.' A tracking number is emailed "
            "once your order ships. Orders can be changed "
            "or canceled within 1 hour of being placed."
        )
    },

    "products": {
        "keywords": [
            "product",
            "products",
            "in stock",
            "out of stock",
            "restock",
            "size",
            "sizes",
            "sell"
        ],

        "patterns": [
            r"\bproducts?\b",
            r"\b(?:in|out\s+of)\s+stock\b",
            r"\brestock(?:ed|ing)?\b",
            r"\bsizes?\b",
            r"\bdo\s+you\s+(?:sell|have|carry)\b",
            r"\bavailab(?:le|ility)\b"
        ],

        "response": (
            "We carry clothing, accessories, electronics, "
            "and home goods. Each product page shows "
            "current stock, sizes, and colors. If an item "
            "is out of stock, click 'Notify Me' to get an "
            "email when it's back."
        )
    },

    "store_hours": {
        "keywords": [
            "hours",
            "store hours",
            "open",
            "close",
            "closed",
            "holiday hours"
        ],

        "patterns": [
            r"\bhours?\b",
            r"\bopen(?:s|ing)?\b",
            r"\bclos(?:e|es|ed|ing)\b",
            r"\bwhat\s+time\b",
            r"\bweekends?\b"
        ],

        "response": (
            "Our customer service team is available "
            "Monday-Friday 9 AM-8 PM and Saturday-Sunday "
            "10 AM-6 PM (Pacific Time). Our online store "
            "is open 24/7."
        )
    },

    "store_info": {
        "keywords": [
            "contact",
            "phone",
            "email",
            "address",
            "location",
            "customer service",
            "about"
        ],

        "patterns": [
            r"\bcontact\b",
            r"\b(?:phone|call)\b",
            r"\be-?mail\b",
            r"\baddress\b",
            r"\blocat(?:ed|ion)\b",
            r"\bcustomer\s+service\b",
            r"\b(?:talk|speak)\b.*\b(?:person|human|someone|agent)\b",
            r"\babout\b.*\b(?:store|smartshop|company)\b"
        ],

        "response": (
            "SmartShop is an online store offering quality "
            "products at great prices. You can reach us at "
            "support@smartshop.com or (555) 123-4567."
        )
    }

}

FALLBACK_RESPONSE = (
    "I'm sorry, I didn't understand your question. "
    "I can help with shipping, returns, orders, products, "
    "store hours, and general store information."
)
