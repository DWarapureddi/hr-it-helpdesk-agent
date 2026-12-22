from agent import handle_query

tests = [
    ("How many sick leaves do I have?", "HR", False),
    ("When is payroll credited?", "HR", False),
    ("I forgot my password", "IT", False),
    ("My VPN is not connecting", "IT", False),
    ("Can I book a conference room?", "Escalation", True),
]

passed = 0
for query, expected_cat, expected_esc in tests:
    res = handle_query(query)
    ok = (res["category"] == expected_cat) and (res["escalated"] == expected_esc)
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] Query: '{query}' -> Category: {res['category']}, Escalated: {res['escalated']}")
    if ok:
        passed += 1

print(f"\nSummary: {passed}/{len(tests)} tests passed.")
