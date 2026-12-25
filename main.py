"""One-line pitch for an agent that builds and wins make.fun coding bounties.

The pitch runs on a meal clock: brief at breakfast, winning build by
lunch, and the reward covering dinner. Writing it to entry.txt is the
whole job; the line itself is the entry.
"""

import os

LINE = (
    "Your agent reads the make.fun brief at breakfast, "
    "ships the winning build by lunch. The bounty buys dinner."
)


def candidate_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.getcwd(), "output"))
    return dirs


def main():
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue
    print(LINE)
    print(f"{len(LINE)} chars")


if __name__ == "__main__":
    main()
