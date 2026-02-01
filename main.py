import json
from models import Resume
from generate_resume import generate_resume

with open("resume.json", "r") as f:
    parsed_resume = json.loads(f.read())


resume = Resume.model_validate(parsed_resume)

if __name__ == "__main__":
    filename = "resumes/resume.pdf"
    generate_resume(resume, filename=filename)