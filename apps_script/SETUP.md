# Instant feedback: set-up (optional)

The app works fully without this: every task can be self-marked against the IB markbands, offline. Once these steps are done, students who sign in get instant feedback on Paper 1, 2 and 3 answers and on IA practice sections. The feedback gives a mark, the markband, an expected grade, strengths and 2–3 numbered "How to improve" steps.

The set-up is the same as the DP Economics practice app, with two differences: the model is **Claude Sonnet 5.5**, and there is a **monthly budget cap**.

## Steps (about 20 minutes)

1. Go to script.google.com → **New project**. Name it "DP History Practice Feedback".
2. Paste `Code.gs` over the default file. In Project Settings, tick "Show appsscript.json", then paste `appsscript.json` over it.
3. Run **setup** once and accept the permissions. It creates the sheet *DP History Practice Feedback*, with the tabs Students, Log, Settings and Status.
4. In Project Settings → **Script properties**, add `ANTHROPIC_API_KEY`. Use a key from a Claude Console workspace that has its own monthly spend limit (see "Spend limit" below). Don't paste the key anywhere else.
5. In the sheet's **Settings** tab, set `feedback.siteUrl` to the app's published address, ending in `/` (for example `https://k1ona.github.io/dp28-history-practice/`).
6. In the **Students** tab, add one row per student:
   - `studentId`: S01, S02, …
   - `initials`: for example A.B.
   - `level`: HL
   - `active`: TRUE
   - the last column: a 4–8 digit PIN

   Then run **hashNewPins**. The typed PINs are replaced by hashes. (It also runs every hour on its own.) Give each student their ID and PIN privately.
7. Run **testFeedback** and check that the log shows sensible feedback. It's one real marking, which costs about 2–3 cents.
8. **Deploy → New deployment → Web app**: Execute as *Me*, Who has access *Anyone*. Copy the `/exec` address.
9. Send the `/exec` address to Claude. It goes into `app/config.json` (`feedbackEndpoint`), and the site is republished.
10. `feedback.enabled` is TRUE. You can set it to FALSE in Settings at any time to pause instant feedback.

## Spending caps (Settings tab)

Every cap is checked **before** an answer is sent, so a blocked request costs nothing.

| Setting | Default | What it does |
|---|---|---|
| `budget.monthlyUSD` | 10 | When this month's cost reaches it, instant feedback pauses for everyone until the 1st of next month (Astana time). It can never be set above $50 (a limit written into the code). |
| `limit.perStudentPerDay` | 3 | Instant markings per student per day |
| `limit.perStudentPerWeek` | 10 | Per student per week (from Monday) |
| `limit.cooldownSeconds` | 60 | Wait between two requests from the same student |
| `limit.perDay` | 60 | Whole class per day |
| `limit.maxOutputTokens` | 6000 | Caps the cost of a single marking (about 6 cents at most on Sonnet 5.5) |

- **How the cost is counted:** from the token counts the API returns, at the prices in `price.inputPerMillionUSD` (2) and `price.outputPerMillionUSD` (10). Those are Sonnet 5.5's list prices. If you change `feedback.model`, change the two prices too: Haiku 5.5 is 0.10 / 0.50 and Opus 5.5 is 4 / 20. Before each request, the worst case is set aside. Then the real cost replaces it.
- **The Status tab** shows this month's spending, the number of requests and the average cost per request.
- **Expected cost (an estimate, not measured yet):** a Paper 1 marking is about 3,000 input tokens and 1,000–2,000 output tokens, which is about 1.5–3 cents. So $10 covers roughly 300–600 markings a month.
- **Counters are durable:** they're kept in Script properties, not in the script cache (which forgets after at most 6 hours).

## Spend limit outside the app

A spend limit in the Claude Console still works even if the script has a bug:

1. In the Claude Console, create a workspace just for this app, for example "History practice".
2. Go to platform.claude.com/spending/spend-limits. Under **Workspace limits**, choose that workspace, then click **Set limit** next to **Monthly spend limit**. Set it a little above the app's budget, for example $12. You can add email notifications there too.
3. Create the API key inside that workspace.

## Privacy and students under 18

- **What is sent for marking:** only the question, the sources, the markband and the answer text. Names, initials and PINs are never sent.
- **What is stored:** answer text is not stored anywhere. The Log tab keeps metadata only: time, student ID, question, word count, tokens, cost, status and a flag.
- **Flags:** "off task" means the answer wasn't a real attempt (it gets 0). "check in" means the marker thought the text might show a student who needs support. Talk to the student and follow the school's safeguarding procedure. Students never see the flags.
- **The answer is treated as data:** the marking instructions say to ignore any instructions written inside an answer. The reply is forced into a fixed format, so the box can't be used as a chatbot.
- **AI disclosure:** the app tells students that instant feedback comes from an AI system, not the teacher. Anthropic's [guidelines for organisations serving minors](https://support.claude.com/en/articles/9307344-responsible-use-of-anthropic-s-models-guidelines-for-organizations-serving-minors) require this. The same guidelines ask organisations to follow child-safety and data-privacy law and to say so publicly, so check with the school before switching on.

## Practice log and teacher dashboard

The app keeps a practice log for the teacher dashboard in the DP Economics script. It works the same way as in the Economics app:

- Students sign in on first open.
- Each event is queued on the device, and the app sends it when the student is online.
- The script appends it to the **Activity** tab.

What is logged:

| Event | When | What is recorded |
|---|---|---|
| `open` | The app is opened | Nothing else |
| `written` | An answer is marked, with instant feedback or self-marking | The section, the question, the word count, the share of marks (`score`), the question type (`self-` in front when self-marked) and the draft number |
| `item` | An IA quiz question is answered for the first time | Right or wrong |
| `time` | Active use | Minutes per section |

Answer text is never logged, and teacher preview is not logged. To stop the log, set `activity.enabled` to FALSE.

**One-time upgrade for a sheet made before 14 Dec 2026:**

1. Paste the new `Code.gs`.
2. Run **upgradeForDashboard**. It adds the `level` column (HL) to Students, creates the Activity tab and adds the new setting. Hashed PINs are kept, so nobody needs a new PIN.
3. **Deploy → Manage deployments → Edit (pencil) → Version: New version → Deploy**. The `/exec` address stays the same.

**Show it on the dashboard:**

1. The execution log of upgradeForDashboard prints this sheet's ID.
2. In the Economics sheet's **Settings** tab, add this line to `dashboard.sources`: `DP History | <sheet ID>`
3. If the Economics script belongs to a different Google account, share this sheet with that account (Viewer is enough).

## After changing Code.gs

Paste it into the Apps Script project again, then go to **Deploy → Manage deployments → Edit → New version**. The `/exec` address stays the same.
