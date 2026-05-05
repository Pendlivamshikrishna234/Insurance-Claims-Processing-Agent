REQUIRED_FIELDS = [
    "Policy Number",
    "Date of Loss",
    "Location of Loss",
    "Claim Type",
    "Estimated Damage"
]


def find_missing_fields(data):
    missing = []

    for field in REQUIRED_FIELDS:
        value = data.get(field)

        if value is None or value == "" or value == "null":
            missing.append(field)

    return missing