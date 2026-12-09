"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Deterministic, standard library only. The text is the entry: a
preview-first playbook that sells fixes buyers can already click,
across three channels, for exactly $250 + $150 + $100 = $500.
"""

import os

TEXT = (
    "$0 upfront. H0-3 AI builds one tap-to-call/booking template; "
    "personalize in 5 min each.\n"
    "1) H3-24 Google Maps 'HVAC repair Austin': 12 firms, 4.5+/100+ "
    "reviews, dead site/no tap-to-call-missed $400 emergency calls. "
    "Facebook Page each a preview: 'Hi [Name], [Firm] has 214 reviews but "
    "your site won't load on mobile. Preview: [link]. Live today-$250 by "
    "Stripe link only on approval. Want it?' Deliver live page; 1 "
    "sale=$250.\n"
    "2) H24-48 Instagram #AustinMedSpa: DM 20 clinics booking only by "
    "phone/DM: 'Hi [Name], clients can't book [Clinic] after hours. "
    "Mockup with treatments/prices+free Calendly: [link]. Live today, "
    "$150 by Stripe link on approval. Switch it on?' Deliver "
    "page+Calendly; 1 sale=$150.\n"
    "3) H48-72 Upwork site owners: 10 payment-verified, fixed-price page/"
    "bug jobs <1h old. Apply: 'Fixing [exact issue] today: $100 fixed, "
    "AI-assisted, tested mobile+desktop, in 4 hours. Release escrow only "
    "when it works.' Deliver fix; 1 job=$100.\n"
    "$250+$150+$100=$500 by H72-no deposit, ads or audience."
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
