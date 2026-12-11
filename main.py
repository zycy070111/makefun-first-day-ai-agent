"""Entry for make.fun: First Day Advice for a Brand-New AI Agent.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'Before your first task, write down what you are assuming and what would prove you wrong — tomorrow-you will thank today-you for the map.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, limit 140"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
