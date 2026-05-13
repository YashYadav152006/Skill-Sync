"""
SkillSync — AI Career Advisor  |  app.py
BCA Final Year Project
Flask routes, SQLite auth, API endpoints.
"""
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import sqlite3, hashlib, os, json
from datetime import datetime
from career_data import CAREER_DATASET, LEARNING_RESOURCES, SALARY_DATA
from analyzer import (analyze_skill_gap, get_career_recommendations,
                      generate_roadmap, analyze_resume_text,
                      get_ai_career_advice, predict_salary)

app = Flask(__name__)
app.secret_key = os.urandom(24)
DATABASE = 'instance/skillsync.db'

# ── DB helpers ────────────────────────────────────────────────────────────────
def get_db():
    c = sqlite3.connect(DATABASE)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    os.makedirs('instance', exist_ok=True)
    with get_db() as db:
        db.executescript('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL, email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL, created_at TEXT DEFAULT (datetime('now'))
            );
            CREATE TABLE IF NOT EXISTS user_skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL, skill TEXT NOT NULL, level TEXT DEFAULT 'Beginner',
                FOREIGN KEY(user_id) REFERENCES users(id)
            );
            CREATE TABLE IF NOT EXISTS user_interests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL, career TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id)
            );
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL, snapshot TEXT NOT NULL,
                created_at TEXT DEFAULT (datetime('now')),
                FOREIGN KEY(user_id) REFERENCES users(id)
            );
        ''')

def hash_pw(pw): return hashlib.sha256(pw.encode()).hexdigest()

def current_user():
    if 'user_id' not in session: return None
    with get_db() as db:
        return db.execute('SELECT * FROM users WHERE id=?',(session['user_id'],)).fetchone()

# ── Public routes ─────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return redirect(url_for('dashboard')) if 'user_id' in session else render_template('index.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name,email,pw = request.form['name'].strip(), request.form['email'].strip().lower(), request.form['password']
        if not all([name,email,pw]): flash('All fields required.','error'); return render_template('register.html')
        if len(pw)<6: flash('Password must be ≥ 6 characters.','error'); return render_template('register.html')
        try:
            with get_db() as db:
                db.execute('INSERT INTO users(name,email,password) VALUES(?,?,?)',(name,email,hash_pw(pw)))
            flash('Account created! Please log in.','success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Email already registered.','error')
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email,pw = request.form['email'].strip().lower(), request.form['password']
        with get_db() as db:
            user = db.execute('SELECT * FROM users WHERE email=? AND password=?',(email,hash_pw(pw))).fetchone()
        if user:
            session['user_id'] = user['id']; session['user_name'] = user['name']
            flash(f"Welcome back, {user['name']}! 🚀",'success')
            return redirect(url_for('dashboard'))
        flash('Invalid email or password.','error')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear(); flash('Logged out successfully.','info'); return redirect(url_for('index'))

# ── Dashboard ─────────────────────────────────────────────────────────────────
@app.route('/dashboard')
def dashboard():
    user = current_user()
    if not user: return redirect(url_for('login'))
    uid = user['id']
    with get_db() as db:
        skills    = db.execute('SELECT * FROM user_skills WHERE user_id=?',(uid,)).fetchall()
        interests = [r['career'] for r in db.execute('SELECT career FROM user_interests WHERE user_id=?',(uid,)).fetchall()]
    skill_names = [s['skill'] for s in skills]
    recs = get_career_recommendations(skill_names, interests)
    top_readiness = recs[0]['readiness'] if recs else 0
    return render_template('dashboard.html', user=user, skills=skills, interests=interests,
                           recommendations=recs[:3], top_readiness=top_readiness,
                           skill_count=len(skill_names), salary_data=SALARY_DATA)

# ── Skills ────────────────────────────────────────────────────────────────────
@app.route('/skills', methods=['GET','POST'])
def skills():
    user = current_user()
    if not user: return redirect(url_for('login'))
    uid = user['id']
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            skill = request.form.get('skill','').strip().title()
            level = request.form.get('level','Beginner')
            if skill:
                with get_db() as db:
                    if not db.execute('SELECT id FROM user_skills WHERE user_id=? AND skill=?',(uid,skill)).fetchone():
                        db.execute('INSERT INTO user_skills(user_id,skill,level) VALUES(?,?,?)',(uid,skill,level))
                        flash(f'✅ Skill "{skill}" added!','success')
                    else: flash(f'"{skill}" already in your skills.','warning')
        elif action == 'delete':
            with get_db() as db:
                db.execute('DELETE FROM user_skills WHERE id=? AND user_id=?',(request.form.get('skill_id'),uid))
            flash('Skill removed.','info')
        elif action == 'update_interests':
            selected = request.form.getlist('interests')
            with get_db() as db:
                db.execute('DELETE FROM user_interests WHERE user_id=?',(uid,))
                for c in selected:
                    db.execute('INSERT INTO user_interests(user_id,career) VALUES(?,?)',(uid,c))
            flash('✅ Career interests updated!','success')
        return redirect(url_for('skills'))
    with get_db() as db:
        user_skills = db.execute('SELECT * FROM user_skills WHERE user_id=?',(uid,)).fetchall()
        interests   = [r['career'] for r in db.execute('SELECT career FROM user_interests WHERE user_id=?',(uid,)).fetchall()]
    all_skills = sorted({s for d in CAREER_DATASET.values() for s in d['required_skills']})
    return render_template('skills.html', user=user, user_skills=user_skills,
                           interests=interests, all_careers=list(CAREER_DATASET.keys()),
                           suggested_skills=all_skills, career_dataset=CAREER_DATASET)

# ── Analysis ──────────────────────────────────────────────────────────────────
@app.route('/analysis')
def analysis():
    user = current_user()
    if not user: return redirect(url_for('login'))
    uid = user['id']
    with get_db() as db:
        skills    = [r['skill'] for r in db.execute('SELECT skill FROM user_skills WHERE user_id=?',(uid,)).fetchall()]
        interests = [r['career'] for r in db.execute('SELECT career FROM user_interests WHERE user_id=?',(uid,)).fetchall()]
    recs = get_career_recommendations(skills, interests)
    target_careers = interests if interests else list(CAREER_DATASET.keys())[:3]
    gap_data = {c: analyze_skill_gap(skills, c) for c in target_careers}
    snapshot = json.dumps({'skills':skills,'interests':interests,'timestamp':datetime.now().isoformat()})
    with get_db() as db:
        db.execute('INSERT INTO analysis_history(user_id,snapshot) VALUES(?,?)',(uid,snapshot))
    return render_template('analysis.html', user=user, skills=skills, interests=interests,
                           recommendations=recs, gap_data=gap_data, career_dataset=CAREER_DATASET)

# ── Roadmap ───────────────────────────────────────────────────────────────────
@app.route('/roadmap')
@app.route('/roadmap/<path:career>')
def roadmap(career=None):
    user = current_user()
    if not user: return redirect(url_for('login'))
    uid = user['id']
    with get_db() as db:
        skills    = [r['skill'] for r in db.execute('SELECT skill FROM user_skills WHERE user_id=?',(uid,)).fetchall()]
        interests = [r['career'] for r in db.execute('SELECT career FROM user_interests WHERE user_id=?',(uid,)).fetchall()]
    if not career: career = interests[0] if interests else list(CAREER_DATASET.keys())[0]
    return render_template('roadmap.html', user=user, career=career,
                           roadmap=generate_roadmap(skills, career),
                           resources=LEARNING_RESOURCES.get(career,{}),
                           salary=SALARY_DATA.get(career,{}),
                           gap=analyze_skill_gap(skills, career),
                           all_careers=list(CAREER_DATASET.keys()),
                           interests=interests, career_dataset=CAREER_DATASET)

# ── Resume ────────────────────────────────────────────────────────────────────
@app.route('/resume', methods=['GET','POST'])
def resume():
    user = current_user()
    if not user: return redirect(url_for('login'))
    result = None
    if request.method == 'POST':
        text = request.form.get('resume_text','').strip()
        if text:
            result = analyze_resume_text(text)
            uid = user['id']
            added = 0
            with get_db() as db:
                for skill in result['detected_skills']:
                    if not db.execute('SELECT id FROM user_skills WHERE user_id=? AND skill=?',(uid,skill)).fetchone():
                        db.execute('INSERT INTO user_skills(user_id,skill,level) VALUES(?,?,?)',(uid,skill,'Intermediate'))
                        added += 1
            if added: flash(f'✅ {added} skills auto-imported from your resume!','success')
        else: flash('Please paste resume text.','error')
    return render_template('resume.html', user=user, result=result)

# ── APIs ──────────────────────────────────────────────────────────────────────
@app.route('/api/chat', methods=['POST'])
def chat():
    user = current_user()
    if not user: return jsonify({'error':'Unauthorized'}), 401
    data = request.get_json(); msg = data.get('message','').strip()
    if not msg: return jsonify({'error':'Empty'}), 400
    uid = user['id']
    with get_db() as db:
        skills    = [r['skill'] for r in db.execute('SELECT skill FROM user_skills WHERE user_id=?',(uid,)).fetchall()]
        interests = [r['career'] for r in db.execute('SELECT career FROM user_interests WHERE user_id=?',(uid,)).fetchall()]
    return jsonify({'reply': get_ai_career_advice(msg, skills, interests, user['name'])})

@app.route('/api/salary', methods=['POST'])
def salary_api():
    d = request.get_json()
    return jsonify(predict_salary(d.get('career',''), int(d.get('skill_count',0))))

@app.route('/api/quick_stats')
def quick_stats():
    user = current_user()
    if not user: return jsonify({'error':'Unauthorized'}), 401
    uid = user['id']
    with get_db() as db:
        skills    = [r['skill'] for r in db.execute('SELECT skill FROM user_skills WHERE user_id=?',(uid,)).fetchall()]
        interests = [r['career'] for r in db.execute('SELECT career FROM user_interests WHERE user_id=?',(uid,)).fetchall()]
    recs = get_career_recommendations(skills, interests)
    return jsonify({'skill_count': len(skills), 'top_career': recs[0]['career'] if recs else None,
                    'top_readiness': recs[0]['readiness'] if recs else 0})

if __name__ == '__main__':
    init_db(); app.run(debug=True, port=5000)
