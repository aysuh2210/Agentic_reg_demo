from setuptools import setup, find_packages

lst_requirements = []

with open("requirement.txt", "r") as f:
    for line in f.read():
        if line and line.startswith("-"):
            continue
        lst_requirements.append(line)
          

setup(
    name="agent_reg_demo",
    version="0.0.1",
    author="Ayush Patel",
    author_email="ayush9824538@gmail.com",
    packages=find_packages(),
    required_installs=[],
    python_required=">=3.9"

)