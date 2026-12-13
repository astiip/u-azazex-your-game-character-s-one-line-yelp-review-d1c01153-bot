# Every final boss rehearses the speech. Nobody rehearses being
# interrupted by a hero who spent the whole weekend bullying slimes.
# This review comes from the boss, who waited a century for an
# audience and got about four seconds of one.
# Two stars, because the farming at least showed commitment.
# One star would have been kinder to the slimes.
import os

LINE = (
    "★★☆☆☆ He farmed slimes for 40 hours, then one-shot me "
    "mid-monologue. I rehearsed that speech for a century."
)


def main() -> None:
    # The harness reads the judged text from /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
