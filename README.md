# 🎓 Student Exam Score Prediction

## 📌 Project Overview

This project uses machine learning to predict students' final mathematics exam scores based on demographic, family, social, and school-related information.

The goal is to explore how different student characteristics relate to academic performance and build a regression model that estimates a student's final grade.

The project uses the **UCI Student Performance Dataset** and a Random Forest Regressor implemented with Scikit-learn.

## 🎯 Objectives

- Explore and analyze student performance data.
- Identify relationships between student characteristics and final grades.
- Perform data preprocessing and feature engineering.
- Train and evaluate regression models.
- Tune model hyperparameters using GridSearchCV.
- Build a reusable machine-learning pipeline.
- Develop an interactive Streamlit application.

## 📊 Dataset

**Dataset:** UCI Student Performance – Mathematics (`student-mat.csv`)

- Observations: 395 students
- Original features: 32 input columns
- Target variable: `G3` (final mathematics grade)
- Grade range: 0–20
- Missing values: None

The `G1` and `G2` grade columns were excluded to explore predictions without previous-period grades.

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## 🔍 Exploratory Data Analysis

Exploratory Data Analysis was performed using Jupyter Notebook.

Key observations:

- Final grades show a concentration around the middle of the grade range.
- Study time has a weak positive relationship with final grades.
- Previous failures have a negative relationship with final grades.
- Previous-period grades are strongly associated with final grades, but were excluded from the prediction features.
- No missing values were found.

**Note:** Correlation does not necessarily imply causation.

## 🤖 Machine Learning Model

Several regression algorithms were explored and evaluated.

The final model uses:

**Random Forest Regressor**

The preprocessing and prediction workflow is implemented using a Scikit-learn Pipeline.

### Model Evaluation

| Metric | Result |
|---|---:|
| MAE | 2.992 |
| MSE | 14.107 |
| RMSE | 3.756 |
| R² Score | 0.312 |

The model achieved an R² score of approximately 0.312 on the test split.

These results indicate modest predictive performance. The model is an educational demonstration, not a reliable tool for making decisions about individual students.

## 🖥️ Interactive Application

## 🖥️ Interactive Application

The project includes an interactive Streamlit application where users can enter student information and receive a predicted final mathematics grade.

🚀 **Live Demo:** https://student-exam-score-prediction-fvzeyix4nhcg9yzqgczqhr.streamlit.app/
### Run Locally

1. Clone the repository:

```bash
git clone https://github.com/zodiac-ast/student-exam-score-prediction.git
```

2. Navigate to the project folder:

```bash
cd student-exam-score-prediction
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## 📁 Project Structure

```text
Student_Exam_Score_Prediction/
│
├── data/
│   └── student-mat.csv
│
├── notebooks/
│   └── student_performance_analysis.ipynb
│
├── models/
│   └── student_grade_model.pkl
│
├── main.py
├── app.py
├── requirements.txt
└── README.md
```

## ⚠️ Limitations

- The dataset contains only 395 student records.
- The model has modest predictive performance.
- The test set was inspected during model development, so its metrics should not be treated as an independent final evaluation.
- Predictions are estimates and should not be used to make high-stakes academic decisions.

## 👨‍💻 Author

**GitHub:** [zodiac-ast](https://github.com/zodiac-ast)

---

⭐ If you find this project interesting, feel free to explore the repository!
