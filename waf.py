from rules import RULES

def inspect_request(payload):
    alerts = []

    for attack, patterns in RULES.items():
        for p in patterns:
            if p.lower() in payload.lower():
                alerts.append(attack)
                break

    decision = "BLOCK" if alerts else "ALLOW"
    return decision, alerts
