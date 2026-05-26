# backend/app.py
from flask import Flask, jsonify, request
from flask_cors import CORS
from deep_translator import GoogleTranslator
import uuid
import re

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

MOCK_JOB_OFFERS = [
    {
        "id": str(uuid.uuid4()),
        "title": "Erfaren Tømrer (Carpenter)",
        "company": "Byg & Bo ApS",
        "location": "Aalborg, Denmark",
        "source_portal": "Jobindex",
        "description_da": "Vi søger en erfaren tømrer til renovering af ældre huse. Det er vigtigt du kan arbejde selvstændigt.",
        "required_skills": ["Carpentry", "Woodworking", "Manual Labor", "Danish"],
        "salary_dkk": 32000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "VVS-Montør (Plumber)",
        "company": "Vand & Varme A/S",
        "location": "Odense, Denmark",
        "source_portal": "JobNet",
        "description_da": "VVS-montør søges til spændende nye opgaver inden for fjernvarme og sanitet.",
        "required_skills": ["Plumbing", "Pipe Fitting", "Heating Systems", "Danish"],
        "salary_dkk": 34000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Elektriker (Electrician)",
        "company": "Strøm Eksperten",
        "location": "Copenhagen, Denmark",
        "source_portal": "Workindenmark",
        "description_da": "Dygtig elektriker til nybyggeri og industri anlæg.",
        "required_skills": ["Electrical Wiring", "Circuit Testing", "Safety Standards", "English"],
        "salary_dkk": 35000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Svejser (Welder)",
        "company": "MetalWorks A/S",
        "location": "Esbjerg, Denmark",
        "source_portal": "Jobindex",
        "description_da": "Certificeret svejser søges til stor stålproduktion. Erfaring med TIG og MIG svejsning forventes.",
        "required_skills": ["Welding", "Metalworking", "Safety Standards", "Danish"],
        "salary_dkk": 33000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Murer (Bricklayer)",
        "company": "Murermester Hansen",
        "location": "Vejle, Denmark",
        "source_portal": "JobNet",
        "description_da": "Vi mangler en murer til spændende projekter med facade- og flisearbejde.",
        "required_skills": ["Bricklaying", "Masonry", "Manual Labor", "Danish"],
        "salary_dkk": 31000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Maler (Painter)",
        "company": "Farve & Form ApS",
        "location": "Aarhus, Denmark",
        "source_portal": "Workindenmark",
        "description_da": "Søger en detaljeorienteret maler til indendørs renovering såvel som nybyggeri.",
        "required_skills": ["Painting", "Surface Preparation", "Manual Labor", "English"],
        "salary_dkk": 30000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Anlægsgartner (Landscaper)",
        "company": "Grønne Fingre ApS",
        "location": "Holstebro, Denmark",
        "source_portal": "Jobindex",
        "description_da": "Bliv en del af vores team, der vedligeholder parker og anlægger haver for private.",
        "required_skills": ["Landscaping", "Gardening", "Plant Care", "Danish"],
        "salary_dkk": 29000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Mekaniker (Mechanic)",
        "company": "AutoService Syd",
        "location": "Sønderborg, Denmark",
        "source_portal": "JobNet",
        "description_da": "Vi søger en alsidig mekaniker til fejlfinding, service og reparation af alle bilmærker.",
        "required_skills": ["Mechanic", "Automotive", "Diagnostics", "English"],
        "salary_dkk": 33000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Stilladsarbejder (Scaffolder)",
        "company": "Sikker Højder A/S",
        "location": "Copenhagen, Denmark",
        "source_portal": "Jobindex",
        "description_da": "Erfaren stilladsarbejder til spændende byggeprojekter i Hovedstadsområdet.",
        "required_skills": ["Scaffolding", "Height Safety", "Manual Labor", "Danish"],
        "salary_dkk": 34000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Tagdækker (Roofer)",
        "company": "Top Tag ApS",
        "location": "Horsens, Denmark",
        "source_portal": "Workindenmark",
        "description_da": "Vi mangler en tagdækker med erfaring i listetækning og renovering.",
        "required_skills": ["Roofing", "Carpentry", "Manual Labor", "Danish"],
        "salary_dkk": 32500,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "CNC-operatør (CNC Operator)",
        "company": "Precisions Fræsning A/S",
        "location": "Silkeborg, Denmark",
        "source_portal": "JobNet",
        "description_da": "Selvstændig CNC-operatør søges til programmering og betjening af fræsemaskiner.",
        "required_skills": ["CNC Machining", "Programming", "Metalworking", "English"],
        "salary_dkk": 36000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Lastbilchauffør (Truck Driver)",
        "company": "Logistik & Transport",
        "location": "Padborg, Denmark",
        "source_portal": "Jobindex",
        "description_da": "Chauffør til ind- og udlandskørsel med køletrailer. Kræver CE-kørekort.",
        "required_skills": ["Driving", "Logistics", "Time Management", "Danish", "English"],
        "salary_dkk": 34500,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Mechanical Engineer",
        "company": "Auto Dynamics",
        "location": "Randers, Denmark",
        "source_portal": "Jobindex",
        "description_da": "Søger en mekanisk ingeniør til at designe og analysere nye bilsystemer.",
        "required_skills": ["Mechanical Engineering", "Automotive", "Engineering", "English"],
        "salary_dkk": 48000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Software Engineer",
        "company": "Tech Corp",
        "location": "Copenhagen, Denmark",
        "source_portal": "Jobindex",
        "description_da": "Udvikling af software",
        "required_skills": ["Python", "Docker", "English"],
        "salary_dkk": 45000,
        "is_ai_proof": False
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Digital Transformation Specialist",
        "company": "Aarhus Municipality",
        "location": "Aarhus, Denmark",
        "source_portal": "JobNet",
        "description_da": "Ledelse af digitale initiativer for borgerservice. Kræver en blanding af tekniske og projektledelses færdigheder.",
        "required_skills": ["Project Management", "Agile", "Danish"],
        "salary_dkk": 40000,
        "is_ai_proof": True
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Senior Data Analyst",
        "company": "Lego Group",
        "location": "Billund, Denmark",
        "source_portal": "Workindenmark",
        "description_da": "Arbejd med store datasæt for at forbedre kundeoplevelsen og levere indsigt til ledelsen.",
        "required_skills": ["Data Analysis", "SQL", "Python", "English"],
        "salary_dkk": 42000,
        "is_ai_proof": False
    }
]

