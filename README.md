# careers: a job-search skill for Claude Code

A [Claude Code](https://claude.com/claude-code) skill that acts as a skeptical senior recruiter and application assistant. It covers the whole loop:

- **Should I apply?** Paste a job posting or link. It checks eligibility, looks for duplicates in your tracker, simulates the recruiter's 30-second screen and gives a verdict.
- **Tailored CV.** Builds a one-page CV from scratch for each role (LaTeX, compiled to PDF), using only facts you have confirmed.
- **Cover letter.** Drafts in your own voice, then builds a one-page PDF.
- **Outreach.** Tells you whether a message is worth sending, who to send it to, and drafts it.
- **Find roles.** Searches employer pages and LinkedIn's public feed, checks each role on the employer's site, and returns a verified table.
- **Tracker.** Logs applications once you confirm them (TSV, plus an optional Google Sheet).

It never invents achievements, never applies and never sends anything for you.

## Install

```bash
git clone https://github.com/tsembp/careers-skill.git ~/.claude/skills/careers
```

Then open Claude Code anywhere and type `/careers`, or just paste a job posting.

To update later: `git -C ~/.claude/skills/careers pull`.

**Codex:** clone into Codex's skills folder instead, then restart Codex and invoke it with `$careers` (or pick it from `/skills`):

```bash
git clone https://github.com/tsembp/careers-skill.git ~/.codex/skills/careers
```

## First run: the setup interview

On first use the skill notices you have no profile yet and interviews you (about 10 to 15 minutes). It asks about:

1. **Folders**, with these defaults (you can change any of them):

   | What | Default |
   | --- | --- |
   | Profile (private, fixed location) | `~/Documents/Careers/.careers/` |
   | Base CV | `~/Documents/Careers/CV/` |
   | Tailored CVs | `~/Documents/Careers/Tailored_CVs/<Company> - <Role>/` |
   | Cover letters | `~/Documents/Careers/Cover_Letters/` |
   | Application tracker | `~/Documents/Careers/applications.tsv` |

2. **Your CV.** Point it at your CV (PDF, Word, LaTeX or pasted text). It reads it and then questions you about outcomes, numbers and anything missing.
3. **Targets.** Field, role titles, seniority, job type, locations and start date.
4. **Eligibility.** Work rights, graduation, languages and dealbreakers. These become hard filters.
5. **Voice.** A sample of your writing, so letters and messages sound like you.
6. **Tracker and LinkedIn searches.**

Everything is saved in the profile folder on your computer, **never in this repo**. To redo the setup, say "update my career profile". To keep the profile somewhere else, set `CAREERS_HOME` to a folder; the profile then lives in `$CAREERS_HOME/.careers/`.

## Requirements

You only need these for the CV and cover-letter PDFs. Everything else works without them.

| Tool | Used for | macOS | Linux (Debian/Ubuntu) | Windows |
| --- | --- | --- | --- | --- |
| [Tectonic](https://tectonic-typesetting.github.io/) | compiling CVs | `brew install tectonic` | `curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net \| sh` and move `tectonic` onto your PATH (or `conda install -c conda-forge tectonic`) | Use WSL and follow the Linux steps |
| Poppler (`pdfinfo`, `pdftotext`, `pdftoppm`) | checking the PDFs | `brew install poppler` | `sudo apt install poppler-utils` | WSL |
| Python 3 + `reportlab` | cover-letter PDFs | `pip3 install reportlab` | `pip3 install reportlab` | WSL |

On Fedora use `sudo dnf install poppler-utils`. If Tectonic is installed somewhere unusual, set `TECTONIC=/path/to/tectonic`.

**Mac without Homebrew (no admin password needed):**

```bash
mkdir -p ~/.local/bin && cd ~/.local/bin && curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh
python3 -m pip install --user reportlab pypdf
```

Then use `TECTONIC=~/.local/bin/tectonic` (or add `~/.local/bin` to your PATH). Without Poppler, the CV script checks pages with `pypdf`, and PDF previews can be made with the built-in `sips -s format png file.pdf --out file.png`. If `python3` asks to install the Command Line Tools, accept; that is Apple's own installer.

## What's in here

```
SKILL.md                     the skill: rules and workflow
references/onboarding.md     the setup interview and profile file formats
references/recruiter-review.md, cv-build.md, cover-letter.md, outreach.md, job-finder.md
assets/cv-template.tex       one-page CV template
scripts/build_cv.sh          compile a CV with Tectonic and check it is one page
scripts/build_letter.py      build a one-page cover-letter PDF
scripts/linkedin_jobs.py     query LinkedIn's public job feed (no login)
```

## Privacy

Your CV, facts, tracker and letters stay in your own folders. The LinkedIn script uses the public, logged-out job feed and never touches your account. If you fork this repo, keep your profile out of it. The `.gitignore` blocks the usual profile files as a safety net.

## License

MIT
