import os, json
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
import requests
from recommender import recommend_clubs

load_dotenv()

app = Flask(__name__)

allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_ORIGIN",
        "http://localhost:5173"
    ).split(",")
    if origin.strip()
]

CORS(
    app,
    resources={
        r"/api/*": {
            "origins": allowed_origins,
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    }
)
CLUBS = json.loads(r'''[{"id": "idc", "name": "Indian Data Club", "shortName": "IDC", "category": "Technical", "emoji": "📊", "description": "A student community exploring data science, analytics and practical AI applications.", "interests": ["Data Science", "Artificial Intelligence", "Machine Learning", "Analytics"], "skills": ["Python", "Statistics", "SQL", "Data Visualization"], "careerGoals": ["Data Scientist", "AI Engineer", "Data Analyst"], "activities": ["Workshops", "Building Projects", "Peer Learning"], "teams": ["Tech Team", "Web Team", "Media Team", "Event Management Team", "Sponsorship Team", "PR and Marketing Team", "Design Team"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}, {"id": "gdc", "name": "Google Developers Group on Campus", "shortName": "GDGoC", "category": "Technical", "emoji": "🌐", "description": "A developer community focused on learning, building and sharing technology.", "interests": ["Web Development", "Cloud", "Artificial Intelligence", "Open Source"], "skills": ["JavaScript", "Python", "Git", "Problem Solving"], "careerGoals": ["Software Engineer", "Cloud Engineer", "Full Stack Developer"], "activities": ["Hackathons", "Workshops", "Building Projects"], "teams": ["Tech Team", "Web Team", "Media Team", "Event Management Team", "Sponsorship Team", "PR and Marketing Team", "Design Team"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}, {"id": "aifi", "name": "AiFi – An AIML Community", "shortName": "AiFi", "category": "Technical", "emoji": "🧠", "description": "A student community for exploring artificial intelligence and machine learning through practical work.", "interests": ["Artificial Intelligence", "Machine Learning", "Deep Learning", "Generative AI"], "skills": ["Python", "Machine Learning", "Data Science", "Mathematics"], "careerGoals": ["AI Engineer", "ML Engineer", "Researcher"], "activities": ["Research", "Building Projects", "Workshops"], "teams": ["Tech Team", "Web Team", "Media Team", "Event Management Team", "Sponsorship Team", "PR and Marketing Team", "Design Team"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}, {"id": "vertex", "name": "Vertex Club", "shortName": "Vertex", "category": "Technical", "emoji": "✦", "description": "A technology-focused student community for collaboration, creative problem solving and building projects.", "interests": ["Technology", "Web Development", "Design", "Problem Solving"], "skills": ["React", "Python", "UI/UX", "Teamwork"], "careerGoals": ["Software Engineer", "Product Designer", "Entrepreneur"], "activities": ["Building Projects", "Events", "Peer Learning"], "teams": ["Tech Team", "Web Team", "Media Team", "Event Management Team", "Sponsorship Team", "PR and Marketing Team", "Design Team"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}, {"id": "orion", "name": "Orion", "shortName": "Orion", "category": "Technical", "emoji": "🚀", "description": "A student technical community for learning, collaboration and hands-on technology activities.", "interests": ["Technology", "Robotics", "Electronics", "Innovation"], "skills": ["C Programming", "Arduino", "Electronics", "Problem Solving"], "careerGoals": ["Embedded Engineer", "Robotics Engineer", "Software Engineer"], "activities": ["Workshops", "Building Projects", "Competitions"], "teams": ["Tech Team", "Web Team", "Media Team", "Event Management Team", "Sponsorship Team", "PR and Marketing Team", "Design Team"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}, {"id": "os-code", "name": "OS Code", "shortName": "OS Code", "category": "Technical", "emoji": "💻", "description": "A community for students interested in programming, open-source culture and collaborative development.", "interests": ["Coding", "Open Source", "Competitive Programming", "Software Development"], "skills": ["C", "C++", "Python", "Git", "Data Structures"], "careerGoals": ["Software Engineer", "Open Source Developer", "Systems Engineer"], "activities": ["Coding", "Hackathons", "Peer Learning"], "teams": ["Tech Team", "Web Team", "Media Team", "Event Management Team", "Sponsorship Team", "PR and Marketing Team", "Design Team"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}, {"id": "face", "name": "FACE – Cultural Club", "shortName": "FACE", "category": "Non-technical", "emoji": "🎭", "description": "A cultural community for creative expression and campus cultural activities.", "interests": ["Dance", "Music", "Drama", "Culture", "Public Speaking"], "skills": ["Communication", "Creativity", "Teamwork", "Performance"], "careerGoals": ["Artist", "Event Manager", "Content Creator"], "activities": ["Performances", "Events", "Volunteering"], "teams": ["Cultural and Performing Arts", "Event Management", "Media", "Design and Creative", "PR and Marketing", "Sponsorship", "Hospitality and Coordination"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}, {"id": "student-council", "name": "Student Council", "shortName": "Student Council", "category": "Non-technical", "emoji": "🏛️", "description": "A student representation and engagement body focused on campus activities and student initiatives.", "interests": ["Leadership", "Community", "Public Speaking", "Event Management"], "skills": ["Leadership", "Communication", "Planning", "Teamwork"], "careerGoals": ["Management", "Entrepreneur", "Public Relations"], "activities": ["Leadership", "Events", "Volunteering"], "teams": ["Student Affairs and Representation", "Event Management", "Media and Communications", "PR and Outreach", "Cultural and Sports Coordination", "Operations and Logistics", "Design and Documentation"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}, {"id": "under-25", "name": "Under 25 REVA", "shortName": "Under 25", "category": "Non-technical", "emoji": "📸", "description": "A student community for creativity, campus experiences, content and youth-led initiatives.", "interests": ["Content Creation", "Photography", "Video Editing", "Creativity", "Community"], "skills": ["Photography", "Video Editing", "Writing", "Social Media"], "careerGoals": ["Content Creator", "Media Professional", "Entrepreneur"], "activities": ["Content Creation", "Events", "Networking"], "teams": ["Community and Engagement", "Content Creation", "Event Management", "Media and Production", "PR and Marketing", "Design and Creative", "Partnerships and Sponsorship"], "availability": ["Flexible", "1-3 hours", "4-6 hours", "7+ hours"], "leadership": ["Club Advisor", "President", "Vice President", "Secretary", "Joint Secretary", "Finance Head", "Treasurer"], "teamHierarchy": ["Lead", "Co-Lead", "Coordinators"], "verificationStatus": "proposed_metadata"}]''')

@app.get("/api/health")
def health():
    return jsonify({"status":"ok","service":"Void Club Connect AI"})

@app.get("/api/clubs")
def clubs():
    return jsonify({"clubs":CLUBS})

@app.post("/api/recommend")
def recommend():
    data=request.get_json(silent=True) or {}
    profile=data.get("profile",{})
    if not isinstance(profile,dict): return jsonify({"error":"profile must be an object"}),400
    return jsonify({"recommendations":recommend_clubs(profile,CLUBS)})

@app.post("/api/assistant")
def assistant():
    data=request.get_json(silent=True) or {}
    question=str(data.get("message","")).strip()
    if not question: return jsonify({"error":"Please enter a question."}),400
    key=os.getenv("GEMINI_API_KEY")
    if not key: return jsonify({"answer":"Gemini is not configured yet. Add GEMINI_API_KEY to backend/.env. You can still explore clubs and use recommendations."})
    model=os.getenv("GEMINI_MODEL","gemini-2.5-flash")
    prompt=("You are the Void Club Connect AI campus club guide. Answer briefly using ONLY the catalogue context. "
            "Do not invent official vacancies, people, dates, fees or eligibility. Some descriptions and team structures are proposed examples, not verified. "
            "If details are absent, say so and recommend checking with the club.\nCATALOGUE: "+json.dumps(CLUBS,ensure_ascii=False)+"\nQUESTION: "+question)
    try:
        r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
          params={"key":key},json={"contents":[{"parts":[{"text":prompt}]}],"generationConfig":{"temperature":0.35,"maxOutputTokens":500}},timeout=25)
        r.raise_for_status()
        answer=r.json()["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"answer":answer})
    except requests.Timeout: return jsonify({"error":"Gemini timed out. Please try again."}),504
    except Exception as e:
     print("GEMINI ERROR:", repr(e))
     return jsonify({
        "error": "Gemini is temporarily unavailable. Please try again."
    }), 502

if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.getenv("PORT","5000")),debug=False)
