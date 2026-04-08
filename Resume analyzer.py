# AI Resume Analyzer

def analyze_resume():
    # 1. Define skills required for different roles
    job_roles = {
        "AI Engineer": ["python", "machine learning", "sql", "projects", "experience", "communication"],
        "Web Developer": ["html", "css", "javascript", "react", "projects", "experience", "communication"],
        "Data Analyst": ["excel", "sql", "python", "statistics", "projects", "experience", "communication"]
    }

    print("-" * 30)
    print("Welcome to AI Resume Analyzer")
    print("-" * 30)

    # 2. Get User Input
    print("Available Roles: AI Engineer, Web Developer, Data Analyst")
    role = input("Enter the role you are applying for: ").strip()

    # Check if the role exists in our dictionary, otherwise use a general list
    if role in job_roles:
        required_skills = job_roles[role]
    else:
        print("\n[!] Role not found. Using general skill set.")
        required_skills = ["python", "sql", "communication", "projects", "experience"]

    print("\nPaste your Resume text below (Press Enter twice to finish):")
    
    # Collecting multi-line input
    resume_text = ""
    while True:
        line = input()
        if line == "":
            break
        resume_text += " " + line.lower()

    # 3. Analyze the Resume
    found_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill in resume_text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    # 4. Calculate Score
    score = (len(found_skills) / len(required_skills)) * 100

    # 5. Provide Suggestions
    suggestions = []
    if "projects" not in found_skills:
        suggestions.append("- Add a 'Projects' section to show hands-on work.")
    if "experience" not in found_skills:
        suggestions.append("- Include 'Experience' or internships, even if they are freelance.")
    if len(missing_skills) > 2:
        suggestions.append("- Improve your skills section by learning: " + ", ".join(missing_skills))

    # 6. Display Results
    print("\n" + "="*30)
    print("RESUME ANALYSIS REPORT")
    print("="*30)
    print(f"Role: {role}")
    print(f"Score: {int(score)}/100")
    print("-" * 30)
    
    print(f"Skills Found: {', '.join(found_skills) if found_skills else 'None'}")
    print(f"Skills Missing: {', '.join(missing_skills) if missing_skills else 'None'}")
    
    print("-" * 30)
    print("SUGGESTIONS TO IMPROVE:")
    if not suggestions:
        print("Great job! Your resume looks strong.")
    else:
        for note in suggestions:
            print(note)
    print("="*30)

# Run the program
analyze_resume()