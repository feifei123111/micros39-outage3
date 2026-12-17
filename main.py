"""Three-word production outage alert plus a parenthetical reason.

Drafts considered:
1. "Deploy Broke Prod (it was a Tuesday)" - the brief's own example,
   so using anything near it would be copying the homework.
2. "Cache Ate Config (the change was 'just a comment')" - good, but
   cache jokes need the reader to already fear caches.
3. "Intern Found Prod (the button said do not press)" - funny, yet
   blaming the intern is the oldest alert in the industry.
4. "Friday Deploy Shipped (our rollback plan was optimism)" - every
   engineer alive has lived this exact Friday; instant recognition.
5. "DNS Did It (it is always DNS)" - true, and therefore predictable.
6. "Database Said No (nobody asked it nicely)" - soft landing.

Winner: draft 4. Three words carry the whole incident, and the
parenthetical confesses the real root cause: confidence, not code.
"""

import os

ALERT = "Friday Deploy Shipped (our rollback plan was optimism)"


def _gate(line: str) -> None:
    assert 1 <= len(line) <= 140, f"alert is {len(line)} chars"
    headline, _, reason = line.partition(" (")
    assert len(headline.split()) == 3, "headline must be three words"
    assert reason.endswith(")") and len(reason) > 2


def main() -> None:
    _gate(ALERT)
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")


if __name__ == "__main__":
    main()
