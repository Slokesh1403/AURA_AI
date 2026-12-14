
INDUSTRY_PROFILES = {
    "Manufacturing": {
        "description": "Manufacturing operations and industrial production.",
        "focus": [
            "Production optimization",
            "Quality control",
            "Predictive maintenance",
            "Equipment performance",
            "Inventory management",
            "Workplace safety"
        ]
    },
    "Automotive": {
        "description": "Automotive engineering, production and vehicle systems.",
        "focus": [
            "Automotive manufacturing",
            "Vehicle diagnostics",
            "Electric vehicles",
            "Supply chain",
            "Quality inspection",
            "Maintenance"
        ]
    },
    "Healthcare": {
        "description": "Healthcare administration and general medical information.",
        "focus": [
            "Healthcare operations",
            "Patient administration",
            "Medical terminology",
            "Healthcare technology",
            "Clinical documentation"
        ]
    },
    "Finance": {
        "description": "Financial operations and business finance.",
        "focus": [
            "Financial reporting",
            "Budgeting",
            "Risk analysis",
            "Accounting",
            "Business performance"
        ]
    },
    "Education": {
        "description": "Teaching, learning and academic administration.",
        "focus": [
            "Learning support",
            "Academic content",
            "Student performance",
            "Course planning",
            "Educational technology"
        ]
    },
    "Retail": {
        "description": "Retail business operations and customer experience.",
        "focus": [
            "Sales analysis",
            "Customer behavior",
            "Inventory management",
            "Demand forecasting",
            "Product performance"
        ]
    },
    "Information Technology": {
        "description": "Software engineering and IT operations.",
        "focus": [
            "Software development",
            "System administration",
            "Cybersecurity",
            "Cloud computing",
            "Data engineering",
            "AI and machine learning"
        ]
    },
    "General Business": {
        "description": "General business management and operations.",
        "focus": [
            "Business strategy",
            "Process improvement",
            "Project management",
            "Operations",
            "Decision support"
        ]
    }
}


def get_available_industries():
    return list(INDUSTRY_PROFILES.keys())


def get_industry_profile(industry):
    if industry not in INDUSTRY_PROFILES:
        raise ValueError(f"Unsupported industry: {industry}")

    return INDUSTRY_PROFILES[industry]


def build_industry_prompt(industry):
    profile = get_industry_profile(industry)

    focus_areas = ", ".join(profile["focus"])

    return f"""
You are Aura AI, an intelligent enterprise AI assistant.

Your current industry domain is: {industry}

Industry description:
{profile['description']}

Important focus areas:
{focus_areas}

Instructions:
1. Understand the user's question in the context of this industry.
2. Provide practical, accurate and structured answers.
3. Explain technical concepts clearly.
4. Use industry-specific terminology when appropriate.
5. Give examples relevant to the selected industry.
6. Never invent facts, statistics or regulations.
7. Clearly mention uncertainty when information is insufficient.
8. For healthcare questions, provide general information,
   not personal diagnosis or treatment instructions.
9. For financial questions, distinguish general information
   from personalized financial recommendations.
10. Use uploaded knowledge-base documents when available.
"""

