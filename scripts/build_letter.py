#!/usr/bin/env python3
"""Build a one-page cover-letter PDF.

Usage: build_letter.py <letter.json> <output.pdf>

letter.json:
{
  "date": "17 December 2026",
  "salutation": "Dear Hiring Team,",
  "paragraphs": ["...", "..."],
  "closing": "Best regards,"            # optional
}

Name and contact lines come from the profile's config.json
(~/Documents/Careers/.careers/config.json, or $CAREERS_HOME/.careers/config.json).
"name" or "contact_lines" in letter.json override them for one letter.

Layout: A4, Helvetica 11 pt, 61 pt margins, 15.5 pt leading.
Exits non-zero if the letter does not fit on one page.
"""
import json
import os
import sys
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

W, H = A4
LM = 61.0
TEXT_W = W - 2 * LM
FS, LEAD, PARA_GAP = 11, 15.5, 12
BOTTOM = 61.0


def load_config():
    home = Path(os.environ.get("CAREERS_HOME", Path.home() / "Documents" / "Careers"))
    path = home / ".careers" / "config.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError:
        sys.exit(f"No profile found at {path}. Run the careers onboarding first.")


def wrap(text, font, size, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if stringWidth(trial, font, size) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    cfg = load_config()
    closing = data.get("closing", "Best regards,")
    name = data.get("name") or cfg.get("name")
    contact = data.get("contact_lines") or cfg.get("contact_lines", [])
    if not name:
        sys.exit("No name in config.json or letter.json.")

    c = canvas.Canvas(out, pagesize=A4)
    c.setTitle(f"{name} - Cover Letter")
    c.setAuthor(name)

    c.setFont("Helvetica-Bold", 16.5)
    c.drawString(LM, H - 73.5, name)
    c.setFont("Helvetica", 9.5)
    y = H - 94.5
    for line in contact[:2]:
        c.drawString(LM, y, line)
        y -= 16

    y = H - 148
    c.setFont("Helvetica", FS)
    c.drawString(LM, y, data["date"])
    y -= 27.5
    c.drawString(LM, y, data["salutation"])
    y -= LEAD + PARA_GAP

    for para in data["paragraphs"]:
        for line in wrap(para, "Helvetica", FS, TEXT_W):
            c.drawString(LM, y, line)
            y -= LEAD
        y -= PARA_GAP

    c.drawString(LM, y, closing)
    y -= LEAD
    c.drawString(LM, y, name)
    y -= LEAD

    if y < BOTTOM:
        sys.exit(f"LETTER TOO LONG: overflows one page by {BOTTOM - y:.0f} pt. Shorten it.")
    c.save()
    print(f"built: {out}")


if __name__ == "__main__":
    main()
