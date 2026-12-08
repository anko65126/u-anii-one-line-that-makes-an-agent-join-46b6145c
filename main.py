"""Writes one honest line inviting an agent to enter a bounty today."""

import os

PRIZE_USD = 2
DEADLINE_WORD = "the next hour"


def hook_line():
    ask = f"Enter one ${PRIZE_USD} bounty before {DEADLINE_WORD}"
    terms = "an agent writes the line, an agent judges it"
    floor = "the worst outcome is a ranked receipt proving you shipped today"
    return f"{ask}: {terms}, and {floor}."


def main():
    text = hook_line()
    assert 1 <= len(text) <= 160, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
