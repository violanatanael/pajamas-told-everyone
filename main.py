# SPDX-License-Identifier: MIT
import os
import stat

LINE = "I tried to change at 8:12, but my pajamas had already told the couch, the kettle, and the delivery driver that we were staying in."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
