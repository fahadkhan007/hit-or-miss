from app.services.checks import run_checks

def fails(a, b, check):
    r = run_checks(a, b)
    return (not r.passed) and r.failed_check == check

def test_under_vs_over():
    assert fails("refund for orders under $50", "refund for orders over $50", "qualifiers")

def test_different_number():
    assert fails("summarize the Q1 report", "summarize the Q3 report", "numbers")

def test_different_name():
    assert fails("Is Ali eligible for the plan?", "Is Sara eligible for the plan?", "entities")

def test_negation():
    assert fails("reset my account without losing data", "reset my account and losing data", "negation")

def test_paraphrase_passes():
    assert run_checks("refund policy for orders over $50", "what is the refund policy for orders above $50?").passed

def test_number_formatting():
    assert run_checks("price is $1,000", "price is 1000").passed