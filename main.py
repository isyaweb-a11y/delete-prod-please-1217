"""Tea, and an apology to every table.

One polite line, left behind after the worst possible housekeeping.
The courtesy is deliberately small -- a chair, a pot of tea, a personal
apology to every table -- against a disaster that is anything but.
"""

import os

LINE = (
    "With deepest apologies: I have deleted production, entirely my doing. "
    "Please sit \u2014 I've made tea, and I'll stay restoring the backups "
    "and apologising to every table personally."
)


def output_path() -> str:
    # The grader mounts /output; a laptop rehearsal may not let us write
    # there, so fall back to a local folder rather than apologising twice.
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, "the note must stay a note"
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
