# code: agent
"""UserPromptSubmit hook: turn plain words into the right skill.

The user does not remember commands. This hook notices short messages only
(long messages and pasted text are normal requests, never routed):
- the whole message is a goodbye ("done", "bye", "stop", ...) -> `end` skill
- a short message with "hint" or "stuck"                     -> the ladder of the current activity
Whatever this prints is added to Claude's context. It never blocks a message.
"""

import json
import re
import sys

MAX_ROUTED_LEN = 80  # longer messages are real requests, not signals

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
    if len(prompt) > MAX_ROUTED_LEN:
        return 0
    normalized = re.sub(r"[^\w' ]", "", prompt.lower()).strip()

    if normalized in END_WORDS:
        print("The user is ending the session. Run the `end` skill now.")
    elif HINT.search(prompt):
        print(
            "The user asks for a hint. Use the ladder of the current activity: "
            "`review` (quiz on a file) or `debug` (a real error) or `drill` (bug hunt)."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
