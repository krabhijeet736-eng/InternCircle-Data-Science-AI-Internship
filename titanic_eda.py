# Project 01: Exploratory Data Analysis (EDA) on Titanic
# Author: Abhijeet Kumar Prajapati

import pandas as pd
import seaborn as sns

# 1. Load built-in Titanic dataset
df = sns.load_dataset("titanic")

# 2. DataFrame Operations (head, info, describe)
print("=== FIRST 5 ROWS (head) ===")
print(df.head(), "\n")

print("=== DATASET INFO (info) ===")
print(df.info(), "\n")

print("=== STATISTICAL SUMMARY (describe) ===")
print(df.describe(), "\n")

# 3. Handling Missing Values and Duplicates
print("=== MISSING VALUES BEFORE CLEANING ===")
print(df.isnull().sum(), "\n")

# Drop 'deck' (too many missing values) and duplicate rows
df_clean = df.drop(columns=["deck"]).drop_duplicates().copy()

# Fill missing 'age' with median and 'embarked' with mode
df_clean["age"] = df_clean["age"].fillna(df_clean["age"].median())
df_clean["embarked"] = df_clean["embarked"].fillna(df_clean["embarked"].mode()[0])
df_clean = df_clean.dropna(subset=["embark_town"])

print("=== MISSING VALUES AFTER CLEANING ===")
print(df_clean.isnull().sum(), "\n")

# 4. Grouping and Aggregation Analysis
print("=== SURVIVAL RATE BY PASSENGER CLASS ===")
class_survival = df_clean.groupby("pclass", observed=False)["survived"].agg(["count", "mean"])
class_survival["survival_rate_%"] = (class_survival["mean"] * 100).round(2)
print(class_survival, "\n")

print("=== SURVIVAL RATE & AVERAGE FARE BY GENDER ===")
gender_stats = df_clean.groupby("sex", observed=False).agg(
    total_passengers=("survived", "count"),
    survival_rate=("survived", lambda x: round(x.mean() * 100, 2)),
    avg_fare=("fare", lambda x: round(x.mean(), 2)),
    avg_age=("age", lambda x: round(x.mean(), 1))
)
print(gender_stats)

# Save cleaned dataset
df_clean.to_csv("titanic_cleaned.csv", index=False)
print("\nSaved cleaned dataset to 'titanic_cleaned.csv'.")