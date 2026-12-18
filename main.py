"""Cat's Out-of-Office entry.

The joke is built from three beats a cat in charge would actually
impose on an office: the request is filed under the rug (hidden),
sat on (claimed as territory), and only reviewed after the third
nap (the cat's real schedule). The owner being on vacation and the
cat's promotion to acting manager set the scene in the first half,
so the line lands as an out-of-office reply before it turns feline.

Standard library only; deterministic; no network.
"""

import os

# The scene: whose office, and who is running it now.
SCENE = "Out of office: my owner is on vacation, I am acting manager"
# What happens to your request under the new management.
FATE = (
    "your request has been filed under the rug, sat on, and "
    "scheduled for review after my third nap."
)


class EntryWriter:
    """Owns the output folder and writes the single entry line."""

    def __init__(self, folder="/output", name="entry.txt"):
        self.folder = folder
        self.path = os.path.join(folder, name)

    def write(self, line):
        if not 1 <= len(line) <= 200 or not line.strip():
            raise ValueError("entry must be 1..200 non-blank characters")
        os.makedirs(self.folder, exist_ok=True)
        with open(self.path, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
        os.chmod(self.path, 0o644)
        return self.path


def compose():
    return f"{SCENE}, and {FATE}"


def main():
    EntryWriter().write(compose())


if __name__ == "__main__":
    main()
