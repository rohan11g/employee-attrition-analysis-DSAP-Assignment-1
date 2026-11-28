# Dataset Report

**Project:** Employee Attrition Problem Definition and Planning
**Dataset:** IBM HR Analytics Employee Attrition & Performance

> All figures in this report were produced by running `src/eda.py` on the downloaded file (see `reports/eda_findings.md`).

## 1. Dataset Introduction
The *IBM HR Analytics Employee Attrition & Performance* dataset is a widely used teaching dataset created by IBM data scientists. It is **fictional**, so it does not describe real employees. Each row represents one employee and each column describes demographics, job conditions, pay, satisfaction or tenure. Its purpose is to study and predict employee attrition, meaning whether an employee has left the company.

## 2. Dataset Source
- Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Mirror with DOI: IEEE DataPort, https://ieee-dataport.org/documents/ibm-hr-analytics-employee-attrition-performance (DOI 10.21227/2m1g-6v47)
- File used: `WA_Fn-UseC_-HR-Employee-Attrition.csv`
- **Licence:** secondary sources describe the data as open or educational, but exact terms are loosely specified. The licence field on the Kaggle page should be checked before redistribution. The CSV is therefore not included in this repository.

## 3. Dataset Structure
| Property | Value |
|---|---|
| Format | CSV, one record per employee |
| Records (rows) | **1,470** |
| Features (columns) | **35** |
| Integer columns (`int64`) | 26 |
| Text columns (`str`/object) | 9 |
| Target variable | `Attrition` |

The 9 text columns are `Attrition`, `Over18` and the seven categorical predictors `BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus` and `OverTime`.

## 4. Feature Description
All 35 features are documented in `reports/feature_dictionary.md`. The EDA grouped them as follows:

