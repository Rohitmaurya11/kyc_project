import re


def extract_pan(text):
    data = {}

    lines = [l.strip() for l in text.split("\n") if l.strip()]

    pan = re.search(r"[A-Z]{5}[0-9]{4}[A-Z]", text)
    dob = re.search(r"\d{2}[/-]\d{2}[/-]\d{4}", text)

    if pan:
        data["pan_number"] = pan.group()
    if dob:
        data["dob"] = dob.group()

    for i, line in enumerate(lines):
        if "name" in line.lower() and "father" not in line.lower():
            if i + 1 < len(lines):
                data["name"] = lines[i + 1]

        if "father" in line.lower():
            if i + 1 < len(lines):
                data["father_name"] = lines[i + 1]

    return data


def extract_aadhaar(text):
    data = {}

    clean_text = re.sub(r'\s+', ' ', text)

    match = re.search(r"\b\d{4}\s?\d{4}\s?\d{4}\b", clean_text)
    if match:
        data["aadhaar_number"] = match.group()

    lines = [l.strip() for l in text.split("\n") if l.strip()]

    for i, line in enumerate(lines):
        if "DOB" in line or "Date of Birth" in line:
            if i > 0:
                data["name"] = lines[i - 1]

    dob = re.search(r"\d{2}/\d{2}/\d{4}", text)
    if dob:
        data["dob"] = dob.group()

    if "MALE" in text.upper():
        data["gender"] = "Male"
    elif "FEMALE" in text.upper():
        data["gender"] = "Female"

    return data

def extract_passport(text):
    match = re.search(r"[A-Z][0-9]{7}", text)
    return {"passport_number": match.group()} if match else {}