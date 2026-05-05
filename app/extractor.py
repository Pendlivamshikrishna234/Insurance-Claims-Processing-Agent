import pdfplumber
import re


def extract_text(file_path):
    if file_path.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()


def extract_fields(text):
    data = {}

    # ---------- 1. SIMPLE KEY:VALUE FORMAT (for TXT) ----------
    lines = text.split("\n")

    for line in lines:
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()

    # ---------- 2. FALLBACK REGEX (for PDF ACORD) ----------
    def find(pattern):
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        return match.group(1).strip() if match else None

    if not data.get("Policy Number"):
        data["Policy Number"] = find(r"POLICY NUMBER\s*([A-Z0-9-]+)")

    if not data.get("Policyholder Name"):
        data["Policyholder Name"] = find(r"NAME OF INSURED.*?\n([A-Za-z ]+)")

    if not data.get("Date of Loss"):
        data["Date of Loss"] = find(r"DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})")

    if not data.get("Location of Loss"):
        data["Location of Loss"] = find(r"LOCATION OF LOSS.*?\n(.+)")

    if not data.get("Description of Accident"):
        data["Description of Accident"] = find(r"DESCRIPTION OF ACCIDENT.*?\n(.+)")

    if not data.get("Estimated Damage"):
        data["Estimated Damage"] = find(r"ESTIMATE AMOUNT.*?(\d+)")

    if not data.get("Asset ID"):
        data["Asset ID"] = find(r"V\.I\.N\.\s*([A-Z0-9]+)")

    # ---------- 3. NORMALIZATION ----------
    if "Name of Insured" in data:
        data["Policyholder Name"] = data["Name of Insured"]

    if "Time" in data:
        data["Time of Loss"] = data["Time"]

    if "Location" in data:
        data["Location of Loss"] = data["Location"]

    if "Description" in data:
        data["Description of Accident"] = data["Description"]

    # ---------- 4. DEFAULT VALUES ----------
    data.setdefault("Asset Type", "Vehicle")

    # ---------- 5. CLAIM TYPE INFERENCE ----------
    if "injury" in text.lower():
        data["Claim Type"] = "injury"
    else:
        data["Claim Type"] = "damage"

    # ---------- 6. FINAL CLEAN OUTPUT ----------
    final_data = {
        "Policy Number": data.get("Policy Number"),
        "Policyholder Name": data.get("Policyholder Name"),
        "Date of Loss": data.get("Date of Loss"),
        "Time of Loss": data.get("Time of Loss"),
        "Location of Loss": data.get("Location of Loss"),
        "Description of Accident": data.get("Description of Accident"),
        "Estimated Damage": data.get("Estimated Damage"),
        "Asset Type": data.get("Asset Type"),
        "Asset ID": data.get("Asset ID"),
        "Claim Type": data.get("Claim Type"),
    }

    return final_data