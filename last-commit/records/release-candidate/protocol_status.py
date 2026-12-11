"""Check each numbered protocol against the evidence represented in its card."""
import re

# Index phrase, distinctive card wording, level of evidence.
EXPECTED = {
    1: ("Routing pilot", "thirty-task routing replay", "pilot"),
    2: ("Twelve-order pilot", "Twelve-order pilot", "pilot"),
    3: ("Three-layout pilot", "three-layout worker comparison", "pilot"),
    4: ("Training fixtures", "Training open", "fixture"),
    5: ("Client and restore pilot", "Client and restore pilot", "pilot"),
    6: ("Analysis fixtures", "Physical study open", "fixture"),
    7: ("Four-arm pilot", "Four-arm first-artifact pilot", "pilot"),
    8: ("Matched-byte pilot", "corrected matched-byte", "pilot"),
    9: ("Withdrawal and rebuild pilot", "W-17 service replays", "pilot"),
    10: ("Simulated queue pilot", "Simulated queue replay", "pilot"),
}


def verify(appendix):
    index, cards = appendix.split("## Protocol Cards", 1)
    rows = re.findall(r"^\| E-(\d+) \|.*?\| ([^|]+) \|$", index, re.M)
    sections = re.split(r"^### C\.(\d+) E-\d+:[^\n]*\n", cards, flags=re.M)
    numbers = list(EXPECTED)
    if [int(n) for n, _ in rows] != numbers or list(map(int, sections[1::2])) != numbers:
        raise ValueError("Appendix C needs ten ordered index entries and protocol cards")
    pilots = []
    for (number, status), section in zip(rows, sections[2::2]):
        number = int(number)
        expected, detail, level = EXPECTED[number]
        results = re.findall(r"^\| Result \| (.+?) \[EXPERIMENT NOT RUN\] \|$", section, re.M)
        if (status != expected or len(results) != 1 or detail not in results[0]
                or "open" not in results[0].lower()):
            raise ValueError(f"E-{number} index or open protocol card disagrees with its evidence")
        if level == "pilot":
            pilots.append(number)
    return pilots
