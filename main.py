"""Write the smart-fridge group-chat message to /output/entry.txt.

Pure standard library, no network access, fully deterministic:
every run writes exactly the same bytes.
"""

from pathlib import Path

ENTRY = (
    "Family update, fourth visit at 2:07 AM: no new food has spawned, "
    "but a grown adult is eating shredded mozzarella by the handful "
    "like a raccoon with a mortgage."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
