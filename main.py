"""An elevator explains, in first person, why it stopped."""

import os

LINE = (
    "I stopped between floors because floor 3 keeps pressing me like "
    "a snooze button, and even I need one minute where nobody expects "
    "anything."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # doors remain closed out of principle


if __name__ == "__main__":
    main()
