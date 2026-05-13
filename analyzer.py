"""
analyzer.py — SkillSync Core Analysis Engine
BCA Viva: Contains all business logic — skill gap (set theory), recommendations,
roadmap generator, resume parser (regex/NLP-lite), chatbot (rule-based), salary predictor.
"""

import re
from career_data import CAREER_DATASET, LEARNING_RESOURCES, SALARY_DATA


# ─── 1. SKILL GAP ANALYSIS ────────────────────────────────────────────────────

def analyze_skill_gap(user_skills: list, career: str) -> dict:
    """Set-theory skill gap: Readiness = matched/total * 100"""
    if career not in CAREER_DATASET:
        return {}
    info     = CAREER_DATASET[career]
    required = set(s.lower() for s in info['required_skills'])
    user_set = set(s.lower() for s in user_skills)
    core     = set(s.lower() for s in info.get('core_skills', []))
    matched  = required & user_set
    missing  = required - user_set
    readiness = round(len(matched) / len(required) * 100, 1) if required else 0
    priority  = sorted(missing, key=lambda s: (0 if s in core else 1, s))[:6]

    def restore(skill_set):
        return [s for s in info['required_skills'] if s.lower() in skill_set]

    return {
        'career': career,
        'matched_skills':   restore(matched),
        'missing_skills':   restore(missing),
        'priority_missing': restore(set(priority)),
        'total_required':   len(required),
        'total_matched':    len(matched),
        'readiness':        readiness,
        'career_info':      info
    }


# ─── 2. CAREER RECOMMENDATIONS ───────────────────────────────────────────────

def get_career_recommendations(user_skills: list, interests: list = None) -> list:
    recs = []
    for name, data in CAREER_DATASET.items():
        gap   = analyze_skill_gap(user_skills, name)
        score = gap['readiness']
        interest_bonus = 10 if (interests and name in interests) else 0
        user_set  = set(s.lower() for s in user_skills)
        core_set  = set(s.lower() for s in data.get('core_skills', []))
        core_bonus = 5 if core_set and core_set.issubset(user_set) else 0
        final = min(score + interest_bonus + core_bonus, 100)
        recs.append({
            'career': name, 'readiness': score, 'final_score': round(final, 1),
            'matched': gap['total_matched'], 'total_required': gap['total_required'],
            'missing_count': len(gap['missing_skills']),
            'top_missing': gap['priority_missing'][:3],
            'description': data['description'], 'icon': data['icon'], 'color': data['color'],
            'demand': data['demand'], 'is_interest': bool(interests and name in interests)
        })
    return sorted(recs, key=lambda x: x['final_score'], reverse=True)


def calculate_readiness_score(user_skills: list, career: str) -> float:
    return analyze_skill_gap(user_skills, career).get('readiness', 0)


# ─── 3. ROADMAP GENERATOR ────────────────────────────────────────────────────

def generate_roadmap(user_skills: list, career: str) -> dict:
    if career not in CAREER_DATASET:
        return {}
    gap   = analyze_skill_gap(user_skills, career)
    info  = CAREER_DATASET[career]
    core  = set(s.lower() for s in info.get('core_skills', []))
    total = len(info['required_skills'])
    missing = gap['missing_skills']
    p1, p2, p3 = [], [], []
    for i, skill in enumerate(missing):
        if skill.lower() in core:
            p1.append(skill)
        elif i < total * 0.55:
            p2.append(skill)
        else:
            p3.append(skill)
    return {
        'career': career, 'readiness': gap['readiness'],
        'completed': gap['matched_skills'],
        'phases': [
            {'number':1,'title':'Foundation','duration':'0 – 3 months','skills':p1,'color':'#FF6B6B','weeks_each':2,'description':'Core skills every employer expects.'},
            {'number':2,'title':'Skill Building','duration':'3 – 6 months','skills':p2,'color':'#FFD93D','weeks_each':3,'description':'Intermediate competencies to expand your toolkit.'},
            {'number':3,'title':'Advanced Mastery','duration':'6 – 12 months','skills':p3,'color':'#6C63FF','weeks_each':4,'description':'Specialist skills to make you stand out.'},
        ],
        'total_weeks': len(p1)*2 + len(p2)*3 + len(p3)*4,
        'resources': LEARNING_RESOURCES.get(career, {})
    }


# ─── 4. RESUME ANALYZER ──────────────────────────────────────────────────────

