"""Print a three-word production outage alert with a parenthetical reason.

The joke: the outage is bad, but discovering the backups were only
decorative -- and the restore button lied about it -- is the real alert.
"""

ALERT = "Backups Were Decorative (restore button lied)"


def check(alert: str) -> str:
    """Guard the brief: one line, <=140 chars, three words, then a reason."""
    if "\n" in alert or alert != alert.strip() or len(alert) > 140:
        raise ValueError("alert must be a single line of at most 140 characters")
    headline, sep, reason = alert.partition(" (")
    if not sep or not reason.endswith(")") or not reason[:-1].strip():
        raise ValueError("alert needs a brief parenthetical reason")
    if len(headline.split()) != 3:
        raise ValueError("headline must be exactly three words")
    return alert


def main() -> None:
    print(check(ALERT))


if __name__ == "__main__":
    main()
