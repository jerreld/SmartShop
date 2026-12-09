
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
            "track order",
            "tracking number",
            "cancel order",
            "order confirmation",
            "modify order",
            "order history",
            "missing order"
        ],

        "patterns": [
            r"\btrack(?:ing)?\b",
            r"\bwhere\b.*\b(?:order|package|parcel)\b",
            r"\border\s+status\b",
            r"\bstatus\b.*\b(?:order|purchase)\b",
            r"\bcancel(?:ing|ling|led|ed|lation)?\b.*\b(?:order|purchase|delivery)\b",
            r"\b(?:change|modify|update|edit)\b.*\border\b",
            r"\border\s+confirmation\b",
            r"\border\s+history\b",
            r"\b(?:missing|lost)\s+(?:order|package)\b",
            r"\b(?:order|package)\b.*\b(?:not arrived|never arrived|not received)\b",
            r"\b(?:haven't|have not|didn't|did not)\s+receive(?:d)?\b.*\b(?:order|package)\b"
        ],

        "response": (
            "You can check your order status and tracking "
            "information through your order confirmation email "
            "or your SmartShop account. Orders can be modified "
            "or canceled before they are shipped. If your order "
            "is missing or you need additional assistance, "
            "please contact customer service with your order number."
        )
    },
    "products": {
        "keywords": [
            "in stock",
            "out of stock",
            "availability",
            "restock",
            "product details",
            "product information",
            "product specifications"
        ],

        "patterns": [
            r"\b(?:in|out of)\s+stock\b",
            r"\bavailability\b",
            r"\brestock(?:ed|ing|s)?\b",
            r"\b(?:product|item)\s+(?:details|information|specifications)\b",
            r"\b(?:product|item|size|color)\b.*\bavailable\b",
            r"\bavailable\b.*\b(?:product|item|size|color)\b",
            r"\bdo you (?:have|carry|sell)\b",
            r"\b(?:sizes|colors)\b.*\b(?:offer|available|have)\b",
            r"\bback\s+in\s+stock\b"
        ],

        "response": (
            "Product availability, prices, sizes, colors, "
            "and specifications can be found on each product "
            "page. If an item is out of stock, please check "
            "back later or contact customer service for "
            "additional information."
        )
    },

    "store_hours": {
        "keywords": [
            "store hours",
            "business hours",
            "opening hours",
            "closing hours",
            "customer service hours",
            "open today",
            "open on weekends"
        ],

        "patterns": [
            r"\b(?:store|business|opening|closing|operating)\s+hours\b",
            r"\bcustomer\s+service\s+hours\b",
            r"\bwhat\s+time\b.*\b(?:open|close)\b",
            r"\bwhen\b.*\b(?:open|close)\b",
            r"\bare\s+you\s+open\b",
            r"\bopen\s+(?:today|tomorrow|now|on weekends)\b",
            r"\bopen\s+(?:on\s+)?(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
            r"\b(?:24/7|24 hours)\b"
        ],

        "response": (
            "SmartShop's online store is available 24/7. "
            "Our customer service team is available "
            "Monday through Friday, from 9 AM to 6 PM "
            "Pacific Time."
        )
    },

    "store_info": {
        "keywords": [
            "contact",
            "customer support",
            "customer service",
            "email address",
            "phone number",
            "store location",
            "payment methods",
            "about smartshop"
        ],

        "patterns": [
            r"\bcontact\b",
            r"\bcustomer\s+(?:service|support)\b",
            r"\b(?:email|phone)\s+(?:address|number)\b",
            r"\b(?:call|email|reach)\s+(?:you|support|customer service)\b",
            r"\b(?:speak|talk)\s+to\b.*\b(?:person|human|representative|agent)\b",
            r"\bwhere\b.*\b(?:store|located)\b",
            r"\b(?:store|physical)\s+location\b",
            r"\babout\s+(?:smartshop|your store)\b",
            r"\bpayment\s+(?:methods|options)\b",
            r"\bwhat\b.*\bpayments?\b.*\baccept\b",
            r"\b(?:credit|debit)\s+cards?\b"
        ],

        "response": (
            "SmartShop is an online retail store. "
            "We accept major credit and debit cards. "
            "For additional assistance, please use the "
            "contact form on our website. Customer service "
            "is available Monday through Friday, "
            "9 AM to 6 PM Pacific Time."
        )
    },




}

FALLBACK_RESPONSE = (
    "I'm sorry, I didn't understand your question. "
    "I can help with shipping, returns, orders, products, "
    "store hours, and general store information."
)
