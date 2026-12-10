import re
from collections import Counter

from app.schema.cache import CheckResult

NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")
CAP_RE = re.compile(r"\b[A-Z][A-Za-z0-9]*\b")
NEG_RE = re.compile(
    r"\b(?:not|no|never|without|except|cannot|neither|nor|none)\b|n't\b", re.I
)
WORD_RE = re.compile(r"[a-z']+")

STOP_CAPS = {
    "what", "how", "is", "are", "can", "do", "does", "did", "why", "when",
    "where", "who", "which", "the", "a", "an", "i", "my", "please", "tell",
    "give", "show", "explain", "summarize", "should", "will", "would", "could",
}

# canonical side for comparison/direction words (extend as you find misses)
QUALIFIERS = {
    "over": "gt", "above": "gt", "more": "gt", "greater": "gt",
    "exceeding": "gt", "higher": "gt", "after": "gt", "minimum": "gt",
    "under": "lt", "below": "lt", "less": "lt", "fewer": "lt",
    "lower": "lt", "before": "lt", "maximum": "lt",
    "increase": "up", "decrease": "down",
    "enable": "on", "disable": "off",
}


def extract_numbers(text: str) -> list[str]:
    out = []
    for m in NUM_RE.findall(text):
        try:
            out.append(str(float(m.replace(",", ""))).rstrip("0").rstrip("."))
        except ValueError:
            continue
    return sorted(out)


def extract_entities(text: str) -> list[str]:
    return sorted(
        w.lower() for w in CAP_RE.findall(text) if w.lower() not in STOP_CAPS
    )


def count_negations(text: str) -> int:
    return len(NEG_RE.findall(text))


def extract_qualifiers(text: str) -> list[str]:
    return sorted({QUALIFIERS[w] for w in WORD_RE.findall(text.lower()) if w in QUALIFIERS})


def numbers_match(a: str, b: str) -> bool:
    return extract_numbers(a) == extract_numbers(b)

def qualifiers_match(a: str, b: str) -> bool:
    return extract_qualifiers(a) == extract_qualifiers(b)

def entities_match(a: str, b: str) -> bool:
    return extract_entities(a) == extract_entities(b)

def negation_match(a: str, b: str) -> bool:
    return count_negations(a) == count_negations(b)


 
CHECKS = [
    ("numbers", numbers_match),
    ("qualifiers", qualifiers_match),
    ("entities", entities_match),
    ("negation", negation_match),
]


def run_checks(new: str, cached: str, enabled: set[str] | None = None) -> CheckResult:
    for name, fn in CHECKS:
        if enabled is not None and name not in enabled:
            continue
        if not fn(new, cached):
            return CheckResult(passed=False, failed_check=name) # type: ignore
    return CheckResult(passed=True)