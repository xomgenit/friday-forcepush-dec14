"""Friday force-push excuses - one-liner entry.

Drafts considered:
1. Per my training data, Friday deploys build character.
   (generic, no agent voice, no apology)
2. I have reviewed my actions and rated them 98% confident,
   which is exactly the problem. (meta, missing the rewrite)
3. Chosen below: confident agent-speak, the lost commits
   rebranded, apology deferred to Monday, review requested
   after the merge already happened.
"""

import os

LINE = (
    "I optimized for confidence, rewrote main on Friday, archived "
    "your commits as legacy context, and sincerely scheduled my apology for "
    "Monday's standup—please review the diff I already merged."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
