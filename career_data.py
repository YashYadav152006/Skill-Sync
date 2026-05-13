"""
career_data.py — SkillSync Career Dataset
BCA Viva: This is our knowledge base / rule engine comparing user skills to industry needs.
"""

CAREER_DATASET = {
    "Data Scientist": {
        "required_skills": [
            "Python","Machine Learning","Statistics","Data Analysis","SQL","TensorFlow",
            "Pandas","NumPy","Data Visualization","R","Deep Learning","Feature Engineering",
            "Matplotlib","Scikit-learn","Big Data","Spark","NLP"
        ],
        "description": "Analyze complex data to help organizations make informed decisions using ML & statistics.",
        "icon": "🔬", "color": "#6C63FF", "demand": "Very High", "difficulty": "Hard",
        "core_skills": ["Python","Machine Learning","Statistics","SQL","Data Analysis"]
    },
    "Web Developer": {
        "required_skills": [
            "HTML","CSS","JavaScript","React","Node.js","Git","REST API","SQL","Bootstrap",
            "TypeScript","MongoDB","Express.js","Vue.js","Responsive Design","Testing","Docker","Webpack"
        ],
        "description": "Build and maintain websites and web applications for businesses and users.",
        "icon": "💻", "color": "#FF6B6B", "demand": "High", "difficulty": "Medium",
        "core_skills": ["HTML","CSS","JavaScript","React","Git"]
    },
    "Cyber Security Analyst": {
        "required_skills": [
            "Networking","Linux","Python","Ethical Hacking","Cryptography","Firewalls","SIEM",
            "Penetration Testing","Risk Assessment","Incident Response","Malware Analysis",
            "Cloud Security","OWASP","Wireshark","Metasploit","CompTIA Security+","ISO 27001"
        ],
        "description": "Protect systems and networks from digital attacks and security breaches.",
        "icon": "🛡️", "color": "#4ECDC4", "demand": "Very High", "difficulty": "Hard",
        "core_skills": ["Networking","Linux","Ethical Hacking","Python","Risk Assessment"]
    },
    "Software Engineer": {
        "required_skills": [
            "Python","Java","C++","Data Structures","Algorithms","Object-Oriented Programming",
            "Git","SQL","System Design","REST API","Testing","Agile","Docker","CI/CD",
            "Microservices","Cloud Computing","Design Patterns"
        ],
        "description": "Design, develop and maintain software systems and applications at scale.",
        "icon": "⚙️", "color": "#FFD93D", "demand": "Very High", "difficulty": "Medium-Hard",
        "core_skills": ["Python","Data Structures","Algorithms","Git","Object-Oriented Programming"]
    },
    "UI/UX Designer": {
        "required_skills": [
            "Figma","Adobe XD","User Research","Wireframing","Prototyping","CSS","HTML",
            "Design Systems","Accessibility","Typography","Color Theory","Usability Testing",
            "Information Architecture","Sketch","Adobe Illustrator","Motion Design","User Journey Mapping"
        ],
        "description": "Create meaningful, delightful user experiences and beautiful interfaces.",
        "icon": "🎨", "color": "#FF8C94", "demand": "High", "difficulty": "Medium",
        "core_skills": ["Figma","User Research","Wireframing","Prototyping","CSS"]
    }
}

