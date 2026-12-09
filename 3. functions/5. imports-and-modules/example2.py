from datetime import date, timedelta

ordered = date(2026, 12, 9)
expected = ordered + timedelta(days=5)

print(expected) # 2026-12-14 
print(date(2026, 12, 15) > expected) # True
print(date(2026, 12, 12) > expected) # False