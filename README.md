# Week 1 Assessment - Employee Data Analysis Project

## Project Overview

This project demonstrates Python programming, Object-Oriented Programming (OOP), Exception Handling, File Handling, REST API Integration, NumPy, Pandas, Matplotlib, Jupyter Notebook, and Git.

The objective of this project is to analyze employee data, clean missing and duplicate records, compare department salaries, and generate meaningful visualizations for business insights.

---

## Project Features

### Task 1 - Python Core, OOP and Error Handling

- Functions with default arguments
- Usage of *args and **kwargs
- Employee and Manager classes
- Inheritance and Method Overriding
- Custom Exceptions
- Exception Handling
- List Comprehensions
- Map, Filter, and Lambda Functions

### Task 2 - Files, APIs and Environment Variables

- CSV File Handling
- JSON File Creation
- High Earners Extraction
- REST API Integration using Requests
- API Error and Timeout Handling
- Environment Variable Management using python-dotenv
- Virtual Environment Setup

### Task 3 - Data Analysis and Visualization

- NumPy Arrays and Broadcasting
- Pandas Data Cleaning
- Missing Value Handling
- Duplicate Record Removal
- Department Salary Analysis
- Employee Headcount Analysis
- Data Merging using Inner, Left and Outer Joins
- Data Visualization using Matplotlib

### Task 4 - Git, Terminal and Jupyter Notebook

- Git Feature Branch Workflow
- Terminal Commands
- Jupyter Notebook Documentation
- Performance Testing using %timeit
- Notebook Export using nbconvert

---

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Requests
- Python-dotenv
- Jupyter Notebook
- Git
- GitHub
- Visual Studio Code

---

## Project Structure

```text
Week 1 Assignment/
│
├── data/
│   ├── employees.csv
│   ├── employees.json
│   └── high_earners.json
│
├── scripts/
│   ├── task1.py
│   ├── task2.py
│   └── task3.py
│
├── notebooks/
│   └── employee_analysis.ipynb
│
├── images/
│   ├── salary_distribution.png
│   ├── department_salary.png
│   ├── employee_headcount.png
│   └── workflow.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Setup Instructions

### Clone Repository

```bash
git clone https://github.com/syedbashawd65-spec/Mahaboob-basha.git
cd Mahaboob-basha
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
API_KEY=your_api_key_here
```

---

## Running the Project

### Run Python Scripts

```bash
python task1.py
python task2.py
python task3.py
```

### Launch Jupyter Notebook

```bash
jupyter notebook
```

Open:

```text
employee_analysis.ipynb
```

---

## Key Findings

- Five employees earn more than ₹50,000.
- Chennai has four employees in the dataset.
- IT department has the highest employee headcount.
- Finance department has the highest average salary.
- Marketing department appears only in the outer join analysis.

---

## Limitations

- Small sample dataset.
- Missing salary values handled using median imputation.
- Department budget values are illustrative.
- Results should not be generalized to large organizations.

---

## Git Workflow

```bash
git checkout -b feature/analysis
git add .
git commit -m "Implemented employee analysis project"
git push origin feature/analysis
```

---

## Author

**Syed Mahaboob Basha**

GitHub: https://github.com/syedbashawd65-spec

---

## Conclusion

This project demonstrates an end-to-end Python data analysis workflow, including data collection, cleaning, transformation, visualization, API integration, Jupyter Notebook documentation, and version control using Git and GitHub.
