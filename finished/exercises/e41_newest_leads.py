# Exercise 41 of 60: newest_leads
# One lead per email (small letters, no spaces), the newest created_at stays. Leads without email are left out. Keep the order in which the emails first came.
# Example: newest_leads([{'email': ' Asha@X.in ', 'created_at': '2026-01-01T10:00:00+05:30'}, {'email': 'asha@x.in', 'created_at': '2026-01-01T06:00:00+00:00'}, {'email': None, 'created_at': '2026-01-01T06:00:00+00:00'}]) gives [{'email': 'asha@x.in', 'created_at': '2026-01-01T06:00:00+00:00'}]
# Stuck for twenty minutes? python3 try_it.py hint 41


def newest_leads(leads):
    from datetime import datetime
    best = {}
    for x in leads:
        mail = (x.get("email") or "").strip().lower()
        if not mail:
            continue
        when = datetime.fromisoformat(x["created_at"])
        if mail not in best or when > best[mail][0]:
            best[mail] = (when, {**x, "email": mail})
    return [x for _, x in best.values()]