MOCK_AMU_COURSES = [

    {
        "id": str(uuid.uuid4()),
        "course_name": "Bachelor in Mechanical Engineering",
        "provider": "Aalborg University",
        "duration_weeks": 156,
        "url": "https://example.com/bachelor-mechanical",
        "skills_granted": ["Mechanical Engineering", "Engineering", "Automotive"],
        "price_dkk": 0
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AP Degree in Data Analysis",
        "provider": "Copenhagen Business Academy",
        "duration_weeks": 104,
        "url": "https://example.com/ap-data",
        "skills_granted": ["Data Analysis", "SQL", "Python"],
        "price_dkk": 0
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "Master of Software Engineering",
        "provider": "Technical University of Denmark (DTU)",
        "duration_weeks": 104,
        "url": "https://example.com/master-se",
        "skills_granted": ["Docker", "Agile", "Python"],
        "price_dkk": 0
    },

    {
        "id": str(uuid.uuid4()),
        "course_name": "Danish Language for Foreigners - Beginner",
        "provider": "Sprogcenter Danmark",
        "duration_weeks": 8,
        "url": "https://example.com/danish-course",
        "skills_granted": ["Danish"],
        "price_dkk": 3000
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 10101: Avanceret Træbearbejdning",
        "provider": "Aalborg Erhvervsskole",
        "duration_weeks": 3,
        "url": "https://example.com/carpentry",
        "skills_granted": ["Carpentry", "Woodworking", "Manual Labor"],
        "price_dkk": 4500
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 20202: Fjernvarme og Rørsystemer",
        "provider": "Odense Tekniske Skole",
        "duration_weeks": 2,
        "url": "https://example.com/plumbing",
        "skills_granted": ["Plumbing", "Pipe Fitting", "Heating Systems"],
        "price_dkk": 4000
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 30303: Industrielle El-Installationer",
        "provider": "Københavns Maskinmesterskole",
        "duration_weeks": 3,
        "url": "https://example.com/electrical",
        "skills_granted": ["Electrical Wiring", "Circuit Testing", "Safety Standards"],
        "price_dkk": 5500
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 40404: TIG og MIG Svejsning Basis",
        "provider": "Tech College Esbjerg",
        "duration_weeks": 4,
        "url": "https://example.com/welding",
        "skills_granted": ["Welding", "Metalworking", "Safety Standards"],
        "price_dkk": 6000
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 50505: Moderne Murværk",
        "provider": "Byggeteknisk Skole",
        "duration_weeks": 3,
        "url": "https://example.com/masonry",
        "skills_granted": ["Bricklaying", "Masonry", "Manual Labor"],
        "price_dkk": 4800
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 60606: Facade- og Overflademaling",
        "provider": "Malerskolen",
        "duration_weeks": 2,
        "url": "https://example.com/painting",
        "skills_granted": ["Painting", "Surface Preparation", "Manual Labor"],
        "price_dkk": 3200
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 70707: Auto Diagnose Teknik",
        "provider": "AutoTeknisk Institut",
        "duration_weeks": 2,
        "url": "https://example.com/mechanic",
        "skills_granted": ["Mechanic", "Automotive", "Diagnostics"],
        "price_dkk": 5000
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 12345: Intro to Docker",
        "provider": "Tech Academy",
        "duration_weeks": 2,
        "url": "https://example.com/docker",
        "skills_granted": ["Docker", "DevOps"],
        "price_dkk": 3500
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 45099: Applied Python for Data Engineering",
        "provider": "IT-Universitetet i København",
        "duration_weeks": 4,
        "url": "https://www.itu.dk/uddannelser/efteruddannelse",
        "skills_granted": ["Python", "Data Engineering"],
        "price_dkk": 8000
    },
    {
        "id": str(uuid.uuid4()),
        "course_name": "AMU 41220: Agile Projektledelse i Praksis",
        "provider": "Erhvervsakademi Aarhus",
        "duration_weeks": 2,
        "url": "https://www.eaaa.dk/efteruddannelse/",
        "skills_granted": ["Project Management", "Agile"],
        "price_dkk": 5000
    }
]

