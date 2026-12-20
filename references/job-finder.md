# Finding roles

Goal: given what the user is looking for, return a short, verified table of roles they could realistically apply to. This is research only. Never open the browser to fill anything, never apply, never message anyone.

## 1. Pin down the search

Use what they said in the request. Fill gaps from "Targets" and "Hard filters" in `profile.md`, not by asking, unless the target type is truly unclear. Different role types (internship, graduate, full-time, part-time) are separate searches; do not mix them in one table.

Background to match against: `career-facts.md`. Never use unverified items.

State the search you are running in one line before the table.

## 2. Search

1. Read `job-leads.md` and the tracker first. Skip anything already applied to, rejected or previously suggested (unless the earlier note says to recheck).
2. Start from employer career pages and applicant-tracking pages (Greenhouse, Lever, Workday, SmartRecruiters, Ashby, Teamtailor, Personio) and the official job boards of their field or country (for example public-sector portals or professional bodies). Use web search to discover roles, and a web-fetch tool to read pages you cannot open. Aggregators and job boards only help you find a name; they never count as proof a role is open.
3. Aim for breadth first (about 20 candidates), then verify, then cut to the strongest.

### LinkedIn discovery

LinkedIn surfaces fresh roles (often under 24 hours old) that general web search misses, so run it alongside step 2. It is a discovery source only: a card never counts as proof a role is open, and the row's link in the final table is the employer or ATS page.

- Run `python3 -I <skill>/scripts/linkedin_jobs.py` (standard-library Python, no login, no cookies; it uses LinkedIn's public logged-out feed).
- `--list` shows the searches saved in `config.json`; `--search <name>` runs one. Use `--age day` for a daily check, `--age week` for a sweep, and `--pages` for more results (about 10 per page). Free-form: `-k "<keywords>" -l "<location>" --level intern,entry --type internship --workplace hybrid`. If a free-form search proves useful, offer to save it to `config.json → linkedin_searches`.
- The script flags results whose company is already in the tracker and prints a one-line summary. Skip flagged rows unless an old note says to recheck.
- If it prints HTTP 429, stop. Do not retry in a loop or switch to bypass tricks; say LinkedIn rate-limited the feed and continue with the other sources.
- Never log in for the user, never use their cookies or credentials, and never open their messages.
- Take the shortlisted titles and companies from the feed, find the employer or ATS page for each, then verify and classify as below. A role that cannot be found on an employer page is "Unverified (LinkedIn only)" and stays out of the main table.
- Say in the reply which searches were run and when.

## 3. Verify every row on the employer page

Record what the page says, with the check date. Never fill a cell from memory or from a snippet.

- Live now: page loads, apply button works or posting date is current; note the deadline.
- Dates and duration: start date, length, contract type.
- Eligibility: graduation year or window, enrolment requirement, agreements or certificates, licences, nationality or work authorisation, language, minimum degree level, years of experience.
- Pay or location notes only when stated.

Apply the hard filters from `profile.md`. If a requirement is ambiguous, mark it Conditional and say exactly what is unclear. Do not guess.

## 4. Classify

| Class | Meaning |
| --- | --- |
| Open and eligible | Live, dates fit, no blocking requirement found |
| Conditional | Live but one thing needs confirming (enrolment, sponsorship, years of experience, language level) |
| Flexible or talent pool | No fixed dates or a general enquiry |
| Future intake | Opens later; note the date |

Roles that fail a hard filter or are expired go to a one-line "screened out" list with the reason, not into the main table.

## 5. Output

Lead with a one-line summary (candidates checked, kept, screened out). Then a compact table, best fit first:

| # | Role / Company | Location | Link | Type, dates, deadline | Eligibility check | Fit | Class |
| --- | --- | --- | --- | --- | --- | --- | --- |

- Link is the employer or applicant-tracking page, not an aggregator or LinkedIn card. Mark rows that came from the LinkedIn feed with "(LinkedIn)" after the role name.
- Eligibility check: what the page says, plus the check date.
- Fit: High, Medium or Low plus a few words tied to their verified background. No hiring probabilities and never call a competitive role easy.
- Keep to about 10 rows unless they ask for more. A short table of verified roles beats a long one of stale ones.

After the table: what to recheck before applying, and which one or two roles you would apply to first. Then offer the next step (tailored CV, cover letter, outreach) but do not start it.

## 6. Record

Append the table to `job-leads.md` under a dated heading (suggestions only). Do not touch the tracker: it changes only when they say they applied. Mention the file updated.
