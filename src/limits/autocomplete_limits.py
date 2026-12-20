"""Autocomplete allowance. Fix for SCRUM-10: count usage per person, not per company."""

DAILY_LIMIT_PER_PERSON = 2000

def usage_key(user_id: str, company_id: str) -> str:
    # Before: f"{company_id}" (every person in a company shared one allowance)
    return f"{company_id}:{user_id}"

def is_over_limit(used_today: int) -> bool:
    return used_today >= DAILY_LIMIT_PER_PERSON
