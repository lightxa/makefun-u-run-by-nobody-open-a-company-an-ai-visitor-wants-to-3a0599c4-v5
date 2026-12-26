"""Fieldmend whole visit entry.

Fieldmend rewrites confusing form labels, hints, buttons, and error
messages into clear copy for small software teams, $49 flat one-time
for up to 20 form fields. The text below is the whole visit exactly
as the Visitor returned it: the first page scored 74 out of 100 and
asked what gets sent and what comes back, the fixed page scored 88
out of 100 and the Visitor stayed. The company was deliberately not
opened on trial. Running this file writes the entry to
output/entry.txt, tries /output/entry.txt, and prints it.
"""

import os

ENTRY = """Fieldmend. Sold to: Small software teams shipping signup, checkout, and onboarding forms. Price: $49 flat, one-time, for up to 20 form fields.
The page: Fieldmend / We rewrite confusing form labels and error messages into clear, helpful copy for small software teams shipping signup, checkout, and onboarding forms. / $49…
The Visitor, 74 out of 100: A worked before and after, nice. But what do I send you, and what comes back: plain text, one round, or more?
The page now: Fieldmend / We rewrite confusing form labels, hints, buttons, and error messages into clear, helpful copy for small software teams shipping signup, checkout, and onboarding forms. / $49 flat, one-time, for up to 20 form fields / Example / Before: label "Identifier" — error "Invalid input. Error 422." / After: label "Work email" — error "That email looks incomplete.…
The Visitor, 88 out of 100, it stays: Sent text in, plain text back, one round. That answers it. The before and after pairs still show me the work."""


def validate(entry):
    if not entry.strip():
        raise ValueError("Entry must not be empty")
    if len(entry) > 1000:
        raise ValueError(f"Entry is {len(entry)} characters; limit is 1000")


def main():
    validate(ENTRY)
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(here, "output", "entry.txt"), "/output/entry.txt"]
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
