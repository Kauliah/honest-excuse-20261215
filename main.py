#!/usr/bin/env python3
"""The Honest Excuse: write one excuse line to /output/entry.txt.

Drafted angles considered before choosing:
1. Estimate: said two days to end the meeting, work took the two weeks
   that felt too honest to say out loud.
2. Meetings: spent the week in meetings about the deadline, and the
   actual work was the only thing never invited.
3. Perfectionism: finished Tuesday, then polished it worse for days.
4. Panic: started exactly when panic outweighed the plan.
5. Status-update confession: "almost done" covered for not starting
   because the task was scary -- chosen, it is specific, small,
   slightly too honest to be safe, and ends on the twist.
"""

import os

LINE = (
    "Sorry it's late: I said 'almost done' all week because "
    "'I haven't started and it scares me' isn't really a status update."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_line(line):
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 280:
        raise ValueError("entry line exceeds 280 characters")
    line.encode("utf-8")
    return line


def write_entry(path=OUTPUT_PATH, line=LINE):
    validate_line(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise IOError("entry file did not read back as written")
    validate_line(written.rstrip("\n"))
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
