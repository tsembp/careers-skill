# Cover letters

## Voice and content

- First person, plain and natural, following the voice rules in `profile.md`. No inflated corporate phrasing, no list of adjectives, no "passionate about" openers.
- Specific to this employer and this prompt. Vary the opening, structure and examples across applications; do not reuse an earlier letter's skeleton. Read one or two recent letters in `<paths.cover_letters>` to avoid repeating them.
- Use real decisions and outcomes from `career-facts.md`. Within one application, each answer adds something beyond the CV. Connect the example to what they want to do or learn in the role, and name the part of the programme or team they are interested in.
- Never invent specifics, results or anecdotes, even if the user casually asks. If a detail is missing, ask.
- Future roles or offers only in the tense the facts file allows (an accepted offer that has not started is future tense). Nothing tagged `[UNVERIFIED]` or `[CONFLICT]` without confirmation.
- Facts about the employer must come from the official posting or site; quote nothing you have not read.
- Eligibility lines are honest: work rights, graduation date, availability and relocation exactly as in `profile.md`.

## Structure (flexible)

3 to 5 short paragraphs, 200 to 280 words total, unless the posting or local norms ask for something else. One strong story, one supporting detail, one forward-looking line about what they want to learn there, and a practical close with availability and location. One page.

## Build

1. Draft in chat, show it, get approval or edits.
2. Write a JSON file to a temporary folder: `{"date": "...", "salutation": "...", "paragraphs": [...]}`.
3. Create `<paths.cover_letters>` if it does not exist and run `python3 <skill>/scripts/build_letter.py <letter.json> "<paths.cover_letters>/<file_prefix>_<Company>_<Role>_Cover_Letter.pdf"` (company and role with spaces replaced by `-`). The script takes name and contact lines from `config.json`, and exits with an error if the letter does not fit on one page. Keep the letter's JSON only if the user asks.
4. Render with `pdftoppm -png -r 70` and look at it. Re-read the text against `career-facts.md` for any claim you cannot trace.
5. Tell the user the file path, the date on the letter, and anything they must confirm. Do not send it.

## Application-form answers

Same rules. Short answers should not copy the CV or the letter; each answer adds one new concrete fact or reason. Check word limits and the employer's stated AI-use policy before drafting.
