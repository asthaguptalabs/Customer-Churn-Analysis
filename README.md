# Customer Churn Analysis & Prediction

## Project Overview
An end-to-end Customer Churn Analysis project using Python, SQL, Power BI, and Machine Learning to identify customer churn patterns, understand business risks, and predict customers likely to leave.

## Business Objectives
- Analyse customer churn behaviour and identify key factors.
- Measure churn rates across customer segments.
- Identify monthly recurring charges associated with churned customers.
- Build a machine learning model to predict customer churn.
- Develop actionable customer retention recommendations.

## Tools & Technologies
- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **SQL:** SQLite
- **Machine Learning:** Scikit-learn, Logistic Regression
- **Business Intelligence:** Power BI
- **Development:** Jupyter Notebook, VS Code

## Project Workflow
1. Data Cleaning and Preprocessing
2. Exploratory Data Analysis (EDA)
3. SQL-Based Business Analysis
4. Interactive Power BI Dashboard
5. Machine Learning Model Development
6. Model Evaluation and Comparison

## Key Business Findings
- Overall customer churn rate: **26.54%**
- Month-to-month contract churn rate: **42.71%**
- Fiber optic customer churn rate: **41.89%**
- Electronic check payment churn rate: **45.29%**
- Estimated monthly charges associated with churned customers: **139,130.85**

## Machine Learning Results

Two Logistic Regression models were developed and evaluated.

| Metric | Original Model | Balanced Model |
|---|---:|---:|
| Accuracy | 80.55% | 73.81% |
| Precision | 65.72% | 50.43% |
| Recall | 55.88% | 78.34% |
| F1-Score | 60.40% | 61.36% |
| ROC-AUC | 0.8421 | 0.8416 |

**Model Comparison:** The balanced model improved churn recall from 55.88% to 78.34%, while reducing overall accuracy. This demonstrates the trade-off between identifying more at-risk customers and generating additional false positives.

## Business Recommendations
- Focus retention campaigns on month-to-month contract customers.
- Improve early-stage customer engagement.
- Review pricing and service quality for fiber optic customers.
- Investigate customer experience issues associated with electronic check payments.
- Use churn predictions to prioritise retention outreach.

## Project Structure
```text
Customer-Churn-Analysis/
├── data/
│   ├── raw/
│   ├── processed/
│   └── customer_churn.db
├── notebooks/
│   └── customer_churn_analysis.ipynb
├── sql/
│   └── churn.sql
├── dashboard/
│   └── Customer_Churn_Analysis.pbix
├── models/
│   ├── original_churn_model.pkl
│   └── balanced_churn_model.pkl
├── create_database.py
├── run_sql.py
└── README.md
```

## Conclusion
This project demonstrates an end-to-end analytics workflow combining data preparation, exploratory analysis, SQL querying, business intelligence reporting, and predictive modelling. The findings provide insights into customer churn behaviour and potential retention strategies.

*Note: Model performance is evaluated on a held-out test dataset. The results are baseline estimates and would require further validation before production use.*
