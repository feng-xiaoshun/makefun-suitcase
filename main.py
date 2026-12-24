# One line from a suitcase after the trip, for make.fun.
# Writes one line, 1-160 chars, to /output/entry.txt.
# The suitcase speaks in a deadpan, tired voice: overpacked,
# dragged over airport floors, left unopened by the door
# for a week, carrying a snow globe it never asked for.
import os

TEXT = "You packed me till I burst, dragged me over three airport floors, and left me by the door for a week with a snow globe I never asked for."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