SKILL_KEYWORDS = [
    "python","java","javascript","typescript","c++","c#","r","go","rust","kotlin","swift","php","ruby","scala","matlab",
    "html","css","react","angular","vue","node.js","express.js","bootstrap","tailwind","django","flask","fastapi","next.js",
    "machine learning","deep learning","tensorflow","pytorch","scikit-learn","pandas","numpy","matplotlib","seaborn",
    "nlp","computer vision","data analysis","big data","spark","hadoop","feature engineering","data visualization","statistics",
    "sql","mysql","postgresql","mongodb","redis","sqlite","elasticsearch","firebase",
    "aws","azure","gcp","docker","kubernetes","ci/cd","jenkins","terraform","git","linux","bash","microservices",
    "ethical hacking","penetration testing","cryptography","firewalls","networking","wireshark","metasploit","siem","risk assessment","incident response",
    "figma","adobe xd","sketch","wireframing","prototyping","user research","usability testing","design systems","typography","color theory",
    "data structures","algorithms","object-oriented programming","system design","rest api","agile","testing","design patterns",
]

def analyze_resume_text(text: str) -> dict:
    tl = text.lower()
    detected = []
    for skill in SKILL_KEYWORDS:
        if re.search(r'\b' + re.escape(skill) + r'\b', tl):
            detected.append(skill.title())

    exp_years = 0
    for pat in [r'(\d+)\+?\s*years?\s+of\s+experience',r'(\d+)\+?\s*years?\s+experience',r'experience\s+of\s+(\d+)\+?\s*years?']:
        m = re.search(pat, tl)
        if m: exp_years = int(m.group(1)); break

    has_edu   = any(w in tl for w in ['bachelor','master','bca','btech','mca','degree','university','college'])
    has_proj  = any(w in tl for w in ['project','built','developed','created','implemented'])
    has_cert  = any(w in tl for w in ['certified','certification','certificate','aws','google','microsoft'])
    has_gh    = 'github' in tl
    has_li    = 'linkedin' in tl
    wc        = len(text.split())

    score  = min(len(detected)*3, 40)
    score += 15 if has_edu  else 0
    score += 15 if has_proj else 0
    score += 10 if has_cert else 0
    score += 5  if has_gh   else 0
    score += 5  if has_li   else 0
    score += min(exp_years*3, 10)
    strength = min(score, 100)

    suggestions = []
    if not has_gh  : suggestions.append("Add a GitHub profile link to showcase your projects.")
    if not has_li  : suggestions.append("Include your LinkedIn profile URL.")
    if not has_proj: suggestions.append("Add a Projects section with tech stack details.")
    if not has_cert: suggestions.append("Mention any certifications or online courses completed.")
    if wc < 200    : suggestions.append("Resume is too short — aim for 400–600 words for freshers.")
    if len(detected)<5: suggestions.append("List more technical skills; recruiters scan for keywords.")

    best_career, best_score = None, 0
    for cn in CAREER_DATASET:
        r = analyze_skill_gap(detected, cn)['readiness']
        if r > best_score: best_score, best_career = r, cn

    return {
        'detected_skills': detected, 'skill_count': len(detected),
        'experience_years': exp_years, 'has_education': has_edu,
        'has_projects': has_proj, 'has_certif': has_cert,
        'strength_score': strength, 'suggestions': suggestions,
        'best_career': best_career, 'best_match_score': round(best_score, 1),
        'word_count': wc
    }


# ─── 5. AI CHATBOT (Rule-Based NLP) ──────────────────────────────────────────

