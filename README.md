# SkillSync — AI Career Advisor
### BCA Final Year Project Report

---

## Abstract

SkillSync is a web-based AI Career Advisor application built using Python Flask, SQLite, and
Bootstrap 5. The system enables users to input their technical skills, select career interests,
and receive real-time analysis of their career readiness. Using a rule-based matching algorithm,
SkillSync computes a **Job Readiness Score** (matched skills ÷ required skills × 100) for each
target career and generates a phased **Learning Roadmap** to bridge skill gaps. Additional
features include a Resume Analyzer with ATS scoring, an AI Career Chatbot (rule-based NLP),
salary prediction, and personalized learning resource recommendations.

---

## Problem Statement

Students and early-career professionals face three core challenges:
1. **Skill Blindspot** — They don't know which skills are required for their target career.
2. **Information Overload** — The internet has millions of learning resources but no personalized path.
3. **No Feedback Loop** — There's no tool to objectively measure "am I ready for this job?"

SkillSync solves all three by comparing user skills against curated career datasets, quantifying
readiness, and generating a structured learning roadmap.

---

## Project Structure

```
SkillSync/
├── app.py              # Main Flask app — routes, auth, API endpoints
├── analyzer.py         # Core logic: skill gap, recommendations, chatbot, salary
├── career_data.py      # Career dataset, learning resources, salary data
├── requirements.txt    # Python dependencies (only Flask needed!)
├── instance/
│   └── skillsync.db    # SQLite database (auto-created on first run)
├── templates/
│   ├── base.html       # Base layout with sidebar, chatbot, flash messages
│   ├── index.html      # Landing page (public)
│   ├── login.html      # Login form
│   ├── register.html   # Registration form
│   ├── dashboard.html  # Main user dashboard
│   ├── skills.html     # Skills & interests management
│   ├── analysis.html   # Skill gap analysis with charts
│   ├── roadmap.html    # Learning roadmap per career
│   └── resume.html     # Resume text analyzer
└── static/             # CSS, JS, images (empty — all styles inline)
```

---

## How to Run

```bash
# 1. Navigate to project folder
cd SkillSync

# 2. Install Flask
pip install flask

# 3. Run the app
python app.py

# 4. Open browser at:
#    http://127.0.0.1:5000
```

---

## Technologies Used

| Layer      | Technology          | Purpose                        |
|------------|---------------------|--------------------------------|
| Backend    | Python 3.x          | Programming language           |
| Framework  | Flask 3.x           | Web framework / routing        |
| Database   | SQLite3             | User data storage              |
| Frontend   | HTML5, CSS3, JS     | UI structure and behavior      |
| CSS Lib    | Bootstrap 5.3       | Responsive grid & utilities    |
| Charts     | Chart.js 4.4        | Data visualization             |
| Fonts      | Google Fonts        | Syne (headings), Outfit (body) |
| Icons      | Bootstrap Icons     | UI icons throughout the app    |

---

## Database Schema (Viva Notes)

```sql
-- 4 tables total

users           -- Registration info (id, name, email, hashed_password)
user_skills     -- Skills per user (id, user_id FK, skill, level)
user_interests  -- Career interests per user (id, user_id FK, career)
analysis_history -- Saved analysis snapshots as JSON (id, user_id FK, snapshot)
```

---

## Core Formula

```
Job Readiness Score = (Matched Skills / Total Required Skills) × 100
```

Implementation in `analyzer.py`:
```python
required = set(required_skills)
user_set = set(user_skills)
matched  = required & user_set   # Set INTERSECTION
readiness = (len(matched) / len(required)) * 100
```

---

## Career Dataset (5 Careers)

1. **Data Scientist** — Python, ML, Stats, SQL, TensorFlow, Pandas, NumPy...
2. **Web Developer** — HTML, CSS, JavaScript, React, Node.js, Git, REST API...
3. **Cyber Security Analyst** — Networking, Linux, Ethical Hacking, Cryptography...
4. **Software Engineer** — Python, Java, DSA, OOP, Git, System Design...
5. **UI/UX Designer** — Figma, Adobe XD, User Research, Wireframing...

---

## Module Descriptions (for Viva)

### app.py
- Flask application factory with `init_db()` for schema creation
- Route handlers: `/`, `/register`, `/login`, `/logout`, `/dashboard`, `/skills`, `/analysis`, `/roadmap`, `/resume`
- API endpoints: `/api/chat` (chatbot), `/api/salary` (salary prediction)
- Session-based authentication using `flask.session`
- Password hashing using SHA-256 (`hashlib`)

### analyzer.py
- `analyze_skill_gap()` — Set intersection to find matched/missing skills
- `get_career_recommendations()` — Scores all 5 careers + interest/core bonuses
- `generate_roadmap()` — Phases skills into Foundation → Intermediate → Advanced
- `analyze_resume_text()` — Regex + keyword matching on plain text
- `get_ai_career_advice()` — Pattern-matching chatbot with 8+ intents
- `predict_salary()` — Tier-based salary lookup (entry/mid/senior)

### career_data.py
- `CAREER_DATASET` — 5 careers with required_skills, icons, colors, difficulty
- `LEARNING_RESOURCES` — Free/paid courses + certifications per career
- `SALARY_DATA` — India LPA + Global USD salary ranges + top companies

---

## Security Features
- Passwords stored as SHA-256 hashes (never plaintext)
- Session-based auth with `app.secret_key = os.urandom(24)`
- SQLite parameterized queries (prevents SQL injection)
- CSRF-safe (POST forms + session validation)

---

## Future Enhancements
1. Integrate OpenAI GPT-4 API for smarter chatbot responses
2. LinkedIn OAuth login
3. Resume PDF upload and parsing (PyPDF2/pdfplumber)
4. Email notifications for learning reminders
5. Admin dashboard for managing career datasets
6. Export roadmap as PDF

---

*SkillSync — BCA Final Year Project | AI Career Advisor*