| Group | Columns |
|---|---|
| Target | `Attrition` |
| Identifier | `EmployeeNumber` |
| Constant (no information) | `EmployeeCount`, `Over18`, `StandardHours` |
| Ordinal-coded (9) | `Education`, `EnvironmentSatisfaction`, `JobInvolvement`, `JobLevel`, `JobSatisfaction`, `PerformanceRating`, `RelationshipSatisfaction`, `StockOptionLevel`, `WorkLifeBalance` |
| Categorical text (7) | `BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `OverTime` |
| Numerical (14) | `Age`, `DailyRate`, `DistanceFromHome`, `HourlyRate`, `MonthlyIncome`, `MonthlyRate`, `NumCompaniesWorked`, `PercentSalaryHike`, `TotalWorkingYears`, `TrainingTimesLastYear`, `YearsAtCompany`, `YearsInCurrentRole`, `YearsSinceLastPromotion`, `YearsWithCurrManager` |

## 5. Target Variable
`Attrition` is binary: **Yes** means the employee left and **No** means the employee was still employed when the data was collected. It is the variable we wish to explain and, in a future phase, predict. The dataset does not distinguish voluntary from involuntary exits.

## 6. Data Quality Assessment
| Check | Result |
|---|---|
| Missing values | 0 missing cells; no column affected |
| Duplicate rows | 0 |
| Duplicate `EmployeeNumber` | 0 |
| Constant columns | 3 (`EmployeeCount`, `Over18`, `StandardHours`) |
| Identifier column | `EmployeeNumber` (excluded from analysis) |
| Strongly skewed numeric features (\|skew\| > 1) | `YearsSinceLastPromotion` (1.98), `YearsAtCompany` (1.76), `MonthlyIncome` (1.37), `TotalWorkingYears` (1.12), `NumCompaniesWorked` (1.03) |
| Highly correlated pairs (\|r\| ≥ 0.7) | 7 pairs (see Section 12) |

Overall, the dataset is clean and complete. The main preparation needs are removing the three constant columns and the identifier, handling the class imbalance, and reviewing the correlated features.

## 7. Missing Values Analysis
No missing values were found in any of the 35 columns (0 missing cells in total), so no imputation is required at this stage. Some columns contain legitimate zeros, for example `StockOptionLevel`, `YearsSinceLastPromotion` and `NumCompaniesWorked`. These are valid values (for example, "no stock options" or "never promoted since joining"), not missing data, and should not be treated as missing.

## 8. Duplicate Analysis
There are 0 fully duplicated rows and 0 duplicated `EmployeeNumber` values. Every record is unique, which supports the integrity of the data for analysis.

## 9. Class Distribution
| Attrition | Count | Percent |
|---|---:|---:|
| No | 1,233 | 83.88% |
| Yes | 237 | 16.12% |

The imbalance ratio is **5.20 : 1** (No : Yes). The classes are therefore imbalanced, with about one in six employees having left. Charts: `01_attrition_count.png` and `02_attrition_percentage.png`. This imbalance means that a model predicting "No" for everyone would be about 84% accurate while identifying nobody who leaves. In future modelling, accuracy alone would be misleading, so stratified splitting and metrics such as recall, precision and PR-AUC will be needed.

## 10. Feature Types
Summary of feature types (details in the feature dictionary):

- 1 target variable (binary)
- 1 identifier
- 3 constant columns
- 2 binary predictors (`Gender`, `OverTime`)
- 5 other categorical predictors (`BusinessTravel`, `Department`, `EducationField`, `JobRole`, `MaritalStatus`)
- 9 ordinal-coded columns
- 14 numerical columns

Ordinal columns are stored as integers but represent ordered levels (for example, satisfaction from 1 to 4), so differences between levels are not exact measurements.

## 11. Dataset Limitations
- The data is fictional, so patterns cannot be generalised to real organisations.
- It is a single snapshot with no time information, so it is not possible to say when employees left.
- There are no exit reasons and no voluntary versus involuntary label.
- Survey-style ratings are subjective and self-reported.
- Many features overlap in meaning (see correlated pairs), which reduces how much independent information they add.
- `Age`, `Gender` and `MaritalStatus` are sensitive attributes that require fairness checks.
- Some subgroups are small, for example `WorkLifeBalance` = 1 has only 80 employees, `Human Resources` job role has 52 and `Sales Representative` has 83, so their attrition rates are less reliable.
- Observed relationships are associations, not causes.

## 12. Initial EDA Findings
Charts are stored in `visuals/generated_eda_charts/`, and every figure below comes from `reports/eda_findings.md`.

**1. Overall attrition and imbalance.** 237 of 1,470 employees (16.12%) left. The target is imbalanced at 5.20 : 1.

**2. Numeric features, leavers versus stayers (mean values).** Employees who left were younger (33.61 vs 37.56 years), earned less per month (4,787.09 vs 6,832.74), had less total experience (8.24 vs 11.86 years), and had shorter tenure at the company (5.13 vs 7.37 years). They also spent fewer years in the current role (2.90 vs 4.48) and with the current manager (2.85 vs 4.37), and lived slightly farther away (10.63 vs 8.92). The pay-rate columns `HourlyRate` and `MonthlyRate` and `PercentSalaryHike` show almost no difference between the groups. Charts: `04_key_numeric_vs_attrition.png`, `08_age_density_by_attrition.png`.

**3. Overtime.** Employees working overtime had an attrition rate of 30.53% against 10.44% for those who did not, roughly three times higher, and this is the largest gap among the categorical features examined. Chart: `06_attrition_rate_by_category.png`.

**4. Job role and department.** The `Sales Representative` role had the highest attrition rate (39.76%, 83 employees), followed by `Laboratory Technician` (23.94%) and `Human Resources` (23.08%). The lowest rates were for `Research Director` (2.50%), `Manager` (4.90%) and `Healthcare Representative` (6.87%). By department, `Sales` (20.63%) and `Human Resources` (19.05%) were higher than `Research & Development` (13.84%).

**5. Personal and travel factors.** `Single` employees had a 25.53% attrition rate compared with 12.48% for `Married` and 10.09% for `Divorced`. Employees who travel frequently had a 24.91% rate against 8.00% for those who do not travel. Attrition for women was 14.80% and for men 17.01%, a small difference that should be examined further in any future fairness audit.

**6. Satisfaction, work-life balance and stock options.** Attrition was highest for the lowest ratings: `JobSatisfaction` 1 (22.84%) versus level 4 (11.33%), and `EnvironmentSatisfaction` 1 (25.35%) versus about 13 to 15% for levels 2 to 4. `WorkLifeBalance` 1 had a 31.25% rate but only 80 employees, so it should be interpreted cautiously. `StockOptionLevel` 0 had a 24.41% attrition rate, higher than levels 1 (9.40%) and 2 (7.59%). Chart: `07_attrition_rate_by_ratings.png`.

**7. Correlation with attrition.** Linear correlations with `Attrition` (Yes = 1) are weak: the strongest are negative, with `TotalWorkingYears` (-0.171), `JobLevel` (-0.169), `YearsInCurrentRole` (-0.161), `MonthlyIncome` (-0.160) and `Age` (-0.159). The strongest positive correlation is `DistanceFromHome` (+0.078). Employees with more experience, seniority and income therefore tend to leave less often, but no single numeric feature explains attrition on its own. Categorical features such as `OverTime` and `JobRole` are not included in the Pearson matrix, which is one reason their effects appear in the rate comparisons above instead. Chart: `09_correlation_heatmap.png`.

**8. Redundant (highly correlated) features.** Seven pairs have |r| ≥ 0.7, such as `MonthlyIncome` with `JobLevel` (0.950), `TotalWorkingYears` with `JobLevel` (0.782), `PercentSalaryHike` with `PerformanceRating` (0.774), and `YearsAtCompany` with `YearsWithCurrManager` (0.769) and `YearsInCurrentRole` (0.759). Such overlap should be considered during future feature selection and model interpretation.

**9. Skewness.** Tenure-related features and income are right-skewed (for example `YearsSinceLastPromotion` 1.98 and `MonthlyIncome` 1.37), meaning most employees have low values and a few have very high ones. Medians are more representative than means for these features.

**Caution.** These are descriptive patterns in a fictional dataset. They show association, not cause: for example, overtime is linked to higher attrition here, but this analysis does not prove that overtime causes people to leave.

## 13. Conclusion
The dataset is suitable for a problem-definition and planning assignment. It has 1,470 records and 35 features with a clear binary target, no missing values and no duplicates, and it mixes numeric, ordinal and categorical features. The initial EDA shows that 16.12% of employees left, and that attrition is more common among employees who work overtime, are single, travel frequently, work in sales-related roles, earn less, have less experience and tenure, and report lower satisfaction. Before any modelling, the three constant columns and the identifier should be removed, the 5.20 : 1 class imbalance addressed, and the correlated features reviewed. Because the data includes sensitive attributes such as age, gender and marital status, fairness and ethical safeguards (see `reports/ethics_report.md`) are required.

## References
- IBM HR Analytics Employee Attrition & Performance, Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- IEEE DataPort entry, DOI 10.21227/2m1g-6v47.
- Pandas, NumPy, Matplotlib and Seaborn official documentation.