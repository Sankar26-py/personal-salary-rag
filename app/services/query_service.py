import re

MONTHS = {
    "january": "January",
    "jan": "January",
    "february": "February",
    "feb": "February",
    "march": "March",
    "mar": "March",
    "april": "April",
    "apr": "April",
    "may": "May",
    "june": "June",
    "jun": "June",
    "july": "July",
    "jul": "July",
    "august": "August",
    "aug": "August",
    "september": "September",
    "sep": "September",
    "october": "October",
    "oct": "October",
    "november": "November",
    "nov": "November",
    "december": "December",
    "dec": "December",
}

def extract_query_metadata(question: str):
    question_lower = question.lower()
    month = None
    year = None
    for key, value in MONTHS.items():
        if re.search(rf"\b{key}\b",question_lower):
            month = value
            break

    year_match = re.search(r"\b(20\d{2})\b",question_lower)
    if year_match:
        year = int(year_match.group(1))
        
    return {
        "month": month,
        "year": year
    }