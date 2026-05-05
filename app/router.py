def route_claim(data, missing_fields):
    description = str(data.get("Description of Accident", "")).lower()
    claim_type = str(data.get("Claim Type", "")).lower()

    try:
        damage = float(data.get("Estimated Damage", 0))
    except:
        damage = 0

    # Rule 1: Missing fields
    if missing_fields:
        return "Manual Review", "Mandatory fields are missing"

    # Rule 2: Fraud keywords
    if any(word in description for word in ["fraud", "staged", "inconsistent"]):
        return "Investigation", "Fraud-related keywords detected"

    # Rule 3: Injury
    if claim_type == "injury":
        return "Specialist Queue", "Injury claim requires specialist handling"

    # Rule 4: Fast track
    if damage < 25000:
        return "Fast Track", "Low estimated damage"

    return "Normal Processing", "Standard claim processing"