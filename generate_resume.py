from typing import Dict, List
from models import Education, Experience, Project, Resume
from pylatex.base_classes import CommandBase, Environment
from pylatex import Document, Package, Center, Itemize
from pylatex.utils import NoEscape, dumps_list
from datetime import datetime

from utils.latex import get_resume_preamble

# resume = json.load(open("resume.json"), object_hook=lambda d: Resume(**d))

class ResumeSubheading(CommandBase):
    _latex_name = 'resumeSubheading'

class ResumeProjectHeading(CommandBase):
    _latex_name = 'resumeProjectHeading'

class ResumeItem(CommandBase):
    _latex_name = 'resumeItem'
    
def setup_resume(filename="resumes/resume-"+datetime.now().strftime("%Y-%m-%d")):

    document = Document(filename, documentclass="article", document_options=["11pt", "letterpaper"])
    packages = [
        'latexsym', 'titlesec', 'marvosym', 'verbatim', 'enumitem', 
        'fancyhdr', 'tabularx'
    ]
    for pkg in packages:
        document.packages.append(Package(pkg))

    document.packages.append(Package('fontenc', options=['T1']))
    document.packages.append(Package('fullpage', options=['empty']))
    document.packages.append(Package('hyperref', options=['hidelinks']))
    document.packages.append(Package('color', options=['usenames', 'dvipsnames']))
    document.packages.append(Package('babel', options=['english']))
    
    document.preamble.append(NoEscape(get_resume_preamble()))
    
    return document
  
def add_heading(document: Document, resume: Resume):
    with document.create(Center()) as center:
        center.append(NoEscape(r"\textbf{\Huge \scshape " + resume.name + "} \\\\ \\vspace{1pt}"))
        center.append(NoEscape(r"\small "+ resume.phone +" $|$ \href{mailto:" + resume.email + "}{\\underline{" + resume.email + "}} $|$ "))
        center.append(NoEscape(r"\small \href{https://www.linkedin.com/in/akkaraju-satvik}{\underline{linkedin.com/in/akkaraju-satvik}} $|$ "))
        center.append(NoEscape(r"\small \href{https://github.com/akkaraju-satvik}{\underline{github.com/akkaraju-satvik}}"))

def add_experience(document: Document, experience: List[Experience]):
    document.append(NoEscape(r"\section{Experience}"))
    document.append(NoEscape(r"\resumeSubHeadingListStart"))
    for exp in experience:
        start_date = exp.start_date if exp.start_date else ""
        end_date = exp.end_date if exp.end_date else "Present"
        document.append(ResumeSubheading(arguments=[
            exp.role,
            start_date + " - " + end_date,
            exp.company,
            exp.location if exp.location else ""
        ]))
        document.append(NoEscape(r"\resumeItemListStart"))
        for desc in exp.description:
            document.append(ResumeItem(desc))
        document.append(NoEscape(r"\resumeItemListEnd"))
    document.append(NoEscape(r"\resumeSubHeadingListEnd"))
    
def add_education(document: Document, education: List[Education]):
    document.append(NoEscape(r"\section{Education}"))
    document.append(NoEscape(r"\resumeSubHeadingListStart"))
    for edu in education:
        start_year = edu.start_year if edu.start_year else ""
        end_year = edu.end_year if edu.end_year else "Present"
        document.append(ResumeSubheading(arguments=[
            edu.institution,
            edu.location if edu.location else "",
            edu.degree if edu.degree else "",
            start_year + " - " + end_year,
        ]))
    document.append(NoEscape(r"\resumeSubHeadingListEnd"))
    
def add_projects(document: Document, projects: List[Project]):
    document.append(NoEscape(r"\section{Projects}"))
    document.append(NoEscape(r"\resumeSubHeadingListStart"))
    for project in projects:
        document.append(ResumeProjectHeading(arguments=[
            NoEscape(r"{\textbf{"+project.name+r"} $|$ \emph{"+", ".join(project.technologies)+r"}}"),
            ""
        ]))
        document.append(NoEscape(r"\resumeItemListStart"))
        for desc in project.description:
            document.append(ResumeItem(desc))
        document.append(NoEscape(r"\resumeItemListEnd"))
    document.append(NoEscape(r"\resumeSubHeadingListEnd"))
    
def add_skills(document: Document, skills: Dict[str, List[str]]):
    document.append(NoEscape(r"\section{Skills}"))
    with document.create(Itemize(options=NoEscape(r"leftmargin=0.15in, label={}"))) as itemize:
        document.append(NoEscape(r"\small\item{"))
        skill_list = dumps_list([NoEscape(r"\textbf{"+skill_category.replace("_", " ").replace("&", "\&").title()+r"}: {" + ', '.join(skill_list).replace("&", "\&")+r"} \\") for skill_category, skill_list in skills.items()])
        itemize.append(NoEscape(skill_list))
        document.append(NoEscape(r"}"))
        
def generate_resume(resume: Resume, filename="resumes/resume-"+datetime.now().strftime("%Y-%m-%d")):
    document = setup_resume()
    add_heading(document, resume)
    add_experience(document, resume.experience)
    add_education(document, resume.education)
    add_projects(document, resume.projects)
    add_skills(document, resume.skills)
    document.generate_pdf(clean_tex=False)
    return document