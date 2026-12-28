# Student Marks Analysis

## 1. Project Overview

This project analyzes student examination scores using Python. Its objective is to practice Pandas, NumPy, basic data cleaning, and statistical analysis on a real-world-style student performance dataset.

## 2. Dataset

- **Dataset:** Students Performance in Exams
- **File:** `StudentsPerformance.csv`
- **Source:** Kaggle
- **Size:** 1,000 student records and 8 columns

The dataset contains the following columns:

- gender
- race/ethnicity
- parental level of education
- lunch
- test preparation course
- math score
- reading score
- writing score

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Jupyter Notebook

## 4. Project Workflow

1. Load the CSV dataset with Pandas.
2. Explore the dataset using Pandas.
3. Check for missing values.
4. Handle missing values where necessary.
5. Calculate average, maximum, and minimum scores.
6. Verify average calculations independently using NumPy.
7. Display the final results in a Pandas DataFrame.

The dataset contained zero missing values, so no missing-value replacement was necessary.

## 5. Analysis Results

| Subject | Average Score | Maximum Score | Minimum Score |
|---|---:|---:|---:|
| Math | 66.09 | 100 | 0 |
| Reading | 69.17 | 100 | 17 |
| Writing | 68.05 | 100 | 10 |

- Reading has the highest average score.
- Math has the lowest average score.
- All three subjects have a maximum score of 100.

## 6. Project Structure

```text
Student_Marks_Analysis/
├── data/
│   ├── StudentsPerformance.csv
│   └── StudentsPerformance_Cleaned.csv
├── notebooks/
│   └── student_marks_analysis.ipynb
├── src/
│   └── analysis.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. How to Run

Run the following commands in Windows PowerShell:

```powershell
git clone https://github.com/Bilal-Ahmad1011/Student_Marks_Analysis.git
cd Student_Marks_Analysis
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter notebook
```

Open `notebooks/student_marks_analysis.ipynb` and run all notebook cells.

## 8. Key Learning Outcomes

- Dataset exploration with Pandas.
- Basic data cleaning and missing-value handling.
- Statistical calculations using Pandas.
- Numerical verification using NumPy.
- Working with Jupyter Notebook and Python project structure.
