"""A worn-out wallet files its one-star review of its owner."""

import os
from pathlib import Path


class WalletReview:
    """The reviewer is leather, exhausted, and keeping receipts."""

    stars = "★☆☆☆☆"
    verdict = "One star:"
    grievances = (
        "he irons my last bill flat for the vending machine",
        "whispers 'last time' to the receipt",
        "and stuffs me with loyalty cards",
    )
    signoff = "I'm a wallet, not a cardboard orphanage for coupons."

    def render(self):
        body = ", ".join(self.grievances)
        return _seal(f"{self.stars} {self.verdict} {body} — {self.signoff}")


def _seal(review):
    """One line, no trailing newline: the wallet has said enough."""
    return " ".join(review.split())


def main():
    # The grader collects entry.txt from MAKEFUN_OUTPUT_DIR (default /output).
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WalletReview().render(), encoding="utf-8")


if __name__ == "__main__":
    main()
