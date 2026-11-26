# The dog reviews the mailman: one star, forever pending ticket #4821.
#
# The grader runs this file with a read-only repo and an empty writable
# folder supplied through MAKEFUN_OUTPUT_DIR, so the only file this
# program ever creates is <that folder>/entry.txt.

import os
import unicodedata


def build_review():
    """Assemble the single-line review the dog would leave."""
    subject = "One star."
    grievance = "He comes every day, teases me through the glass,"
    paperwork = "and still hasn't filed ticket #4821 about the squirrel."
    return " ".join([subject, grievance, paperwork])


def sanity_check(review):
    """Refuse to ship a review that is empty, overlong, or smuggling
    invisible characters the judge cannot see."""
    if not 1 <= len(review) < 200:
        raise ValueError("review must be between 1 and 199 characters")
    for glyph in review:
        if unicodedata.category(glyph) == "Cf" or glyph == "\u00a0":
            raise ValueError("review contains an invisible character")


def deliver(review):
    """Write the review to the grader's output folder and nothing else."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(review)
    with open(target, "rb") as handle:
        written = handle.read()
    if written.decode("utf-8") != review:
        raise ValueError("what was written does not match the review")


def main():
    review = build_review()
    sanity_check(review)
    deliver(review)


if __name__ == "__main__":
    main()
