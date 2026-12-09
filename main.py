"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Self-contained: no network, no secrets, no reading code from elsewhere.
Reads OUTPUT_DIR (default "/output"), creates it if needed, writes entry.txt.
"""

import os

PLAYBOOK = """72-HOUR $0 TO $500 PLAYBOOK: SAME-DAY FIX SPRINT
Goal: 10 x $50 fixes = $500 by hour 72. No capital, no audience, just you and an AI coding assistant.
1. Hours 0-6: Google Maps search "plumber, dentist, salon near [city]". Open 60 sites on your phone, 60 seconds each. Note ones that load slow, break on mobile, or lack click-to-call.
2. Hours 6-12: WhatsApp + email every owner: "Hi, I'm [name]. Your site takes 9 seconds to load on phones and your call button is broken. I fix both today for $50, done by tonight or free. Shall I start?" Send to all 60.
3. Hours 12-24: Build the first fix with your AI assistant: speed, mobile layout, working contact form, click-to-call. Send a Stripe or PayPal link BEFORE handing over files.
4. Hours 24-72: Repeat one fix per 6-hour block. No reply in 24 hours? Follow up: "Fixing one more site today - shall I take yours?" Paid? Send files, ask for a Google review.
Math: 60 outreaches -> about 20 replies -> 10 pay $50 = $500 in 72 hours."""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
