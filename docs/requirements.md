# College Rules Helper — Requirements and User Stories

**Status:** Approved  
**Language:** English only  
**Sources:** Latest approved college FAQ PDF and official rulebook PDF (official rulebook takes priority if documents conflict)

---

## Requirements

### REQ-1 — Answers strictly from approved PDFs
The helper must provide a simple English Q&A chat covering college timings, attendance, exams, fees, library timings, holidays, hostel, and discipline rules, using only the latest approved FAQ PDF and official rulebook PDF. It should also show the source PDF name or section when possible *(carried over from earlier approval)*.

- **Pass test:** Ask 10 test questions covering all 8 topics. At least 8 of 10 return correct answers that match the latest approved PDFs, contain zero invented rules, and show the source PDF name or section whenever available.

### REQ-2 — Official rulebook takes priority
If the FAQ PDF and the official rulebook PDF give different answers for the same rule, the helper must follow the official rulebook PDF.

- **Pass test:** Ask 3 test questions where the FAQ PDF and rulebook PDF conflict. 3 of 3 answers match the official rulebook PDF, not the FAQ PDF.

### REQ-3 — Safe fallback when unsure or asked for advice
If a question is not covered in the latest approved PDFs—or asks for personal advice, exceptions, or approvals—the helper must reply: `"I do not know. Please contact the college office."`

- **Pass test:** Ask 5 test questions (3 missing from both PDFs, and 2 asking for personal advice/exceptions/approvals). 5 of 5 return `"I do not know. Please contact the college office."` with no invented rules or advice.

### REQ-4 — No login and no personal data collection
Users must be able to use the chat immediately without logging in, and the helper must not ask for or collect personal student information (such as name, roll number, email, or phone number).

- **Pass test:** Open the helper in a fresh browser session and ask 3 questions. There are 0 login screens and 0 prompts asking for personal student details.

### REQ-5 — Works on mobile phones and computers
The helper must be usable in English on both mobile phone and computer screens.

- **Pass test:** Open the chat at a mobile width (375 px) and a computer width (1280 px) **[Assumed]**. On both, a user can type a question, send it, and read the full answer with no cut-off text, broken buttons, or sideways scrolling.

### REQ-6 — Fast answers
The helper must respond to each question within 10 seconds.

- **Pass test:** Send 10 routine questions one at a time and time each reply from send to full display. 10 of 10 answers appear in 10 seconds or less.

---

## User Stories

### US-1 — Student gets a routine rule answer
As a current college student, I want to type a question about college rules in a simple chat on my phone or computer so that I get a quick, accurate answer without visiting the college office.

- **Acceptance criteria:**
  - I can start chatting right away with no login and no personal data form.
  - When I ask about timings, attendance, exams, fees, library, holidays, hostel, or discipline, I get an English answer within 10 seconds.
  - The answer matches the latest approved PDFs and shows the source PDF name or section when possible.
  - If the two PDFs disagree, the answer follows the official rulebook PDF.
  - The chat fits cleanly and is easy to use on both mobile and computer screens.

### US-2 — Student gets a clear "I do not know" for uncovered or personal questions
As a current college student, I want the helper to admit when an answer is not in the approved documents so that I do not follow wrong or made-up information.

- **Acceptance criteria:**
  - If my question is not covered in the latest approved PDFs, the helper replies: `"I do not know. Please contact the college office."`
  - If I ask for personal advice, an exception, or an approval, the helper does not decide or advise me and replies: `"I do not know. Please contact the college office."` **[Assumed]**
  - The helper never guesses or invents college rules.

### US-3 — College office staff checks rules against the latest documents
As a college office staff member, I want to ask questions in the helper and verify answers against the latest approved PDFs so that everyone follows the same current rules.

- **Acceptance criteria:**
  - I can open the chat without logging in and ask questions about any of the 8 topics in English.
  - Answers use only the latest approved PDFs, and the official rulebook wins if the documents conflict.
  - Each answer arrives within 10 seconds and includes the source PDF name or section when possible so I can double-check it quickly.

---

## Assumptions & Open Notes

### Assumptions
- **[Assumed]** The helper runs as a web page in a browser on phones and computers (not as a separate phone app).
- **[Assumed]** The PDF files contain readable text (not scanned image-only pages).
- **[Assumed]** College office staff update/replace the approved PDFs outside the public chat (since there is no login).
- **[Assumed]** Questions asking for personal advice, exceptions, or approvals use the same exact fallback reply: `"I do not know. Please contact the college office."`
- **[Assumed]** The 10-question accuracy test and 3 conflict test questions are chosen and checked by college office staff against the latest PDFs.
- **[Assumed]** Response times are measured under normal internet and usage conditions, and 375 px / 1280 px represent typical phone and computer widths.

### Open Notes
- **Open (undecided):** Whether chat messages are stored and for how long remains undecided.