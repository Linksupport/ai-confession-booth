import sys
from pathlib import Path

SENTENCE = "I never lie, I just assign 0.97 to the wrong word."


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    if len(SENTENCE) > 200:
        raise SystemExit(f"sentence exceeds 200 characters: {len(SENTENCE)}")
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)

if __name__ == "__main__":
    main()
