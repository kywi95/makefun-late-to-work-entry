"""Entry for One Line: The Funniest Excuse for Being Late to Work on make.fun."""
import os

# Guard: keep the entry within the bounty brief limits.
ENTRY = "My alarm clock filed for divorce, kept the snooze button in the settlement, and left me to negotiate directly with the sunrise."

def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
