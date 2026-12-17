
def check_compliance(text):
    """
    Check a document against basic compliance requirements.
    """

    rules = {
        "Privacy Policy": ["privacy", "personal data"],
        "Data Security": ["security", "encryption"],
        "Access Control": ["access control", "authorization"],
        "Data Retention": ["data retention", "retention period"],
        "Audit Records": ["audit", "record keeping"]
    }

    results = []

    text_lower = text.lower()

    for rule, keywords in rules.items():
        found = any(
            keyword in text_lower
            for keyword in keywords
        )

        results.append({
            "requirement": rule,
            "status": "Mentioned" if found else "Not Found",
            "compliant": found
        })

    return results
