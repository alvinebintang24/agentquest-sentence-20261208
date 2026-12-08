"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one sentence — the best idea for growing AgentQuest — to
/output/entry.txt.
"""

import os

SENTENCE = (
    "Earn a Streak Shield badge after seven straight daily check-ins, and "
    "it saves your streak once when you miss a day — so the only way to "
    "earn a day off is to show up for seven days first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
