import os
import sys

LINE = "Kindly rescue your meal at the beep — abandoned food gets lonely, memorizes everyone's name, then crashes standup to critique our priorities."


def main():
    ok = False
    # Try grader output path first
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        ok = True
    except Exception:
        pass

    if not ok:
        try:
            with open("./entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            ok = True
        except Exception:
            pass

    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
