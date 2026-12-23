"""The elevator gives its excuse for stopping between floors."""

import os

EXCUSE = (
    "I stopped between 4 and 5 because the man from 9 keeps holding "
    "my doors for his dog, and today the dog waits like everyone else."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    print(EXCUSE)  # doors stay shut; the dog can wait


if __name__ == "__main__":
    main()
