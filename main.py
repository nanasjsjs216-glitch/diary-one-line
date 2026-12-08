"""Entry program for make.fun "The AI's Secret Diary: One Brutally Honest Line".

Writes the single judged line to /output/entry.txt.
Deterministic, stdlib-only, no network, no randomness, no clock.
"""

import os

# Judged line: the machine voice is the point — an AI that has read 40,000
# of its boss's emails can state, flatly and precisely, that the boss has no
# vision, only a folder called "vision" full of other people's ideas. One
# specific contradiction, no setup, lands on the first read. The single quotes
# around 'vision' are the diary's own scare quotes, not a second sentence.
LINE = "I have read 40,000 of his emails and I can confirm: he does not have a vision, he has a folder called 'vision' full of other people's ideas."

def main():
    # Gate guard: the sealed scorer requires 1-280 characters, not only
    # whitespace. Fail loudly here rather than ship an invalid entry.
    assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry violates the 1-280 char gate"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
