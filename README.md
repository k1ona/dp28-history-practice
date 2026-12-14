# DP History Practice (IB DP History HL, Grade 11, May 2028)

An offline practice app that follows the class timeline, with the same set-up as the DP Economics practice app. Students practise each week's exam tasks at the weekend before the week's FA or SA.

- **Sections:** week by week, W1–W37, plus DP2 blocks. Everything covered up to the end of December 2026 is open. Each later section opens at **15:00 Astana time on the Friday before its week**. The opening date is checked on the student's device, so nothing needs republishing for a section to open. Once open, a section stays open.
- **Tasks:** exam format only.
  - Paper 1 (Focused study 4) with unaltered, sourced extracts and candidate-style provenance.
  - Paper 2 Section A and Section B (a)/(b).
  - Paper 3 essays.
  - An IA section: what the IA is and how to do it, a quiz, a self-check and practice feedback.
- **Marking:** every task has the IB markband. "Mark it myself" gives a checklist, the indicative content, a mark and an expected grade (course scale 86/74/63/51/38/26 %). With online feedback switched on, "Get feedback" gives instant feedback, capped for cost (see `apps_script/SETUP.md`).
- **Progress and practice log:** answers and marks stay on the device. Students sign in on first open with a student ID (S01…) and a PIN. The app then logs practice events (sections, questions, marks, minutes; never answer text) to the class Apps Script for the teacher dashboard (see `apps_script/SETUP.md`).
- **Teacher preview:** Online feedback → Teacher PIN opens every section on that device. Only a salted SHA-256 hash of the PIN is in `app/config.json`. All content is in the public site anyway, so the lock decides what students see when; it doesn't keep content secret.

## Working on it

| Task | Command |
|---|---|
| Build into `site/` | `python3 scripts/build.py` |
| Serve locally | `python3 scripts/serve.py 8000`, then open http://127.0.0.1:8000/ |
| Test the Apps Script (simulated Google services, API mocked) | `node tests/apps_script_test.js` |
| Test the page | `npm install jsdom && node tests/page_test.js <teacherPIN>` |

- **Change an opening date:** edit `unlock` for that section in `content-src/course.py` (or `content-src/sections.json`), then rebuild and publish. Dates after 26 December 2026 are a baseline taken from the production log.
- **Content sources:** `content-src/` (Paper 1 sets in `content_p1.py`, course structure in `course.py`, markbands in `bands.py`, page template in `template.html`). Paper 1 extracts come from FRUS volumes and are recorded in the course's sources register. Never reuse them as unseen FA/SA sources.
- **Publishing:** the built `site/` goes to the `gh-pages` branch, which GitHub Pages serves.
- **Online feedback:** `apps_script/` plus `feedbackEndpoint` in `app/config.json`. Empty means off.
