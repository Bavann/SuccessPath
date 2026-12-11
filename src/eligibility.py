def check_eligibility(scheme, profile):
    rules = scheme.get("eligibility_rules", {})
    reasons = []
    unknown = []

    age = profile.get("age")
    if "min_age" in rules and age < rules["min_age"]:
        reasons.append(f"Age is below the example minimum of {rules['min_age']}.")
    elif "max_age" in rules and age > rules["max_age"]:
        reasons.append(f"Age is above the example maximum of {rules['max_age']}.")
    else:
        reasons.append("Age matches the example rule.")

    allowed_education = rules.get("education_levels")
    if allowed_education:
        if profile.get("education") in allowed_education:
            reasons.append("Education level matches the example rule.")
        else:
            reasons.append("Education level does not match the example rule.")

    income_limit = rules.get("max_annual_income")
    if income_limit is not None:
        if profile.get("annual_income", 0) <= income_limit:
            reasons.append(f"Income is within the example limit of ₹{income_limit:,}.")
        else:
            reasons.append(f"Income is above the example limit of ₹{income_limit:,}.")

    allowed_states = rules.get("states")
    if allowed_states:
        if profile.get("state", "").strip().lower() in [x.lower() for x in allowed_states]:
            reasons.append("State matches the example rule.")
        else:
            reasons.append("State is not included in the example rule.")

    checks = [r for r in reasons if "does not match" in r or "above the example" in r or "below the example" in r or "not included" in r]
    if checks:
        status = "unlikely"
        message = "Based on the demo rules, one or more conditions do not match."
    elif unknown:
        status = "unknown"
        message = "There is not enough information to assess this record."
    else:
        status = "likely"
        message = "Your details match the rules included in this demo record."
    return {"status": status, "message": message, "reasons": reasons}
