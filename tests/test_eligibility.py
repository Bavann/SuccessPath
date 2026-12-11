from src.eligibility import check_eligibility

def test_demo_eligibility_passes():
    scheme = {
        "eligibility_rules": {
            "min_age": 16,
            "max_age": 30,
            "education_levels": ["undergraduate"],
            "max_annual_income": 250000,
            "states": ["Tamil Nadu"]
        }
    }
    profile = {
        "age": 20,
        "education": "undergraduate",
        "annual_income": 150000,
        "state": "Tamil Nadu"
    }
    result = check_eligibility(scheme, profile)
    assert result["status"] == "likely"

def test_demo_eligibility_fails_income():
    scheme = {"eligibility_rules": {"max_annual_income": 100000}}
    profile = {"age": 20, "education": "other", "annual_income": 200000, "state": "Tamil Nadu"}
    result = check_eligibility(scheme, profile)
    assert result["status"] == "unlikely"
