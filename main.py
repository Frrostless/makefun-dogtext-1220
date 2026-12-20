"""The Funniest Text Your Dog Would Send You - entry program.

Writes one text message of at most 160 characters, sent by a dog to
its owner, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and
prints it. The line was picked from an 18-candidate pool across five
premise clusters (cover-up already executed, misread institution,
named second actor, negotiation with a deadline, informant with a
price); five finalists are committed as successive revisions,
champion last. This revision: 4 of 5, remote-for-chicken-skin trade.
"""

import os

LINE = "I will trade you: the remote, unchewed (mostly), for the chicken skin in the trash. you have 10 minutes before I accept my own offer."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
