# Project 01: Exploratory Data Analysis (EDA) on Titanic

**Intern:** Abhijeet Kumar Prajapati  
**Program:** Virtual Internship – Data Science & AI (InternCircle)  

## Objective
Perform comprehensive Exploratory Data Analysis (EDA) on the Titanic dataset using Python and Pandas to clean raw data and uncover key statistical survival insights.

## Workflow & Implementation
1. **Data Inspection:** Examined dataset structure, column types, and summary statistics using `.head()`, `.info()`, and `.describe()`.
2. **Data Cleaning:**
   - Removed duplicate records and dropped the `deck` column due to excessive missing values.
   - Imputed missing `age` values using the median and `embarked` values using the mode.
   - Exported the cleaned dataset to `titanic_cleaned.csv`.
3. **Grouping & Aggregation:** Analyzed passenger survival rates, average fares, and age distributions grouped by passenger class (`pclass`) and gender (`sex`).

## Key Insights
- **Passenger Class Impact:** First-class passengers had a significantly higher survival rate compared to second- and third-class passengers.
- **Gender Impact:** Female passengers had a substantially higher survival rate and average ticket fare than male passengers.

## How to Run
```bash
pip install pandas seaborn
python titanic_eda.py