# TypeWise – AI-Based Typing Practice & Student Performance Analytics

**TypeWise** is an AI-powered typing practice and student performance analytics platform built using Python and Streamlit. It helps students improve their typing speed, accuracy, and productivity through interactive typing tests, AI-generated passages, PDF-based practice, and performance analytics.

🌐 **Live Demo:** [Try TypeWise](https://typing-practice-website-seh3gpwmudhhxnnpo6ztuw.streamlit.app/)

## Features

### Student Features
- Student registration and login with bcrypt password hashing.
- Secure authentication and role-based access.
- English passage library with difficulty selection.
- Timed typing practice.
- PDF text extraction and typing practice.
- Optional AI-generated typing passages using Google Gemini.
- WPM (Words Per Minute) calculation.
- Typing accuracy and completion percentage.
- Character-level mistake calculations.
- Personal typing history and performance analytics.
- Progress tracking and leaderboard.
- Daily goals and achievement milestones.
- CSV history export.
- Student performance PDF report.

### Admin Features
- Separate administrator login.
- Admin dashboard with student statistics.
- Total students and typing test statistics.
- Average WPM and accuracy analysis.
- Student account management.
- Activate or deactivate student accounts.
- Student performance overview.
- Export typing analytics as CSV.

### Database Features
- PostgreSQL database integration using Supabase.
- Relational database structure.
- Primary keys and foreign key constraints.
- Database indexes and constraints.
- Student performance view.
- Persistent storage of student accounts, passages, settings, and typing results.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| Database | PostgreSQL |
| Database Hosting | Supabase |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly |
| AI Integration | Google Gemini API |
| PDF Processing | PDFPlumber |
| PDF Reports | ReportLab |
| Authentication | Bcrypt |
| Deployment | Streamlit Community Cloud |
| Version Control | Git and GitHub |

## How TypeWise Works

1. Students register or sign in to their accounts.
2. Students choose a typing practice mode.
3. They select the passage, difficulty, and time limit.
4. Students complete the typing test.
5. The application calculates typing speed, accuracy, and mistakes.
6. Results are saved in the PostgreSQL database.
7. Students can view their typing history and performance analytics.
8. Administrators can monitor student activity and export reports.

## Typing Practice Modes

- **Standard Practice:** Practice using available English passages.
- **AI Practice:** Generate typing passages based on a selected topic and difficulty using Google Gemini.
- **PDF Practice:** Upload a text-based PDF and practise typing extracted content.

## Important Implementation Notes

- Typing tests use standard Streamlit widgets. Students start the test, type alongside the reference passage, and submit their results.
- Corrected mistakes and per-key weakness are not reliably captured by the standard text area. Corrected mistakes are stored as zero and key-level analytics are not shown.
- OCR for scanned PDFs, password-reset email delivery, certificate generation, sound playback, pause/resume, and a full daily challenge scheduler are not included.
- The dashboard displays actual saved database records.
- AI passage generation requires a valid Gemini API key.
- Core non-AI practice features can work without a Gemini API key.
- PDF and AI practice use the same timed typing component as standard practice.

## Project Structure

```text
TypeWise/
│
├── app.py
├── database.py
├── config.py
├── create_admin.py
├── requirements.txt
│
├── modules/
│   ├── authentication.py
│   ├── calculations.py
│   ├── typing_engine.py
│   ├── typing_ui.py
│   ├── ai_generator.py
│   └── ui.py
│
├── views/
│   ├── admin_dashboard.py
│   ├── ai_practice.py
│   ├── pdf_practice.py
│   ├── profile.py
│   └── ...
│
├── sql/
│   ├── schema.sql
│   ├── sample_passages.sql
│   └── analytics_queries.sql
│
├── .streamlit/
│   └── config.toml
│
└── README.md
```

## Database Configuration – Supabase PostgreSQL

TypeWise uses **Supabase PostgreSQL** as its database.

The application connects to PostgreSQL through `psycopg2-binary`.

### Required Database Settings

Create a Supabase project and configure its PostgreSQL connection using the Session Pooler credentials.

Add the following configuration to `.streamlit/secrets.toml`:

```toml
[postgres]
host = "YOUR_SUPABASE_POOLER_HOST"
port = 5432
user = "YOUR_SUPABASE_USER"
password = "YOUR_SUPABASE_PASSWORD"
dbname = "postgres"
sslmode = "require"
```

Replace the placeholder values with your actual Supabase credentials.

**Important:** Never upload your actual database password, API keys, or `secrets.toml` file to GitHub.

The database schema must be created in Supabase PostgreSQL before running the application.

## Local Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PJDesale/Typing-Practice-Website.git
```

### 2. Navigate to the Project Folder

```bash
cd Typing-Practice-Website
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Configure PostgreSQL

- Create a Supabase PostgreSQL project.
- Configure the database schema and required tables.
- Get the Session Pooler connection credentials.
- Create `.streamlit/secrets.toml`.
- Add the PostgreSQL configuration shown above.

### 7. Configure Gemini API (Optional)

Add your Gemini API key to `.streamlit/secrets.toml`:

```toml
[gemini]
api_key = "YOUR_GEMINI_API_KEY"
```

AI Practice requires a valid Gemini API key. Other core practice features do not require AI generation.

### 8. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Deployment – Streamlit Community Cloud

TypeWise is deployed using Streamlit Community Cloud.

**Live Application:** [Open TypeWise](https://typing-practice-website-seh3gpwmudhhxnnpo6ztuw.streamlit.app/)

### Deployment Configuration

| Setting | Value |
|---|---|
| Platform | Streamlit Community Cloud |
| GitHub Repository | PJDesale/Typing-Practice-Website |
| Branch | main |
| Main File | app.py |
| Database | Supabase PostgreSQL |

### Deployment Steps

1. Push the project code to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub account.
4. Select the TypeWise repository.
5. Select the `main` branch.
6. Set the main file path to `app.py`.
7. Add PostgreSQL and Gemini credentials under Advanced Settings → Secrets.
8. Deploy the application.

## Security

- Passwords are hashed using bcrypt.
- Database credentials are stored in Streamlit Secrets.
- API keys are not included in public source code.
- `.streamlit/secrets.toml` is excluded through `.gitignore`.
- Student and administrator access is role-based.

## Future Enhancements

- Advanced typing behaviour analytics.
- Improved corrected-mistake tracking.
- Per-key typing performance analysis.
- Password reset through email.
- Certificate generation.
- OCR support for scanned PDFs.
- Additional practice challenges.
- Enhanced student progress visualization.

## GitHub Repository

**Source Code:** [TypeWise – GitHub](https://github.com/PJDesale/Typing-Practice-Website)

**Live Demo:** [TypeWise – Streamlit App](https://typing-practice-website-seh3gpwmudhhxnnpo6ztuw.streamlit.app/)

## Author

**Purva Desale**

Data Analytics & Python Project

---

⭐ If you find this project useful, consider giving the repository a star!
