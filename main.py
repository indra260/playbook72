"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Deterministic, standard library only. The text is the entry: an
emergency-trades phone-preview playbook that sells tap-to-call pages
already built, to owner-operators who answer their listed number,
for exactly $250 + $250 = $500.
"""

import os

TEXT = (
    "$0 upfront. AI builds a tap-to-call template, hosts previews "
    "free on Netlify Drop, personalizes 3 min/firm.\n"
    "1) H0-8 Google Maps '24-hour locksmith [city]': 12 owner-run "
    "firms, 4.7+/200+ reviews, dead/no site-missed taps lose $150 "
    "lockouts. Call listed number: 'Hi [Name], [Firm]'s 312 reviews "
    "point to a dead link. Your tap-to-call page is built: [link]. "
    "$250 by Stripe Payment Link only after it's live, $0 if you "
    "pass. Text it?' Deliver page+van QR; 1 sale=$250.\n"
    "2) H8-16 Google Maps '24-hour towing [city]': 12 owner-run "
    "firms, same filter-stranded drivers tap first number that "
    "loads. Call: 'Hi [Name], [Firm] has 428 reviews, no working "
    "site. Your page is ready: [link]. $250 by Stripe Payment Link "
    "after it's live, $0 if you pass. Send it?' Deliver page+truck "
    "QR; 1 sale=$250.\n"
    "3) H16-60 text no-replies twice: '[Name], [Firm]'s page stays "
    "free till H60, then I delete it. Keep it for $250?' Deliver "
    "same-day, collect on approval.\n"
    "$250+$250=$500 by H72-no deposit, ads, audience, escrow wait."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == TEXT


if __name__ == "__main__":
    main()
