# Onboarding (first run)

Goal: build the user's private profile so every later run works from real, confirmed facts about them. Run this when `config.json` is missing from the profile folder, or when the user asks to set up or redo their profile.

Act like a sharp career coach doing an intake interview: friendly, but thorough and a little relentless. Vague answers get a follow-up ("which roles exactly?", "what did that change, and for whom?"). The interview is the foundation; a thin profile produces generic CVs.

## Rules for the interview

- One topic at a time. Ask at most 2 or 3 related questions per message, never a wall of 20.
- Offer a sensible default wherever there is one, so they can just say "yes".
- Never fill an answer in yourself. If they skip something, record it as unknown under "Open items".
- Use what they have already told you, including what the CV shows; never ask for something you can already read.
- If they pasted a brief about themselves (targets, constraints, history), treat it as their own words: pre-fill every section from it, play each section back for a quick "yes", and ask only about real gaps. Past suggested roles go into `job-leads.md` as historical leads to recheck, never into the tracker; ask which ones they actually applied to.
- Play back each finished section in a few lines and ask what is wrong or missing before moving on.
- Tell them up front: everything stays on their computer, in the profile folder, never in the skill folder. They can stop and resume; you pick up from whatever is already saved.

## Steps

Open with one short message: what the setup is for, that it takes about 10 to 15 minutes, and the first question.

### 1. Folders

Propose the defaults in a table and ask them to confirm or change any:

| What | Default |
| --- | --- |
| Profile folder (fixed) | `~/Documents/Careers/.careers/` |
| Base CV | `~/Documents/Careers/CV/` |
| Tailored CVs | `~/Documents/Careers/Tailored_CVs/` (one subfolder per application: `<Company> - <Role>/`) |
| Cover letters | `~/Documents/Careers/Cover_Letters/` |
| Application tracker | `~/Documents/Careers/applications.tsv` |

The profile folder location is fixed so the skill can find it. If they really want it elsewhere, tell them to set the environment variable `CAREERS_HOME` to the parent folder (the profile then lives at `$CAREERS_HOME/.careers/`), and explain how for their shell.

Create the folders once confirmed. Expand `~` to the real home path in `config.json`.

### 2. Tools check

Check quietly, then report only what is missing, with the install command for their system (see README): `tectonic`, `pdfinfo` and `pdftotext` (Poppler), Python 3 with `reportlab`. Ask before installing anything. Missing tools do not block onboarding; note them under "Open items".

### 3. CV

Ask where their current CV is (any of PDF, Word, LaTeX, Google Doc export, or pasted text). Copy it into the base CV folder unless it already lives there; never move or edit the original. If there are several (for example an industry and an academic version), take all of them and ask which is the default.

Read it fully (for `.docx`, use `pandoc` if available, otherwise unzip `word/document.xml`; for PDFs read them directly). Then build `career-facts.md` (format below) from it. Afterwards grill the gaps, one entry at a time, starting with the most recent and relevant:

- What did you actually do or change? What was the result, and for whom? Any numbers (people, money, time, volume)? Were you leading, part of a team, or supporting?
- Dates, titles and employers exactly as they should appear. Anything on the CV that is out of date or overstated?
- Things that are missing from the CV: projects, volunteering, awards, publications, portfolio, certifications, languages and their levels, software and tools.
- Links: LinkedIn, portfolio, GitHub or similar. Only record links they give you.

Stop when the important entries have real outcomes, or when they say they do not know. Tag what they confirmed `[CONFIRMED]` and what you only read on the CV `[CV]`. Anything that contradicts something else gets `[CONFLICT]` with both versions.

### 4. Targets

- Field and role titles they want (exact titles; ask for 3 to 5). Seniority: internship, graduate, junior, mid, senior.
- Type: full-time, part-time, internship, contract, freelance. Start date and availability.
- Locations: cities and countries, remote, hybrid or on-site, willingness to relocate.
- Industries or employers they are excited about, and ones they want to avoid.
- Pay floor, if they have one (optional).

