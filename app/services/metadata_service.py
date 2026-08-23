import re

MONTHS = {
    "jan": "January",
    "january": "January",
    "feb": "February",
    "february": "February",
    "mar": "March",
    "march": "March",
    "apr": "April",
    "april": "April",
    "may": "May",
    "jun": "June",
    "june": "June",
    "jul": "July",
    "july": "July",
    "aug": "August",
    "august": "August",
    "sep": "September",
    "september": "September",
    "oct": "October",
    "october": "October",
    "nov": "November",
    "november": "November",
    "dec": "December",
    "december": "December",
}

def extract_salary_metadata(filename: str, text: str):

    combined_text = f"{filename} {text}".lower()
    month = None
    year = None
    for key, value in MONTHS.items():
        if re.search(rf"\b{key}\b", combined_text):
            month = value
            break
    year_match = re.search(r"\b(20\d{2})\b",combined_text)
    if year_match:
        year = (int(year_match.group(1)) if year_match else None)

    return {
        "month": month,
        "year": year
    }