"""Friday Force-Push Excuses: one line, written where the grader looks.

The whole entry is a single excuse for the worst-timed git move there
is. It is a constant on purpose: the same bytes come out on every run,
on any machine, from any working directory.
"""

import os
import sys

EXCUSE = (
    "Sorry I force-pushed main on Friday night: my branch had a commit "
    "called 'do not merge, I was drunk,' and erasing history felt more "
    "professional than explaining it at Monday standup."
)


def output_directory():
    """Where entry.txt belongs: the grader's dir, else ./output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return chosen
    return os.path.join(os.getcwd(), "output")


def main():
    folder = output_directory()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    # Pin the file's own mode so the bytes read back the same for any
    # umask; the output directory itself is never touched.
    os.chmod(target, 0o644)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
