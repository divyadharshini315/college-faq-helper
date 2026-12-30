# College Rules Helper — Units of Work

**Status:** Approved  
**Build order:** U1 → U2 → U3 → U4  
**Related requirements:** `docs/requirements.md` (`REQ-1` to `REQ-6`)

---

## U1 — Web page and input checks
- **Build order:** 1 (first)
- **Requirement IDs:** `REQ-4`, `REQ-5`, `REQ-1` *(chat interface part)*
- **What it builds:**
  - A simple English web Q&A chat page where students and staff can type a question, send it, and view the reply area.
  - Works on both mobile phones and computers with no login screen and no form asking for personal student details.
  - Basic input checks before sending **[Assumed]** (for example: stop empty/blank messages, trim extra spaces, and apply a sensible maximum question length so the page stays usable).
- **How we check it:**
  - Open the page in a fresh browser session and send 3 questions: verify 0 login screens and 0 prompts asking for personal student information (`REQ-4`).
  - Open the page at mobile width (375 px) and computer width (1280 px) **[Assumed]**: verify typing, sending, and reading text work with no cut-off text, broken buttons, or sideways scrolling (`REQ-5`).
  - Try sending a blank message and an overly long message: verify the page shows a clear prompt instead of sending a bad request **[Assumed]**.
- **Done when:** All checks above pass on both 375 px and 1280 px screens with no login, no personal data fields, and clean input checks.

---

## U2 — Find the correct FAQ section using word matching
- **Build order:** 2 (depends on U1)
- **Requirement IDs:** `REQ-1`, `REQ-2`
- **What it builds:**
  - Reads the latest approved FAQ PDF and official rulebook PDF **[Assumed: both PDFs are searched, even though the unit title mentions FAQ, so `REQ-1` and `REQ-2` are met]**.
  - Splits each PDF into labelled sections that keep the **source PDF name and section** attached.
  - Uses simple word matching to find the best matching section(s) for a user's question across all 8 topics (timings, attendance, exams, fees, library, holidays, hostel, discipline).
  - Tags results so the **official rulebook PDF** takes priority over the FAQ PDF when both cover the same rule with conflicting details.
  - Returns "no match" when no section matches well enough (to hand off safely to U4).
- **How we check it:**
  - Run 10 test questions covering all 8 topics: verify the right section (with PDF name and section label) is retrieved for at least 8 of 10 (`REQ-1`).
  - Run 3 test questions where the FAQ PDF and official rulebook PDF conflict: verify the official rulebook section is selected/prioritised in 3 of 3 cases (`REQ-2`).
  - Run 3 questions on topics missing from both PDFs: verify the matcher returns "no match" instead of forcing a random unrelated section.
- **Done when:** All 10 topic checks, 3 conflict checks, and 3 missing-topic checks pass using word matching against the latest approved PDFs.

---

## U3 — AI answers using only the retrieved FAQ section
- **Build order:** 3 (depends on U2)
- **Requirement IDs:** `REQ-1`, `REQ-2`, `REQ-6`
- **What it builds:**
  - Connects the matched section(s) from U2 to the AI answer step and shows the reply in the U1 chat screen.
  - Instructs the AI to answer in simple English **using only the retrieved approved section(s)**, never outside knowledge or invented rules.
  - Shows the source PDF name or section alongside each answer whenever possible.
  - Follows the official rulebook section when conflicting information appears in both retrieved PDFs.
  - Targets fast generation so replies return within 10 seconds under normal conditions.
- **How we check it:**
  - Ask 10 test questions across all 8 topics: verify at least 8 of 10 answers match the latest approved PDFs, invent zero rules, and show the source PDF name or section whenever available (`REQ-1`).
  - Ask 3 conflicting test questions: verify 3 of 3 answers follow the official rulebook PDF, not the FAQ PDF (`REQ-2`).
  - Time all 10 routine questions from send to full display in the chat: verify 10 of 10 appear in 10 seconds or less (`REQ-6`).
- **Done when:** Accuracy (`>= 8/10`), rulebook priority (`3/3`), source labels, and response speed (`10/10` within 10 seconds) all pass through the chat screen.

---

## U4 — Unknown questions, AI failure and safety limits
- **Build order:** 4 (final step, after U3)
- **Requirement IDs:** `REQ-3`, `REQ-4`, `REQ-6`
- **What it builds:**
  - Exact fallback reply whenever U2 finds no matching section, the question asks for personal advice/exceptions/approvals, or the retrieved section does not actually answer the question:
    `"I do not know. Please contact the college office."`
  - Safe handling if the AI service fails, errors out, or takes too long **[Assumed: stops waiting before the 10-second limit and shows the same fallback message or a short retry message, never raw errors]**.
  - Final safety and privacy checks so the helper never invents rules, never gives personal advice or decisions, and never asks for or leaks personal student information.
- **How we check it:**
  - Ask 5 test questions (3 missing from both PDFs and 2 asking for personal advice, exceptions, or approvals): verify 5 of 5 return `"I do not know. Please contact the college office."` with no invented rules or advice (`REQ-3`).
  - Simulate an AI failure and a slow/timed-out AI response **[Assumed timeout behavior]**: verify the user gets a safe message (no broken screen or technical error details) within 10 seconds (`REQ-3`, `REQ-6`).
  - Re-check in a fresh browser session that no personal data is requested or exposed, including in error messages (`REQ-4`).
- **Done when:** All 5 fallback tests pass, simulated AI failure/timeout tests return safely within 10 seconds, and no personal data or invented rules appear anywhere in normal or error flows.

---

## Requirement Coverage Check
- `REQ-1` → U1, U2, U3
- `REQ-2` → U2, U3
- `REQ-3` → U4
- `REQ-4` → U1, U4
- `REQ-5` → U1
- `REQ-6` → U3, U4

---

## Assumptions Summary
- **[Assumed]** Basic input checks in U1 include empty/blank checks, trimming extra spaces, and a sensible maximum question length.
- **[Assumed]** 375 px and 1280 px represent typical mobile phone and computer screen widths.
- **[Assumed]** U2 searches both the latest approved FAQ PDF and the official rulebook PDF (even though the unit title mentions FAQ) so `REQ-1` and `REQ-2` are met.
- **[Assumed]** In U4, AI timeout behavior stops waiting before the 10-second limit and returns a safe fallback or short retry message with no raw error details.

## Open Note
- **Undecided:** Chat message storage and retention remain undecided and are not committed in U1–U4.