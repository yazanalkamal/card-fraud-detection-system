# owner: agent
"""UserPromptSubmit hook: turn plain words into the right skill.

The user does not remember commands. This hook notices two kinds of messages:
- the whole message is a goodbye ("done", "bye", "stop", ...) -> run the `end` skill
- the message contains "hint" or "stuck"                     -> follow the `hint` skill
Whatever this prints is added to Claude's context. It never blocks a message.
"""

import json
import re
import sys

END_WORDS = {
    "done",
    "bye",
    "stop",
    "end",
    "finish",
    "i'm done",
    "im done",
    "that's it",
    "thats it",
    "end session",
    "good night",
}
HINT = re.compile(r"\b(hint|stuck)\b", re.IGNORECASE)


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    prompt = (event.get("prompt") or "").strip()
    normalized = re.sub(r"[^\w' ]", "", prompt.lower()).strip()

    if normalized in END_WORDS:
        print("The user is ending the session. Run the `end` skill now.")
    elif HINT.search(prompt):
        print("The user asks for help on their own code. Follow the `hint` skill (hint ladder).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
