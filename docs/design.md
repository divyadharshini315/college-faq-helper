# College FAQ Helper — Design Document

**Status:** Approved  
**Stack:** Python and Flask (no database)  
**Related documents:** `docs/requirements.md` (`REQ-1` to `REQ-6`), `docs/units.md` (`U1` to `U4`)

---

## 1. Application flow

1. **App starts up:** Flask reads the available documents in `data/` into memory and splits them into labelled sections (keeping each file's name, section/page label, and priority).
   - Currently loads the existing `data/faq.md` (made-up sample data for development and testing).
   - Later (when available), also loads the approved `data/college_faq.pdf` and `data/official_rulebook.pdf`, giving priority to the official rulebook PDF.
2. **User opens the page:** A student or office staff member opens the English web page on a mobile phone or computer. There is no login screen and no form asking for personal student details.
3. **User asks a question:** The user types a question in English and clicks **Ask**.
4. **Input check:** Flask trims extra spaces and checks that the question is not blank and not overly long **[Assumed]**. If invalid, the page shows a short, friendly prompt asking the user to fix it.
5. **Document search:** Flask searches the loaded sections using simple word matching.
6. **Decision:**
   - **If no good match is found:** Flask skips Gemini and immediately replies: `"I do not know. Please contact the college office."`
   - **If matching section(s) are found:** Flask calls the reused `ask_gemini.py` helper with only the question and the matched section(s).
7. **Answer display:** Gemini returns a short English reply based strictly on the provided text. Flask displays the answer along with the source file name and section/page label whenever available.
8. **If Gemini fails or is too slow:** Flask catches the error safely and shows a safe message instead of crashing or showing technical details (see Section 6).

---

## 2. Files and responsibilities

- **`app.py`** *(to be built)* — Main Flask application. Serves the web page, handles the web routes, checks user input, calls `search.py` and `ask_gemini.py`, and handles errors safely.
- **`search.py`** *(to be built)* — Reads the existing `data/faq.md` now, and later reads the approved FAQ PDF and official rulebook PDF when added. Splits text into labelled sections and finds the best match using simple word matching.
- **`ask_gemini.py`** *(existing — reused, no duplicate AI file)* — Keeps the existing Gemini Interactions API setup (`GEMINI_API_KEY`, `GEMINI_MODEL` defaulting to `gemini-3.5-flash-lite`, and `"store": False`). When building `U3`, its API call will be exposed as a reusable function so `app.py` can call it directly without exiting the server, and its current 30-second timeout will be lowered to stay within 10 seconds **[Assumed]**.
- **`templates/index.html`** *(to be built)* — Single simple English Q&A chat page containing the title, question input, Ask button, answer box, and source label display.
- **`static/style.css`** *(to be built)* — Simple styling so the page fits cleanly on mobile phones (375 px) and computers (1280 px) **[Assumed]** with no cut-off text, broken buttons, or sideways scrolling.
- **`data/faq.md`** *(existing — kept)* — Made-up sample college FAQ organised under `##` headings. Used for early development and testing until the approved PDFs are added.
- **`data/official_rulebook.pdf`** *(planned — add when available)* — Latest approved official rulebook PDF (highest priority if documents conflict).
- **`data/college_faq.pdf`** *(planned — add when available)* — Latest approved college FAQ PDF.
- **`requirements.txt`** *(to be built)* — Lists the required Python packages (Flask, `requests`, `python-dotenv`, plus a simple PDF text reader when PDF support is added).
- **`.env`** *(existing/private)* — Stores `GEMINI_API_KEY` (and optional `GEMINI_MODEL`) safely outside the Python files.

---

## 3. Web routes

Only **two** web routes are needed:

1. **`GET /`** *(Show the page)*
   - Displays the simple English Q&A chat page ready for a question.
   - Works without login and collects no personal student information (`REQ-4`).
2. **`POST /ask`** *(Handle a question)*
   - Receives the typed question from a plain web form submission.
   - Checks input (not blank, extra spaces trimmed, sensible maximum length **[Assumed]**).
   - Calls `search.py` and (only when a section matches) calls `ask_gemini.py`.
   - Re-displays the same page with the question, the answer, and the source file name/section label (when available).

Using a plain web form submission keeps the design beginner-friendly and avoids complex front-end JavaScript.

---

## 4. FAQ search process

1. **Load once on startup:** `search.py` loads `data/faq.md` by splitting on its `##` section headings, keeping each section's heading and source filename (`faq.md`).
2. **Ready for approved PDFs later:** When `data/official_rulebook.pdf` and `data/college_faq.pdf` are added to `data/`, `search.py` will extract their readable text into labelled sections that store:
   - Source filename (e.g., `official_rulebook.pdf` or `college_faq.pdf`)
   - Section title or page number
   - Priority tag (`Official Rulebook = High`, `Approved FAQ = Normal`, `Sample faq.md = Low/Test only` **[Assumed]**)
3. **Clean and match words:** Questions and sections are converted to lowercase, and tiny filler words (like "the", "is", "are", "of", "to") are ignored. The search counts how many meaningful words overlap between the question and each section.
4. **Rulebook priority:** If multiple documents match the same topic, the **official rulebook PDF** is placed first and clearly marked as authoritative (`REQ-2`).
5. **Minimum match check:** If not enough meaningful words match, the search returns **"no match"** rather than forcing an unrelated section. This protects against guessing and hands off safely to the fallback message.
6. **Updating documents:** College office staff replace the file(s) in `data/` and restart the Flask app so only the latest approved documents are loaded.

---

## 5. Gemini integration

- **Reuses `ask_gemini.py`:** Calls the existing Gemini Interactions API endpoint (`https://generativelanguage.googleapis.com/v1beta/interactions`) using `GEMINI_API_KEY` and `GEMINI_MODEL` (defaulting to `gemini-3.5-flash-lite`) from `.env`, keeping `"store": False`.
- **Only called when search finds a match:** Keeps responses faster, safer, and grounded.
- **Strict instructions sent with every question:**
  - Reply in simple English only.
  - Use **only** the retrieved document section(s) provided. Never use outside knowledge and never invent rules.
  - If the official rulebook and FAQ disagree, follow the **official rulebook**.
  - Do **not** give personal advice or make decisions about exceptions or approvals.
  - If the provided text does not clearly answer the question, reply exactly:  
    `"I do not know. Please contact the college office."`
  - Keep the reply brief and clear.
- **Source label displayed:** Whenever an answer comes from a matched section (and is not the fallback reply), Flask shows the source filename and section/page label beneath the answer so users can double-check it (`REQ-1`).
- **Speed target:** Sending only the top matched section(s) to `gemini-3.5-flash-lite` helps responses finish within 10 seconds under normal conditions (`REQ-6`).

---

## 6. AI failure handling

- **No matching section:** Skip `ask_gemini.py` completely and immediately reply: `"I do not know. Please contact the college office."` (`REQ-3`).
- **Do not crash the web server:** The current standalone `ask_gemini.py` script calls `sys.exit(...)` when the API key is missing or Gemini returns an error. When integrated into Flask (`U3`/`U4`), it must return or raise a safe error to `app.py` instead of exiting the server.
- **Timeout under 10 seconds:** Lower the current `timeout=30` in `ask_gemini.py` to roughly **7–8 seconds** **[Assumed]** so the full request finishes inside the 10-second requirement (`REQ-6`).
- **API error / missing key / empty reply / timeout:** Flask catches the failure and shows `"I do not know. Please contact the college office."` **[Assumed]** instead of a broken page.
- **Privacy in errors:** Never display stack traces, raw Gemini error responses, API keys, or personal information to users (`REQ-4`).

---

## 7. Design decisions

- **No database:** Keeping documents as files in `data/` and loading them into memory makes the app simpler to build, run, and update, and avoids creating a database that could store student information.
- **Reuse `ask_gemini.py`:** Keeps one single place for Gemini API logic, `.env` configuration, and `"store": False`, avoiding duplicate AI code.
- **Keep `data/faq.md` for now, plan for approved PDFs:** Allows building and testing `U1`–`U4` immediately while keeping a clear path to add `data/college_faq.pdf` and `data/official_rulebook.pdf` when available.
- **Simple word matching before AI:** Beginner-friendly, easy to test and debug, and aligns directly with `U2` and `U3`.
- **Official rulebook priority built into both search and AI instructions:** Directly satisfies `REQ-2`.
- **Direct fallback when search finds no match:** Reduces invented answers, lowers API usage, and improves response speed (`REQ-3`, `REQ-6`).
- **Plain Flask form submission, single responsive page, no login:** Directly satisfies `REQ-4` (no login, no personal data) and `REQ-5` (mobile and computer access) with minimal moving parts.
- **Chat message storage kept undecided:** `"store": False` is already set in the existing `ask_gemini.py`, and no database or chat log files are included in this design, keeping the open note from `docs/requirements.md` intact.

---

## 8. Remaining assumptions

- **[Assumed]** Input checks block blank questions, trim extra spaces, and apply a sensible maximum question length.
- **[Assumed]** Screen widths of 375 px (mobile) and 1280 px (computer) represent typical user devices.
- **[Assumed]** Once the approved PDFs are added for real student use, the made-up sample `data/faq.md` will be excluded or removed so answers come only from approved documents (`REQ-1`).
- **[Assumed]** The approved FAQ PDF and official rulebook PDF will contain selectable, readable text (not scanned image-only pages).
- **[Assumed]** While both sample and approved documents might exist during testing, priority is `Official Rulebook = High`, `Approved FAQ = Normal`, and `Sample faq.md = Low/Test only`.
- **[Assumed]** The Gemini request timeout in `ask_gemini.py` will be lowered from 30 seconds to about 7–8 seconds so total response time stays within 10 seconds (`REQ-6`).
- **[Assumed]** AI errors, missing keys, empty replies, and timeouts show `"I do not know. Please contact the college office."` with no raw technical details.
- **Open note (undecided):** Chat message storage and retention remain undecided.
