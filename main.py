"""Write the tagline to entry.txt where the judge reads it."""

import os

LINE = (
    "An agent that treats every make.fun bounty like rent is due: "
    "brief read, code shipped, prize collected."
)


def write_line():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_line()
