#!/usr/bin/env python3
"""PreToolUse guard: keep answer keys in keys/ away from the tutor's main conversation.

Claude Code sends the hook a JSON object on stdin. In a subagent it carries
`agent_type` (the subagent's name); in the main conversation it does not.
A call that reaches keys/ from anyone not in ALLOWED_AGENTS exits 2 with a
message on stderr, which blocks it; everything else exits 0.
Input it cannot read is blocked on purpose rather than let through.
"""

import json
import re
import sys

# Subagents allowed to read keys/: only the grader, which grades every
# submission. The quiz reviewer reads only the draft key in drafts/, so it
# needs no entry.
ALLOWED_AGENTS = {"grader"}

# "keys" as a whole path segment: keys/, ./keys/x, /abs/keys/x, keys\x, or a
# bare "keys" argument such as `ls keys` or Grep path "keys".
KEYS_SEGMENT = re.compile(r"(?:^|[\s/\\'\"=:(*{,;|&<>])keys(?:$|[\s/\\'\"*?{,;|&<>)])", re.IGNORECASE)

MESSAGE = (
    "Blocked by the tutor's keys guard: answer keys in keys/ are only for the "
    "grader subagent. Do not read or search keys/. Coach the learner's own "
    "reasoning instead, or hand grading to the grader subagent."
)


# Which fields of each tool's input name a place on disk. A Grep `pattern` is
# the text searched for, not a place, so a search for the word "keys" in the
# lessons is not blocked. Unknown tools are checked on every string field.
PATH_FIELDS = {
    "Read": ("file_path",),
    "Glob": ("pattern", "path"),
    "Grep": ("path", "glob"),
    "Bash": ("command",),
    "PowerShell": ("command",),
}


def strings_in(value):
    """Every string inside the tool input, however deeply nested."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings_in(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings_in(v)


def touches_keys(tool_name, tool_input):
    if not isinstance(tool_input, dict):
        return any(KEYS_SEGMENT.search(t) for t in strings_in(tool_input))
    fields = PATH_FIELDS.get(tool_name)
    if fields is None:
        texts = strings_in(tool_input)
    else:
        texts = (tool_input[f] for f in fields if isinstance(tool_input.get(f), str))
    return any(KEYS_SEGMENT.search(t) for t in texts)


def block(message):
    print(message, file=sys.stderr)
    sys.exit(2)


def main():
    try:
        data = json.loads(sys.stdin.read() or "{}")
        if not isinstance(data, dict):
            raise ValueError("hook input is not a JSON object")
    except Exception as exc:  # unreadable input: decide on purpose, do not crash
        block(f"Keys guard could not read its input ({exc}); blocking to be safe.")

    agent = data.get("agent_type")
    if agent in ALLOWED_AGENTS:
        sys.exit(0)

    if touches_keys(data.get("tool_name", ""), data.get("tool_input", {})):
        block(MESSAGE)

    sys.exit(0)


if __name__ == "__main__":
    main()
