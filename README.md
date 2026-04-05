# CS 3030 Final Project
## Systems Automation Setup Script + Python Tool

Welcome to your Final Project for CS 3030 - the culmination of everything you've learned in Bash and Python this semester. In this project, you will design a small but real-world automation workflow that sets up an environment and runs a Python script to complete a systems-admin–style task.

This project is intentionally open-ended, giving you freedom to create something meaningful while demonstrating the core scripting skills you've built throughout the course.

## Project Overview

Your final project consists of two parts working together:

### Part 1 — Bash Setup Script (setup.sh)

A Bash script that:

- Creates and/or activates a Python environment (using conda or python -m venv)
- Installs dependencies from requirements.txt
- Prepares any needed directories (e.g., output/)
- Executes your Python automation script

This script is your "one-step install & run" workflow. The project using your scripting skills to mirror real DevOps and automation work.

### Part 2 - Python Automation Script (automation.py)

A Python program that performs a systems-administration–style task.

You may choose any task in this category, such as:

- Log parsing or report generation
- Detecting large files, duplicate files, or unused files
- A network reachability check (ping/report)
- Monitoring a directory
- Cleaning temporary files
- Summarizing disk usage
- Collecting system information
- Building a small text-based dashboard
- Any similar automation task

Your script should:

- Run without crashing
- Produce useful output
- Write results to the output/ folder (e.g., output/report.txt)

You have complete flexibility in how creative or practical you want to be.

## Required Repository Structure

Your repo must contain the following:

```
.
├── setup.sh
├── requirements.txt
├── reflection.md
├── README.md
│
├── src/
│   ├── automation.py
│   └── utils.py        # optional
│
└── output/             # generated files, ignored by git
```

You may add additional files, but do not remove required ones.

## Green Check (Autograding)

To receive the green checkmark, your repository must pass the automated GitHub Classroom workflow.

The autograder checks:

- Does setup.sh exist?
- Does setup.sh run without crashing?
- Does it install dependencies successfully?
- Does it call your Python script?
- Does running your project generate at least one file inside output/?

A passing run equals a green check. (You will still receive full instructor review — this simply validates runnable submissions.)

## How to Run Your Project

Your instructor will run:

```bash
bash setup.sh
```

Your script should handle the rest.

## Deliverables

### 1. Your Working Automation Project

All files in the required structure above.

### 2. reflection.md

A short reflection (5–8 sentences) including:

- What you built
- What worked well
- What was challenging
- How this reflects your growth in Bash/Python
- If you used any AI tools, briefly describe how (not what you prompted)

### 3. Demo Video (5-10 minutes)

**This is a critical component of your project.** Your video demonstration should be clear, concise, and comprehensive. It must include:

- A clear explanation of what your tool does and why it's useful
- A complete walkthrough running the setup.sh script from start to finish
- The Python automation result and generated output
- A demonstration of key features and functionality
- Any aspects of your project you're particularly proud of

The video is your opportunity to showcase your work and demonstrate your understanding of the project. Plan your demonstration carefully and ensure all components are clearly visible and explained.

## Recommended Resources (Optional)

If you need a refresher, these are great starting points:

## Bash

**Bash variables and loops (GNU docs)**
- https://www.gnu.org/software/bash/manual/bash.html
- https://www.gnu.org/software/bash/manual/html_node/Looping-Constructs.html

**Shell error handling**
- https://www.geeksforgeeks.org/linux-unix/how-to-exit-when-errors-occur-in-bash-scripts/
- https://www.baeldung.com/linux/bash-script-raise-error

**Shell scripting best practices**
- https://google.github.io/styleguide/shellguide.html (Google Shell Style Guide)

## Python for Automation

**RealPython: "Automating Tasks with Python"**
- https://realpython.com/modern-web-automation-with-python-and-selenium/
- https://automatetheboringstuff.com/ (Automate the Boring Stuff with Python - comprehensive resource)

**Python os and pathlib docs**
- https://docs.python.org/3/library/pathlib.html (pathlib)
- https://docs.python.org/3/library/os.path.html (os.path)

**Python file I/O reference**
- https://docs.python.org/3/tutorial/inputoutput.html
- https://docs.python.org/3/library/io.html (io module)

**Requests / subprocess / shutil**
- https://docs.python.org/3/library/subprocess.html (subprocess)
- https://docs.python.org/3/library/shutil.html (shutil)
- https://requests.readthedocs.io/ (requests)

## Virtual Environments

**python -m venv (Python docs)**
- https://docs.python.org/3/library/venv.html
- https://docs.python.org/3/tutorial/venv.html (Tutorial)

**Conda environment guide**
- https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html
- https://docs.conda.io/projects/conda/en/latest/user-guide/getting-started.html

These links are intentionally minimal — this module is designed for independence.

## Grading Rubric

| Category | Points | Description |
|----------|--------|-------------|
| Bash Setup Script | 25 | Script runs cleanly, creates environment, installs deps, and launches Python tool. |
| Python Automation Script | 30 | Runs without errors; performs meaningful sys-admin task; writes output. |
| Repository Structure & Organization | 15 | Matches required layout; code readable and well-organized. |
| **Demo Video** | **40** | **Clear, comprehensive walkthrough demonstrating full setup, tool functionality, and results. Must show complete execution and explain all key components.** |
| Reflection | 10 | Thoughtful, concise reflection including AI usage notes. |
| **Total** | **120** | |

## AI Usage Guidelines

AI tools may be used, with the following expectations:

- You must understand all code you submit.
- Your reflection must clearly describe how AI helped you.
- You remain responsible for errors introduced by AI.
- Code must be fully runnable in your repo.

This is a professional skill - use AI wisely and honestly.
