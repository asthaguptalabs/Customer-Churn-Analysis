# Customer Churn Analysis & Prediction

An end-to-end data analytics and machine learning project that analyses customer churn patterns, quantifies business exposure, and evaluates predictive models to support customer retention decisions.

## Project Overview

Customer churn directly affects recurring revenue and long-term business growth. This project uses a telecom customer dataset to understand churn behaviour across customer segments and build baseline classification models that identify customers who may be at risk of leaving.

The workflow covers data preparation, exploratory data analysis, SQL analysis, Power BI reporting, and machine learning.

## Business Objectives

- Measure the overall customer churn rate.
- Identify customer segments with comparatively higher churn.
- Examine customer tenure, contract type, internet service, and payment method in relation to churn.
- Quantify monthly charges associated with customers who have churned.
- Compare baseline and class-weighted Logistic Regression models.
- Translate analytical findings into practical retention recommendations.

## Dataset & Data Preparation

- **Records:** 7,043 customers
- **Original fields:** 21 columns
- **Target variable:** `Churn`
- **Prepared dataset:** `data/processed/customer_churn_clean.csv`

### Data cleaning

- Removed whitespace from text fields.
- Converted `TotalCharges` to a numeric data type.
- Found 11 blank `TotalCharges` values; all belonged to customers with zero tenure, so they were treated as zero charges.
- Checked for missing values and duplicate records after cleaning.
- Checked the numerical fields `tenure`, `MonthlyCharges`, and `TotalCharges` for potential IQR-based outliers.

The cleaned dataset contains no remaining missing values. The zero-charge treatment is an explicit assumption based on the zero-tenure records.

## Tools & Technologies

| Area | Tools |
|---|---|
| Programming & analysis | Python, Pandas, NumPy |
| Visualisation | Matplotlib, Seaborn |
| Database & querying | SQLite, SQL |
| Business intelligence | Power BI |
| Machine learning | Scikit-learn, Logistic Regression |
| Development | Jupyter Notebook, VS Code |

## Project Workflow

1. **Data cleaning:** handled inconsistent values and prepared the analysis dataset.
2. **Exploratory data analysis:** examined churn distribution and key customer segments.
3. **SQL analysis:** queried churn rates, segment performance, and monthly charges associated with churned customers.
4. **Power BI dashboard:** created KPI cards and segment-level churn visualisations.
5. **Machine learning:** trained and evaluated original and class-weighted Logistic Regression pipelines.
6. **Model comparison:** assessed the trade-off between identifying more churners and generating false positives.

## Power BI Dashboard

The interactive Power BI dashboard summarises customer volume, churn, monthly charges associated with churned customers, and churn rates across key customer segments.

![Customer Churn Analysis Power BI Dashboard](dashboard/Customer_Churn_Analysis.png)

The source Power BI file is available at `dashboard/Customer_Churn_Analysis.pbix`.

## Key Business Findings

| Finding | Result |
|---|---:|
| Overall churn rate | 26.54% |
| Month-to-month contract churn rate | 42.71% |
| Fiber optic service churn rate | 41.89% |
| Electronic check payment churn rate | 45.29% |
| Monthly charges associated with churned customers | 139,130.85 |

Customers with month-to-month contracts, fiber optic service, and electronic check payments showed higher churn rates in this dataset. These are observed associations, not proof that any one factor causes churn.

The monthly charges figure represents the sum of monthly charges for customers labelled as churned. It is an estimate of monthly charges associated with churn, not a confirmed realised revenue loss.

## Machine Learning & Evaluation

Two Logistic Regression pipelines were evaluated using an 80/20 stratified train-test split. Categorical variables were one-hot encoded and numerical variables were scaled.

The second model used class weighting to give greater consideration to the minority churn class.

| Metric | Original Model | Balanced Model |
|---|---:|---:|
| Accuracy | 80.55% | 73.81% |
| Churn precision | 65.72% | 50.43% |
| Churn recall | 55.88% | 78.34% |
| Churn F1-score | 60.40% | 61.36% |
| ROC-AUC | 0.8421 | 0.8416 |

### Model interpretation

The balanced model increased churn recall from **55.88% to 78.34%**, meaning it identified a larger share of actual churners in the test set. However, its precision and overall accuracy were lower, resulting in more false-positive predictions.

The balanced model may be more useful when missing an at-risk customer is considered more costly than contacting a customer who would not churn. The appropriate model depends on the business cost of false positives and false negatives.

## Business Recommendations

- Prioritise retention analysis for month-to-month contract customers.
- Review the early customer journey and onboarding experience, particularly for newer customers.
- Investigate service quality, pricing, and support experiences among fiber optic customers.
- Examine payment-related friction for customers using electronic checks rather than assuming the payment method itself causes churn.
- Use model scores to support targeted retention outreach, with human review and monitoring of campaign outcomes.

## Project Structure

```text
Customer-Churn-Analysis/
├── data/
│   ├── processed/
│   │   └── customer_churn_clean.csv
│   └── customer_churn.db
├── notebooks/
│   └── customer_churn_analysis.ipynb
├── sql/
│   └── churn.sql
├── dashboard/
│   ├── Customer_Churn_Analysis.pbix
│   └── Customer_Churn_Analysis.png
├── models/
│   ├── original_churn_model.pkl
│   └── balanced_churn_model.pkl
├── create_database.py
├── run_sql.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## How to Run

### Prerequisites

- Python 3.15 or later, as specified in `pyproject.toml`
- [uv](https://docs.astral.sh/uv/) for environment and dependency management

### Setup

Clone the repository and move into the project directory:

```bash
git clone https://github.com/asthaguptalabs/Customer-Churn-Analysis.git
cd Customer-Churn-Analysis
```

Install the project dependencies:

```bash
uv sync
```

### Recreate the SQLite database

```bash
uv run python create_database.py
```

### Run the SQL analysis

```bash
uv run python run_sql.py
```

Open `notebooks/customer_churn_analysis.ipynb` in Jupyter to review the analysis. Open `dashboard/Customer_Churn_Analysis.pbix` in Power BI Desktop to explore the dashboard.

## Limitations

- The analysis describes patterns in the available dataset and does not establish causal relationships.
- Model metrics are based on a single held-out test split and should be validated further before operational use.
- Model performance and business value can change with new customer populations, data drift, and different retention campaign costs.
- The monthly charges associated with churn should not be interpreted as confirmed revenue loss.

## Conclusion

This project demonstrates an end-to-end analytics workflow, from data cleaning and exploratory analysis to SQL, Power BI, and predictive modelling. It highlights customer segments associated with higher churn and illustrates how model selection involves balancing churn detection against false-positive predictions.
