"""One funny sentence: the backup plan for when the Wi-Fi dies.

Bare run prints the sentence; under the grader it also lands in
/output/entry.txt, the artifact the judge reads.
"""

import os

ENTRY = (
    "When the Wi-Fi dies, I knock on my neighbor's door holding an "
    "Ethernet cable, wearing the face of a man about to propose marriage."
)


def emit() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    emit()