def compute_educational_pathways(job_skills_required, course_catalog):
    recommended_pathways = []
    required_set = set([skill.lower() for skill in job_skills_required])
    
    for course in course_catalog:
        granted_set = set([skill.lower() for skill in course["skills_granted"]])
        intersection = required_set.intersection(granted_set)
        
        if intersection:
            recommended_pathways.append({
                "course_id": course["id"],
                "course_name": course["course_name"],
                "provider": course["provider"],
                "duration_weeks": course["duration_weeks"],
                "price_dkk": course["price_dkk"],
                "url": course["url"],
                "relevant_skills_acquired": [skill for skill in course["skills_granted"] if skill.lower() in intersection]
            })
            
    return recommended_pathways

@app.route('/api/opportunities', methods=['GET'])
def get_aggregated_opportunities():
    translator = GoogleTranslator(source='auto', target='en')
    payload_data = []
    
    for job in MOCK_JOB_OFFERS:
        job_metadata = job.copy()
        
        try:
            translated_desc = translator.translate(job_metadata["description_da"])
        except Exception as e:
            print(f"Translation failed: {e}")
            translated_desc = job_metadata["description_da"] + " (Translation temporarily unavailable)"
            
        job_metadata["description_en"] = translated_desc
        
        job_entity = {
            "job_metadata": job_metadata,
            "upskilling_pathways": compute_educational_pathways(job["required_skills"], MOCK_AMU_COURSES)
        }
        payload_data.append(job_entity)
        
    return jsonify({
        "status": "success",
        "total_opportunities": len(payload_data),
        "data": payload_data
    })

SEMANTIC_MAP = {
    "wood": ["Carpentry", "Woodworking", "Manual Labor"],
    "saw": ["Carpentry", "Woodworking", "Manual Labor"],
    "tree": ["Carpentry", "Woodworking", "Landscaping"],
    "car": ["Automotive", "Mechanic", "Mechanical Engineering"],
    "cars": ["Automotive", "Mechanic", "Mechanical Engineering"],
    "engine": ["Mechanic", "Automotive", "Mechanical Engineering"],
    "analytical": ["Data Analysis", "Mechanical Engineering", "Software Engineering", "Python", "SQL"],
    "thinking": ["Data Analysis", "Project Management"],
    "pipes": ["Plumbing", "Pipe Fitting"],
    "water": ["Plumbing"],
    "build": ["Bricklaying", "Carpentry", "Scaffolding"],
    "weld": ["Welding", "Metalworking"],
    "metal": ["Welding", "Machining", "Metalworking", "CNC Machining"],
    "paint": ["Painting", "Surface Preparation"],
    "truck": ["Driving", "Logistics"],
    "drive": ["Driving", "Logistics"],
    "garden": ["Landscaping", "Gardening", "Plant Care"],
    "plants": ["Landscaping", "Plant Care"]
}

@app.route('/api/chat', methods=['POST'])
def handle_chat_matching():
    request_data = request.get_json() or {}
    user_prompt = request_data.get('prompt', '').lower()
    
    matched_jobs = []
    search_words = user_prompt.split()
    
    # Expand user prompt based on semantic map
    inferred_skills = []
    for word in search_words:
        # Check if any word contains a key from the semantic map
        for key, skills in SEMANTIC_MAP.items():
            if key in word:
                inferred_skills.extend([s.lower() for s in skills])
    
    for job in MOCK_JOB_OFFERS:
        match_score = 0
        
        # Check against required skills & inferred skills
        for skill in job["required_skills"]:
            skill_lower = skill.lower()
            if skill_lower in user_prompt:
                match_score += 2
            if skill_lower in inferred_skills:
                match_score += 2
        
        for word in search_words:
            if len(word) > 2:
                word_pattern = r'\b' + re.escape(word) + r'\b'
                if re.search(word_pattern, job["title"].lower()):
                    match_score += 1
                if re.search(word_pattern, job["description_da"].lower()):
                    match_score += 1
                
        if match_score > 0:
            matched_jobs.append({
                "title": job["title"], 
                "company": job["company"], 
                "portal": job["source_portal"],
                "score": match_score
            })
            
    matched_jobs.sort(key=lambda x: x["score"], reverse=True)
    
    if not matched_jobs:
        reply_text = "I couldn't find any direct skill matches based on your prompt. Try mentioning specific technical or soft skills or keywords like 'wood', 'cars', or 'analytical'."
    else:
        best_match = matched_jobs[0]
        reply_text = f"Based on your profile, the highest-ranking match is the '{best_match['title']}' role at {best_match['company']}. I found {len(matched_jobs)} total potential opportunities that fit your skills or keywords."
        
    return jsonify({
        "status": "success",
        "reply": reply_text,
        "matches": matched_jobs
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
