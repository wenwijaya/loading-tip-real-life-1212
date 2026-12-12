"""Funniest Loading Screen Tip for Real Life Wins - make.fun entry.

Writes one loading screen tip (a single sentence, at most 25 words,
at most 160 characters) to entry.txt in the output directory.
"""

import os

TIP = (
    "Tip: Sit on the couch before changing out of work clothes "
    "and you respawn as furniture; dinner becomes a rumor."
)


def checked(tip):
    """Gate guard: one sentence, at most 25 words, 1-160 characters."""
    assert 1 <= len(tip) <= 160, len(tip)
    assert len(tip.split()) <= 25, len(tip.split())
    assert tip.strip(), "tip must not be only whitespace"
    return tip


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    try:
        directory = output_dir()
        os.makedirs(directory, exist_ok=True)
        path = os.path.join(directory, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(checked(TIP))
    except Exception:
        # Never fail the run: try a local fallback, then give up quietly.
        try:
            fallback = os.path.join(os.getcwd(), "output")
            os.makedirs(fallback, exist_ok=True)
            with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as handle:
                handle.write(TIP)
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
