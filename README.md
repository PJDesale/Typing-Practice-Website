# TypeWise – AI-Based Typing Practice & Student Performance Analytics

A local Streamlit + MySQL application for student typing practice and database-backed performance analytics.

## Features included
- Student registration/login with bcrypt password hashing; separate admin login and role checks.
- MySQL schema with foreign keys, indexes, constraints, timestamps and a student-performance view.
- English passage library, difficulty selection and timed practice workflow.
- PDF text extraction and practice record storage.
- Optional Gemini passage generation (app remains usable without an API key).
- WPM, accuracy, completion and character-level mistake calculations.
- Personal history, Plotly analytics, leaderboard, goals, achievement milestones.
- Admin overview, student activation/deactivation, CSV export.
- ReportLab student PDF report and CSV history export.

## Important implementation notes
This is a complete runnable starter application, but a few advanced requirements are intentionally identified as limitations rather than represented as complete:
- Typing tests use normal Streamlit widgets: press Start Test (timer starts), type in the box next to the reference passage, press Submit Test. The result appears immediately and is saved to MySQL. A big countdown stays visible while you scroll.
- Corrected mistakes and per-key weakness are not reliably captured by the standard text area; corrected_mistakes is stored as zero and key-level analytics are not shown.
- OCR for scanned PDFs, password-reset email delivery, certificate generation, sound playback, pause/resume and a full daily challenge scheduler are not included.
- The dashboard reports actual saved MySQL records only. Empty states are shown when no records exist.
- AI passage generation requires a Gemini API key. All core non-AI functions work without it.
- PDF and AI practice use the same timed typing component as Start Typing.

## Workflow
Home page (introduction) -> student: Sign up, then Sign in -> choose time limit, backspace and key sound on the test page -> submit -> score, time taken and mistakes in red. Administrators use a separate Administrator sign in on the home page (accounts are created with `python create_admin.py`).
The app is English only; older Marathi rows in the database are ignored.

## Project layout
- `app.py` – router, sidebar navigation. `views/` – one file per screen (the old `pages/` folder was renamed so Streamlit does not add its own automatic navigation; delete any old `pages/` folder).
- `modules/ui.py` – theme and shared UI helpers. `.streamlit/config.toml` – light theme colours.

## Windows setup (VS Code / PowerShell)
1. Install Python 3.10+ and MySQL Server. Open this folder in VS Code.
2. Create a virtual environment:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install packages:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
4. In MySQL Workbench, open `sql/schema.sql` and execute it. Then execute `sql/sample_passages.sql`.
5. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and enter your local MySQL username/password. Keep this file private; it is ignored by Git.
6. Create an administrator from the activated terminal:
   ```powershell
   python create_admin.py
   ```
7. Start the app:
   ```powershell
   streamlit run app.py
   ```

## MySQL configuration
For a local MySQL installation, typical values are host `localhost`, port `3306`, user `root`, your own MySQL password, and database `typing_analytics_db`. Never paste your actual password into public source code or GitHub.

## Gemini (optional)
Add your Gemini API key in `.streamlit/secrets.toml` under `[gemini]`. The AI Practice page displays a clear error if the key is absent or invalid. Never commit secrets.

## SQL portfolio material
- `sql/schema.sql`: normalized schema, constraints, indexes and view.
- `sql/sample_passages.sql`: starter practice passages.
- `sql/analytics_queries.sql`: analytical SQL examples including joins, aggregates, HAVING, subqueries and view use.

## Run tests / troubleshooting
- `ModuleNotFoundError`: activate `.venv` and run `pip install -r requirements.txt`.
- MySQL access denied: confirm MySQL service is running and credentials in secrets are correct.
- Unknown database: execute `schema.sql` in Workbench.
- Empty dashboard: create a student, sign in and complete practice tests.
- Gemini unavailable: verify `[gemini] api_key`; AI is optional.
  Writing

🌐 Live Demo
🚀 Try TypeWise Live: Click Here to Open TypeWise

Experience the AI-powered typing practice platform with real-time typing performance analytics.
