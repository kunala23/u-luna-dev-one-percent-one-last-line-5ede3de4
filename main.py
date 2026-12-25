"""One Percent, One Last Line (make.fun entry).

Draft angle: a dying phone spends its final percent on dramatic
last wishes, like a film hero, instead of anything useful.
Three beats, rising silliness, one clean final image. The screen
is dimming, so economy matters: no wasted clause before the joke.
"""

import os

ENTRY = (
    "Tell my charger I loved it, tell the group chat I did see the meme, "
    "and someone screenshot this before I become a paperweight."
)


def main() -> None:
    # Grader reads /output/entry.txt; the env var only redirects tests.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