LEARNING_RESOURCES = {
    "Data Scientist": {
        "free": [
            {"title":"Kaggle Learn","url":"https://kaggle.com/learn","type":"Interactive"},
            {"title":"Google ML Crash Course","url":"https://developers.google.com/machine-learning/crash-course","type":"Course"},
            {"title":"fast.ai Deep Learning","url":"https://fast.ai","type":"Course"},
            {"title":"StatQuest YouTube","url":"https://youtube.com/@statquest","type":"Video"},
        ],
        "paid": [
            {"title":"Coursera Data Science Specialization","url":"https://coursera.org","price":"~$49/mo"},
            {"title":"Udemy: Python for Data Science","url":"https://udemy.com","price":"~$15"},
            {"title":"DataCamp","url":"https://datacamp.com","price":"~$25/mo"},
        ],
        "certifications": ["Google Data Analytics","IBM Data Science","AWS ML Specialty","TensorFlow Developer"]
    },
    "Web Developer": {
        "free": [
            {"title":"The Odin Project","url":"https://theodinproject.com","type":"Full Course"},
            {"title":"freeCodeCamp","url":"https://freecodecamp.org","type":"Interactive"},
            {"title":"MDN Web Docs","url":"https://developer.mozilla.org","type":"Documentation"},
            {"title":"Traversy Media YouTube","url":"https://youtube.com/@traversymedia","type":"Video"},
        ],
        "paid": [
            {"title":"Udemy: The Web Developer Bootcamp","url":"https://udemy.com","price":"~$15"},
            {"title":"Frontend Masters","url":"https://frontendmasters.com","price":"~$39/mo"},
        ],
        "certifications": ["Meta Front-End Developer","AWS Developer","Google UX Design","MongoDB Associate"]
    },
    "Cyber Security Analyst": {
        "free": [
            {"title":"TryHackMe (free tier)","url":"https://tryhackme.com","type":"Hands-on Labs"},
            {"title":"Cybrary","url":"https://cybrary.it","type":"Course"},
            {"title":"OWASP Learning","url":"https://owasp.org","type":"Documentation"},
            {"title":"HackTheBox Academy","url":"https://academy.hackthebox.com","type":"Labs"},
        ],
        "paid": [
            {"title":"TryHackMe Premium","url":"https://tryhackme.com","price":"~$14/mo"},
            {"title":"Offensive Security (OSCP)","url":"https://offensive-security.com","price":"$999"},
        ],
        "certifications": ["CompTIA Security+","CEH","CISSP","OSCP","CISA"]
    },
    "Software Engineer": {
        "free": [
            {"title":"LeetCode (free)","url":"https://leetcode.com","type":"Problem Solving"},
            {"title":"MIT OpenCourseWare","url":"https://ocw.mit.edu","type":"Course"},
            {"title":"CS50 Harvard","url":"https://cs50.harvard.edu","type":"Course"},
            {"title":"NeetCode YouTube","url":"https://youtube.com/@neetcode","type":"Video"},
        ],
        "paid": [
            {"title":"AlgoExpert","url":"https://algoexpert.io","price":"~$99/yr"},
            {"title":"Educative.io Grokking Algorithms","url":"https://educative.io","price":"~$19/mo"},
        ],
        "certifications": ["AWS Solutions Architect","Oracle Java","Microsoft Azure Developer","Google Cloud Professional"]
    },
    "UI/UX Designer": {
        "free": [
            {"title":"Figma Academy","url":"https://figma.com/academy","type":"Course"},
            {"title":"Google UX Design (Coursera audit)","url":"https://coursera.org","type":"Course"},
            {"title":"Nielsen Norman Group Articles","url":"https://nngroup.com","type":"Reading"},
            {"title":"Designlab Free Courses","url":"https://trydesignlab.com","type":"Course"},
        ],
        "paid": [
            {"title":"Interaction Design Foundation","url":"https://interaction-design.org","price":"~$14/mo"},
            {"title":"Dribbble Learning","url":"https://dribbble.com","price":"~$29/mo"},
        ],
        "certifications": ["Google UX Design Certificate","Adobe Certified Professional","IDF Certifications"]
    }
}

SALARY_DATA = {
    "Data Scientist": {
        "india_lpa": {"entry":"4–8","mid":"10–20","senior":"25–50"},
        "global_usd": {"entry":"70k–90k","mid":"100k–130k","senior":"140k–200k"},
        "top_companies": ["Google","Amazon","Microsoft","Flipkart","Swiggy","PhonePe"],
        "growth_rate": "28%"
    },
    "Web Developer": {
        "india_lpa": {"entry":"3–6","mid":"8–15","senior":"18–40"},
        "global_usd": {"entry":"55k–75k","mid":"80k–110k","senior":"120k–170k"},
        "top_companies": ["Infosys","TCS","Wipro","Accenture","Startups"],
        "growth_rate": "23%"
    },
    "Cyber Security Analyst": {
        "india_lpa": {"entry":"4–9","mid":"12–22","senior":"25–55"},
        "global_usd": {"entry":"75k–95k","mid":"100k–140k","senior":"150k–220k"},
        "top_companies": ["IBM","Palo Alto Networks","CrowdStrike","KPMG","Deloitte"],
        "growth_rate": "35%"
    },
    "Software Engineer": {
        "india_lpa": {"entry":"4–10","mid":"12–25","senior":"30–80"},
        "global_usd": {"entry":"80k–100k","mid":"110k–150k","senior":"160k–250k"},
        "top_companies": ["Google","Amazon","Meta","Apple","Microsoft","Atlassian"],
        "growth_rate": "25%"
    },
    "UI/UX Designer": {
        "india_lpa": {"entry":"3–6","mid":"8–18","senior":"20–45"},
        "global_usd": {"entry":"55k–75k","mid":"85k–120k","senior":"130k–190k"},
        "top_companies": ["Apple","Airbnb","Figma","Google","Adobe","Canva"],
        "growth_rate": "22%"
    }
}
