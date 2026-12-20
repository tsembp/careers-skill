# CV build (from scratch, per application)

Goal: for one specific role, build the strongest honest one-page CV from the user's verified facts. Their existing CVs are **source material, not the starting point**: they may carry weak bullets, bad ordering or clutter, and copying them only produces a slightly different weak CV. Reconstruct instead: decide what this recruiter must believe in 30 seconds, then include only the evidence that proves it, written for impact.

Never edit the base CV files. The result lives in `<paths.tailored_cvs>/<Company> - <Role>/`.

## Inputs

1. `career-facts.md` (verified claims, open conflicts) plus the base CV files and any LinkedIn text they have shared. Use them only as evidence inventory.
2. The role: full JD text, employer type (see [recruiter-review.md](recruiter-review.md)), required skills and tools, level, process (assessment or not).
3. Anything they tell you in chat. A new confirmed fact beats an old note; record it in `career-facts.md`.
4. "CV preferences" in `profile.md` (section order, things never to include, formatting choices).

## Process

**1. Decode the role.** From the JD list: the 3 to 5 things the screener must see, the exact skills and vocabulary, the level, and what the process rewards (an assessment means the CV only has to reach it; a manager read means story and impact matter).

**2. Inventory the evidence.** List every verified fact they could use (roles, projects, volunteering, awards, portfolio pieces, grades, courses, certifications, languages). For each note: relevance to this JD (high, medium, low), strength of proof (numbers, public links, third-party confirmation), and recency.

**3. Find the gaps before writing.** Weak or missing outcomes are the usual problem (no numbers, unclear impact, unknown scale). Ask at most 3 to 4 targeted questions for real outcomes you cannot find in the facts (results, people or budget involved, what changed because of their work, tools actually used, anything matching a JD requirement they have not shown). Never guess. If they do not know or want to skip, build with what is confirmed and say what is missing.

**4. Select and rank.** Keep only what moves the decision.
- Experience: relevant roles stay, ordered by relevance to the JD, then recency. Max 3 bullets each, usually 2. Unrelated jobs shrink to one line or go, unless they show something the JD asks for (responsibility, customer work, languages).
- Projects, portfolio, volunteering: 3 at most, chosen for JD relevance and proof strength. Drop items that need explanation unless the role is in that niche.
- Awards, certifications: keep the verifiable, strongest ones; fold minor ones into one line.
- Education: short; coursework or thesis only if directly relevant.
- Cut anything they would not defend in an interview.

**5. Write bullets that earn their line.** Each bullet: strong verb, what was done or changed, scale or outcome, tools or methods. Prefer numbers they have confirmed. Rules:
- At most 2 lines. If it needs 3, split it or cut it.
- One idea per bullet. No repeating the heading.
- Mirror the JD's vocabulary only where it is true.
- Describe ownership honestly: "led", "co-ran", "contributed", "supported", as their facts say. Never inflate team results into personal ones.
- Translate jargon for a recruiter, but keep the terms the JD uses.
- If a bullet has no outcome and no scale, it is a task description: fold it into another bullet or drop it.

**6. Structure for the employer type.** Start from `<skill>/assets/cv-template.tex`. Rename, add or delete sections to fit the field (for example Portfolio, Publications, Volunteering, Certifications, Languages, Clinical Placements). Order sections by what this screener checks first (typical early-career order: Education, Experience, Projects, Skills; for research or academic roles put Education and research first). No Profile or summary section on early-career CVs unless the user prefers one or the field expects it; it usually repeats the evidence below it. Put the one per-application fact the page cannot show (availability, work rights, relocation) in the header line. Skills lines are ordered by JD relevance and each fits one line. Follow local norms the user has confirmed (photo, date of birth and similar are left out unless they ask).

**7. Build and check.** Copy the template into `<paths.tailored_cvs>/<Company> - <Role>/` as `<file_prefix>_CV.tex` (no company suffix, so the uploaded PDF has a clean name; the folder identifies the role), fill it, then compile with `<skill>/scripts/build_cv.sh "<tex>" "<same folder>"` (must report `pages=1` and `ligature-glyphs=0`). Then run the **layout check** and the **recruiter self-critique** below. Fix and rebuild until both pass.

**8. Present.** Show the PDF path, a short rationale (what you led with and why, what you dropped), each claim that came from a source they should double-check, the open questions, and what you would improve if they can supply more facts. Ask before calling it final. Never submit it.

## Fitting one page

The template has generous spacing, so content must be selective, not squeezed. If it overflows, cut in this order, rebuilding after each step:

1. Entries the user marked as optional in "CV preferences".
2. The interests line.
3. Coursework bullets, then lower-ranked projects (entire entries).
4. Shorten bullets to fewer lines, keeping the numbers.
5. As a last resort tighten spacing in the template slightly. Do not shrink the font below 9.5 pt.

Never cut dates, titles, employers or the strongest role-specific evidence. Never leave a bare heading with no bullets. List every cut in the summary. If the user's field expects two pages (some academic, medical or senior CVs), confirm with them and drop the one-page check.

## Layout check (required)

Render a PNG (`pdftoppm -png -r 80`), look at it, and confirm each item. Fix failures before showing the user:

- Exactly one page, top and bottom margins similar, no large empty block at the bottom, and no page number or other footer text.
- Every entry has a heading and at least one bullet; spacing between entries and sections is uniform; no awkward gaps.
- No orphaned words (a last line holding one word or a few characters); skills lines fit on one line.
- Dates, titles and locations align right as in the template; nothing clipped or overlapping.
- `pdftotext -layout <file> -` reads in the visual order; no placeholder `<...>` text left; no ligature glyphs.
- Never run `pdftotext file.pdf` without `-` as the output (it writes a stray `.txt` next to the PDF).

## Recruiter self-critique (required)

Read the finished CV as a skeptical recruiter, as in [recruiter-review.md](recruiter-review.md), and answer in your notes:

1. What do I remember after 30 seconds? Is it the thing this role wants?
2. Which three bullets are weakest, and why (no outcome, no scale, vague, task list)? Fix or cut them.
3. Which JD requirements are not visibly covered? Say so to the user; never invent coverage.
4. Does anything read inflated, hard to believe or unverifiable? Remove it.
5. Is there anything they would struggle to defend in an interview?

Report briefly what the critique changed.

## Hard rules (restated)

- Every fact traces to `career-facts.md` or the current CV; `[CONFLICT]` and `[UNVERIFIED]` items need their confirmation first.
- Reword, reorder and emphasise. Never invent numbers, tools, titles or dates.
- Never change graduation date or availability claims to fit a form, and never claim a status the hard filters do not support.
- Keep links clickable (LinkedIn, portfolio, publications) and add no private URLs.
- ATS hygiene: one page, single column, real text, standard section names, role title and key skills spelled as in the JD where true.
