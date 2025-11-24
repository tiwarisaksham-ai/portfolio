from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Complete Portfolio Data from Resume
PORTFOLIO_DATA = {
    "name": "Saksham Tiwari",
    "title": "Data Scientist & Analyst",
    "email": "anujtiwari6690@gmail.com",
    "phone": "+91 8446873271",
    "location": "Chandrapur, Maharashtra",
    "github": "GitHub link",
    
    "career_objective": "Aspiring Data Analyst skilled in Python, Machine Learning, NLP, Deep Learning, Pandas, Seaborn, Matplotlib, Scikit-learn, Excel, MS Office, Power BI, SQL. Seeking to apply analytical skills and tools to turn data into actionable insights and support smart business decisions in a results-driven environment.",
    
    "skills": [
        {"name": "Python", "level": 90},
        {"name": "Machine Learning", "level": 85},
        {"name": "MySQL", "level": 80},
        {"name": "Power BI", "level": 85},
        {"name": "Data Analytics", "level": 90},
        {"name": "NLP & Deep Learning", "level": 75},
        {"name": "MS Excel", "level": 85},
        {"name": "Pandas & Seaborn", "level": 88},
        {"name": "Scikit-learn", "level": 82},
        {"name": "Matplotlib", "level": 85},
        {"name": "MS Office", "level": 88},
        {"name": "Artificial Intelligence", "level": 80},
        {"name": "ChatGPT & Gen AI", "level": 85}
    ],
    
    "projects": [
        {
            "title": "Smart Pricing & Retention",
            "description": "Predicting Airbnb Listing Prices using regression and Python libraries, and Customer Churn Prediction in the Telecom Industry utilizing classification models with various performance metrics",
            "tech": "Python, Scikit-learn, Pandas, Regression, Classification",
            "period": "Aug 2025 - Sep 2025"
        },
        {
            "title": "Text Intelligence Suite",
            "description": "Sentiment Analysis of IMDb movie reviews by preprocessing text (TF-IDF, Word2Vec) and training classification models. News Classification to categorize articles (sports, politics, tech) after scraping and preprocessing",
            "tech": "NLP, TF-IDF, Word2Vec, Classification, Web Scraping",
            "period": "Sep 2025"
        },
        {
            "title": "Electric Vehicles Market Analysis",
            "description": "Analyzed EV data including battery capacity, capacity-range relationships, and outliers. Created an EV recommendation system in Python and conducted hypothesis testing comparing Tesla vs. Audi engine power",
            "tech": "Python, Data Analysis, Statistical Testing, Recommendation System",
            "period": "Jul 2025"
        },
        {
            "title": "Walmart Retail Insights Optimization",
            "description": "SQL-driven analysis of sales growth, customer segmentation, and product performance using advanced MySQL queries. Identified top performers, profitable lines, and anomalies leading to strategic recommendations",
            "tech": "MySQL, Data Analytics, SQL, Business Intelligence",
            "period": "Jun 2025"
        }
    ],
    
    "experience": [
        {
            "role": "Data Science Intern",
            "company": "Labmentix",
            "period": "Oct 2025 - Nov 2025",
            "location": "Virtual",
            "description": "Completed 6-month Data Science internship working on data cleaning, visualization, and predictive modeling. Gained hands-on experience with Python, SQL, and Machine Learning algorithms. Assisted in building dashboards and automating workflows for real datasets. Improved analytical, problem-solving, and reporting skills through industry-level projects."
        },
        {
            "role": "Data Analytics Intern",
            "company": "CollegeTips.in",
            "period": "Jun 2025 - Jul 2025",
            "location": "Virtual",
            "description": "Conducted real-world data analysis and digital strategy research, analyzed market trends, and delivered actionable insights to support data-driven campaigns in a fast-paced, youth-centric environment."
        }
    ],
    
    "education": [
        {
            "degree": "Bachelor of Technology (B.Tech)",
            "field": "Data Science",
            "institution": "G H Raisoni College Of Engineering & Management",
            "period": "2025 - 2029",
            "status": "Pursuing"
        },
        {
            "degree": "Senior Secondary (XII)",
            "field": "Science, CBSE",
            "institution": "Defence Career Academy School and Jr College",
            "period": "2025",
            "status": "Completed"
        },
        {
            "degree": "Secondary (X)",
            "field": "CBSE",
            "institution": "Mount Carmel Convent High School, Chandrapur",
            "period": "2023",
            "status": "Completed"
        }
    ],
    
    "certifications": [
        {
            "title": "Data Science Placement Course",
            "organization": "Internshala Trainings",
            "period": "Apr 2025 - Oct 2025",
            "skills": ["Python", "Data Analysis", "Machine Learning", "MySQL", "MS-Excel", "Power BI", "Gen AI Tools", "ChatGPT"]
        }
    ],
    
    "extracurricular": [
        {
            "title": "Professional Softball Player",
            "description": "Represented Maharashtra State twice at the State Level Softball Championships"
        },
        {
            "title": "Community Educator",
            "description": "Taught basic computer skills to 20 senior citizens, helping bridge the digital gap"
        }
    ],
    
    "interests": "Solving data problems, exploring open datasets, and building Power BI mini-projects. Leverages ChatGPT for data storytelling, interactive dashboards, and minimalist coding via prompt engineering."
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ai', methods=['POST'])
def ai_assistant():
    data = request.json
    user_message = data.get('message', '').lower()
    
    # Enhanced AI response logic with complete resume information
    response = ""
    
    # Skills queries
    if any(word in user_message for word in ['skill', 'skills', 'technology', 'tech', 'expertise', 'tools']):
        skills_list = ", ".join([s['name'] for s in PORTFOLIO_DATA['skills']])
        response = f"🚀 Saksham is proficient in: {skills_list}.\n\nHe specializes in Data Science, Machine Learning, and Business Intelligence tools. He's particularly strong in Python (90%), Data Analytics (90%), and Pandas & Seaborn (88%)."
    
    # Project queries
    elif any(word in user_message for word in ['project', 'projects', 'work', 'portfolio']):
        response = "💼 Saksham has completed several impressive projects:\n\n"
        for proj in PORTFOLIO_DATA['projects']:
            response += f"📊 {proj['title']} ({proj['period']})\n{proj['description']}\nTech Stack: {proj['tech']}\n\n"
    
    # Experience queries
    elif any(word in user_message for word in ['experience', 'internship', 'job', 'work experience']):
        response = "🏢 Saksham has completed two significant internships:\n\n"
        for exp in PORTFOLIO_DATA['experience']:
            response += f"💼 {exp['role']} at {exp['company']}\n📅 {exp['period']} ({exp['location']})\n{exp['description']}\n\n"
    
    # Education queries
    elif any(word in user_message for word in ['education', 'degree', 'college', 'study', 'academic', 'university']):
        response = "🎓 Saksham's Educational Background:\n\n"
        for edu in PORTFOLIO_DATA['education']:
            response += f"📚 {edu['degree']} - {edu['field']}\n{edu['institution']}\n{edu['period']} • {edu['status']}\n\n"
    
    # Certification queries
    elif any(word in user_message for word in ['certificate', 'certification', 'training', 'course']):
        response = "🏆 Saksham's Certifications:\n\n"
        for cert in PORTFOLIO_DATA['certifications']:
            response += f"🎓 {cert['title']}\n{cert['organization']} ({cert['period']})\n"
            response += f"Skills Covered: {', '.join(cert['skills'])}\n\n"
    
    # Contact queries
    elif any(word in user_message for word in ['contact', 'email', 'phone', 'reach', 'connect', 'hire']):
        response = f"📞 You can reach Saksham at:\n\n📧 Email: {PORTFOLIO_DATA['email']}\n📱 Phone: {PORTFOLIO_DATA['phone']}\n📍 Location: {PORTFOLIO_DATA['location']}\n💻 GitHub: {PORTFOLIO_DATA['github']}"
    
    # About/Background queries
    elif any(word in user_message for word in ['about', 'who', 'background', 'tell me']):
        response = f"👨‍💻 About Saksham Tiwari:\n\n{PORTFOLIO_DATA['career_objective']}\n\nHe's currently pursuing B.Tech in Data Science and has hands-on experience through multiple internships in Data Science and Data Analytics."
    
    # Achievements/Extracurricular queries
    elif any(word in user_message for word in ['achievement', 'extracurricular', 'sports', 'activity', 'hobby']):
        response = "🏆 Saksham's Achievements:\n\n"
        for activity in PORTFOLIO_DATA['extracurricular']:
            response += f"⭐ {activity['title']}\n{activity['description']}\n\n"
    
    # Interests queries
    elif any(word in user_message for word in ['interest', 'passion', 'hobby', 'like', 'enjoy']):
        response = f"💡 Saksham's Interests:\n\n{PORTFOLIO_DATA['interests']}"
    
    # AI/ChatGPT specific queries
    elif any(word in user_message for word in ['chatgpt', 'ai', 'artificial intelligence', 'gen ai', 'generative']):
        response = "🤖 Saksham is proficient in AI technologies!\n\nHe has 85% proficiency in ChatGPT & Gen AI tools and 80% in Artificial Intelligence. He leverages ChatGPT for data storytelling, interactive dashboards, and minimalist coding via prompt engineering. This is covered in his Data Science certification from Internshala."
    
    # Machine Learning queries
    elif any(word in user_message for word in ['machine learning', 'ml', 'model', 'algorithm']):
        response = "🤖 Saksham's Machine Learning Expertise:\n\nHe has 85% proficiency in Machine Learning and has worked on:\n• Regression models (Airbnb price prediction)\n• Classification models (Customer churn prediction)\n• NLP projects (Sentiment analysis, Text classification)\n• Deep Learning (75% proficiency)\n\nTools: Scikit-learn, TensorFlow, Python, Pandas"
    
    # Python queries
    elif 'python' in user_message:
        response = "🐍 Saksham has 90% proficiency in Python!\n\nHe has used Python extensively in:\n• Data cleaning and preprocessing\n• Machine Learning model development\n• Data visualization (Matplotlib, Seaborn)\n• Data manipulation (Pandas, NumPy)\n• All his major projects use Python as the primary language"
    
    # SQL/Database queries
    elif any(word in user_message for word in ['sql', 'mysql', 'database', 'query']):
        response = "🗄️ Saksham has 80% proficiency in MySQL!\n\nHe has demonstrated SQL expertise in:\n• Walmart Retail Insights project (advanced MySQL queries)\n• Sales growth analysis\n• Customer segmentation\n• Product performance analysis\n• Hands-on experience gained during his internships"
    
    # Power BI queries
    elif any(word in user_message for word in ['power bi', 'powerbi', 'dashboard', 'visualization']):
        response = "📊 Saksham has 85% proficiency in Power BI!\n\nHe builds:\n• Interactive dashboards\n• Data visualizations\n• Mini-projects for practice\n• Business intelligence reports\n\nHe also uses Matplotlib and Seaborn for Python-based visualizations."
    
    # Excel queries
    elif any(word in user_message for word in ['excel', 'spreadsheet', 'ms office']):
        response = "📑 Saksham is proficient in MS Excel (85%) and MS Office (88%)!\n\nHe uses Excel for:\n• Data analysis and manipulation\n• Statistical analysis\n• Creating reports and dashboards\n• Business intelligence tasks\n\nThis was part of his Data Science certification from Internshala."
    
    # Greeting
    elif any(word in user_message for word in ['hello', 'hi', 'hey', 'greetings']):
        response = f"👋 Hello! I'm Saksham's AI assistant.\n\nI can help you learn about:\n• 💼 Skills & Expertise\n• 📊 Projects & Work\n• 🏢 Experience & Internships\n• 🎓 Education & Certifications\n• 🏆 Achievements & Activities\n• 📞 Contact Information\n\nWhat would you like to know?"
    
    # Thank you
    elif any(word in user_message for word in ['thank', 'thanks', 'awesome', 'great']):
        response = "😊 You're welcome! Feel free to ask if you need any more information about Saksham's skills, projects, or experience. I'm here to help!"
    
    # Default response
    else:
        response = "🤖 I can help you learn about Saksham's:\n\n• Skills & Technologies\n• Projects & Portfolio\n• Work Experience\n• Education & Certifications\n• Achievements & Activities\n• Contact Information\n\nWhat specific information would you like to know?"
    
    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True, port=5000)