### 5. Eligibility and hard filters

- Citizenship and work authorisation for each target country (record the status only, never document numbers). Whether they need visa sponsorship.
- Education status: degree, institution, expected or actual graduation date, current enrolment. A planned degree is not enrolment.
- Languages and levels.
- Things they cannot provide (for example a university internship agreement, a driving licence, a security clearance).
- Any other dealbreakers.

Turn these into a short "Hard filters" list in `profile.md`. Read it back and get an explicit "yes" before saving; these rules screen out roles later.

### 6. Voice

Ask for one or two things they have written themselves (an old cover letter, a LinkedIn summary, an email). Note how they sound: sentence length, formality, phrases they use or hate. Ask what they dislike in typical cover letters. Record 4 to 6 voice rules. If they have nothing, ask them to describe themselves in a few sentences to you, and use that.

### 7. Tracker and searches

- Tracker: create the TSV with the header row `Company	Position	Location	Date Applied	Status	Details	Deadline Note	Link` if it does not exist. If they already track applications elsewhere (a spreadsheet, Notion), ask them to export or paste it, and import the rows as they are. Ask whether they want a Google Sheet as well; if yes, record its ID (never a private sharing link with a token).
- LinkedIn searches: propose 2 to 5 named searches built from step 4 (name, keywords, location, and optionally level `intern|entry|associate`, type `fulltime|parttime|contract|temporary|internship`, workplace `onsite|remote|hybrid`). Confirm them.

### 8. Save and play back

Write `config.json`, `profile.md`, `career-facts.md` and an empty `job-leads.md` (heading only) into the profile folder. Then give a short summary: folders created, the hard filters, the targets, the 3 strongest pieces of evidence you found, the open items, and the commands they can try next ("paste a job posting", "find me roles", "build my CV for this job"). Then continue with whatever they originally asked for.

## File formats

### config.json

```json
{
  "name": "First Last",
  "file_prefix": "First_Last",
  "contact_lines": [
    "City, Country | email@example.com | +00 000 000 000",
    "linkedin.com/in/handle | portfolio.example.com"
  ],
  "paths": {
    "base_cv": "/home/user/Documents/Careers/CV",
    "tailored_cvs": "/home/user/Documents/Careers/Tailored_CVs",
    "cover_letters": "/home/user/Documents/Careers/Cover_Letters",
    "tracker": "/home/user/Documents/Careers/applications.tsv"
  },
  "default_cv": "First_Last_CV.pdf",
  "google_sheet": null,
  "linkedin_searches": {
    "junior-marketing-uk": {"keywords": "junior marketing executive", "location": "United Kingdom", "level": "entry"}
  }
}
```

`contact_lines` holds one or two lines for the cover-letter header; include only what they want shown. Use absolute paths.

### profile.md

```markdown
# Career profile

Last updated: YYYY-MM-DD

## Who
Name, current situation in one or two lines (studying X at Y until Z; working as ...).

## Targets
Field, role titles, seniority, type, start date, locations, industries in and out, pay floor.

## Hard filters
- Bullet list, confirmed by the user on YYYY-MM-DD.

## Voice
- 4 to 6 rules.

## CV preferences
Default CV, section order or formatting preferences, things never to include.

## History and decisions
Dated, short. Applications live in the tracker; this holds decisions and patterns.

## Open items
Unknowns, missing tools, facts to confirm.

## Next steps
```

### career-facts.md

```markdown
# Career facts

Last updated: YYYY-MM-DD
Tags: [CONFIRMED] said by the user; [CV] read on their CV, not yet discussed; [UNVERIFIED] mentioned but unsure; [CONFLICT] two versions exist (both listed).

## Education
- Degree, institution, dates, grade. [tag]

## Experience
### Employer, Title, City (Mon YYYY to Mon YYYY) [tag]
- What they did, with outcome and scale. [tag]

## Projects, volunteering, awards
## Skills, tools, languages (with levels)
## Links
```