def get_ai_career_advice(message: str, user_skills: list, interests: list, user_name: str) -> str:
    msg  = message.lower().strip()
    name = user_name.split()[0]

    if any(w in msg for w in ['hello','hi','hey','namaste','good morning','good evening','howdy']):
        return (f"Hey **{name}**! 👋 I'm **SkillBot**, your AI career advisor.\n\n"
                f"You have **{len(user_skills)} skill(s)** in your profile. Ask me about:\n"
                "• 💰 Salaries • 🎯 Skill gaps • 🗺️ Roadmaps • 📄 Resume tips • 💼 Interviews")

    if any(w in msg for w in ['salary','pay','earn','income','lpa','package','ctc']):
        career = interests[0] if interests else 'Software Engineer'
        sal = SALARY_DATA.get(career, {})
        india = sal.get('india_lpa', {})
        return (f"💰 **Salary for {career} in India:**\n\n"
                f"• **Entry Level:** ₹{india.get('entry','N/A')} LPA\n"
                f"• **Mid Level:** ₹{india.get('mid','N/A')} LPA\n"
                f"• **Senior Level:** ₹{india.get('senior','N/A')} LPA\n\n"
                f"📈 Growth rate: **{sal.get('growth_rate','N/A')}** per year\n"
                f"🏢 Top companies: {', '.join(sal.get('top_companies',[])[:3])}")

    if any(w in msg for w in ['skill gap','missing skills','what skills','need to learn','skills needed']):
        if interests:
            gap = analyze_skill_gap(user_skills, interests[0])
            top3 = gap.get('priority_missing',[])[:3]
            return (f"🎯 **Top skills to learn for {interests[0]}:**\n\n"
                    + '\n'.join(f"• **{s}**" for s in top3) +
                    f"\n\nYour current readiness: **{gap['readiness']}%** 💪")
        return "Go to the **Analysis** tab to see your full skill gap breakdown!"

    if any(w in msg for w in ['career','recommend','best career','which career','suitable','match']):
        recs = get_career_recommendations(user_skills, interests)
        if recs:
            top = recs[0]
            return (f"🚀 Based on your skills, **{top['career']}** is your best match!\n\n"
                    f"• Readiness: **{top['readiness']}%**\n"
                    f"• Skills matched: **{top['matched']}/{top['total_required']}**\n"
                    f"• Next skills: {', '.join(top['top_missing'][:3]) or '🎉 All covered!'}")
        return "Add some skills to your profile first, then I can recommend careers! 🌟"

    if any(w in msg for w in ['roadmap','learning path','how to learn','plan','steps','guide']):
        career = interests[0] if interests else 'Software Engineer'
        road = generate_roadmap(user_skills, career)
        p1 = road['phases'][0]['skills'][:3]
        return (f"🗺️ **Roadmap for {career}:**\n\n"
                f"**Phase 1 (0–3 months):** {', '.join(p1) or 'Foundation complete!'}\n"
                f"**Phase 2 (3–6 months):** Intermediate skills\n"
                f"**Phase 3 (6–12 months):** Advanced specialization\n\n"
                f"Estimated: **{road['total_weeks']} weeks** to job-ready 📅")

    if any(w in msg for w in ['resume','cv','ats','curriculum']):
        return ("📄 **Resume Tips for Tech Jobs:**\n\n"
                "• Use **1-page format** for freshers\n"
                "• Add GitHub & LinkedIn URLs at the top\n"
                "• List 3–5 projects with tech stack used\n"
                "• Include certifications and online courses\n"
                "• Use **action verbs**: built, developed, optimized, deployed\n\n"
                "Try the **Resume Analyzer** tab for an instant ATS score! 🎯")

    if any(w in msg for w in ['interview','prepare','questions','hr round','technical round']):
        career = interests[0] if interests else 'Tech'
        return (f"💼 **Interview Prep for {career}:**\n\n"
                "• Practice DSA on **LeetCode / HackerRank**\n"
                "• Know your projects inside out\n"
                "• Use **STAR format** for behavioural questions\n"
                "• Research the company's tech stack\n"
                "• Mock interviews on **Pramp** or **Interviewing.io**\n\n"
                f"You've got this, **{name}**! 🌟")

    if any(w in msg for w in ['certif','course','udemy','coursera','learn online']):
        career = interests[0] if interests else list(CAREER_DATASET.keys())[0]
        certs = LEARNING_RESOURCES.get(career, {}).get('certifications', [])
        return (f"🏆 **Top certifications for {career}:**\n\n"
                + '\n'.join(f"• {c}" for c in certs) +
                "\n\nCheck the **Roadmap** tab for free & paid resources!")

    if any(w in msg for w in ['motivat','stuck','help','hard','difficult','give up','discouraged']):
        return (f"💪 **Hey {name}, every expert was once a beginner!**\n\n"
                "• 30 min/day = 182+ hours of learning per year\n"
                "• Consistency beats perfection every single time\n"
                "• Your skills ARE growing — trust the process\n\n"
                "Check your **Dashboard** to see how far you've come! 🚀")

    recs = get_career_recommendations(user_skills, interests)
    top  = recs[0] if recs else None
    hint = f"Your top match right now is **{top['career']}** at **{top['readiness']}% readiness**." if top else ""
    return (f"I'm here to help your career journey, **{name}**! 🤖\n\n"
            f"{hint}\n\nAsk me about:\n"
            "• 💰 Salary expectations\n• 🎯 Skill gaps\n• 🗺️ Learning roadmaps\n"
            "• 📄 Resume tips\n• 💼 Interview prep\n• 🏆 Certifications")


# ─── 6. SALARY PREDICTION ────────────────────────────────────────────────────

def predict_salary(career: str, skill_count: int) -> dict:
    if career not in CAREER_DATASET:
        return {'error': 'Career not found'}
    total = len(CAREER_DATASET[career]['required_skills'])
    pct   = (skill_count / total * 100) if total else 0
    tier  = 'entry' if pct < 30 else ('mid' if pct < 65 else 'senior')
    sal   = SALARY_DATA.get(career, {})
    return {
        'career': career, 'tier': tier.title(), 'percentage': round(pct, 1),
        'india_lpa': sal.get('india_lpa', {}).get(tier, 'N/A'),
        'global_usd': sal.get('global_usd', {}).get(tier, 'N/A'),
        'growth_rate': sal.get('growth_rate', 'N/A'),
        'top_companies': sal.get('top_companies', [])
    }
