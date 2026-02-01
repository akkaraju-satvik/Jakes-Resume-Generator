# Jake's Resume Generator

Jake's Resume is by far one of the most popular Resume templates that many people refer to online and use tools like Overleafto generate their Resume using the template.

This tool enables to generate your resume in Jake's resume format with only just a JSON file that you provide.

## Usage

- Install the dependencies:

```bash
pip install -r requirements.txt
```

- Generate a `resume.json` in the project root using the example template JSON provided in the example directory (`example/example.json`)

- Run the script to generate the Resume PDF:

```bash
python main.py
```

- The generated Resume PDF will be available as `resume.pdf` in the `resumes/` directory.
- You can customize the output filename by modifying the `filename` parameter in `main.py`.

```python
filename = "resumes/resume-"+resume.name.replace(" ", "_")+"-"+datetime.now().strftime("%Y-%m-%d")+".pdf"
```

## Future Work

- Add support for more sections like Certifications, Awards, etc.
- Improve error handling and validation for the input JSON file.
- Generate JSON files from existing resumes using PDF parsing techniques.
- Add command-line arguments to specify input/output files.
- Create a web interface for easier resume generation.
- Integrate with cloud storage services to save and retrieve resumes.
- Add support for multiple resume templates.
- Implement unit tests for better code reliability.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Thanks to the creators of Jake's Resume template for their inspiration.
- Thanks to the developers of `pylatex` for making LaTeX generation in Python easier.
