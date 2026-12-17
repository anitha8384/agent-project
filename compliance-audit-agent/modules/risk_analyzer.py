
def analyze_risks(compliance_results):

    risks = []

    for item in compliance_results:

        if not item["compliant"]:
            risks.append({
                "area": item["requirement"],
                "risk_level": "High",
                "description": (
                    f"{item['requirement']} requirement "
                    "was not found in the document."
                )
            })

        else:
            risks.append({
                "area": item["requirement"],
                "risk_level": "Low",
                "description": (
                    f"{item['requirement']} was mentioned "
                    "in the document."
                )
            })

    return risks
