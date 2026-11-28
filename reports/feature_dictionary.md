# Feature Dictionary

**Dataset:** IBM HR Analytics Employee Attrition & Performance (35 columns).
**Verification note:** column names and counts match the widely documented file `WA_Fn-UseC_-HR-Employee-Attrition.csv` (35 columns). Data types and constant columns are re-checked by `src/eda.py`; confirm against your downloaded file. Rating scale meanings follow the Kaggle dataset description. "Example" values are typical of the schema; check your own `df.head()`.

**Categories used:** Target · Identifier · Constant (no information) · Numerical (continuous/count) · Binary · Nominal (unordered categorical) · Ordinal (ordered levels coded as integers).

| Feature Name | Description | Data Type | Feature Category | Example | Role in Analysis |
|---|---|---|---|---|---|
| Attrition | Whether the employee left the company | object (Yes/No) | **Target** (binary) | Yes | Variable to explain/predict |
| EmployeeNumber | Unique employee ID | int | Identifier | 1 | Exclude from analysis (no meaning) |
| EmployeeCount | Always the same value (1) | int | Constant | 1 | Drop; no information |
| StandardHours | Standard working hours, same for all | int | Constant | 80 | Drop; no information |
| Over18 | Whether employee is over 18 | object (Y) | Binary, but constant | Y | Drop; no information |
| Age | Employee age in years | int | Numerical | 41 | Input; fairness-sensitive |
| BusinessTravel | Travel frequency (Non-Travel, Travel_Rarely, Travel_Frequently) | object | Categorical (ordered-like) | Travel_Rarely | Input |
| DailyRate | Daily pay rate figure | int | Numerical | 1102 | Input; weak link to actual pay, see MonthlyIncome |
| Department | Department (Sales, Research & Development, Human Resources) | object | Nominal | Sales | Input |
| DistanceFromHome | Distance from home to workplace | int | Numerical | 1 | Input |
| Education | Education level 1 Below College, 2 College, 3 Bachelor, 4 Master, 5 Doctor | int | Ordinal | 2 | Input |
| EducationField | Field of study | object | Nominal | Life Sciences | Input |
| EnvironmentSatisfaction | Satisfaction with work environment, 1 Low – 4 Very High | int | Ordinal | 2 | Input |
| Gender | Gender | object (Male/Female) | Binary | Female | Input; **fairness audit only** |
| HourlyRate | Hourly pay rate figure | int | Numerical | 94 | Input |
| JobInvolvement | Involvement in job, 1 Low – 4 Very High | int | Ordinal | 3 | Input |
| JobLevel | Seniority level, 1 – 5 | int | Ordinal | 2 | Input |
| JobRole | Job title/role (e.g., Sales Executive, Research Scientist) | object | Nominal | Sales Executive | Input |
| JobSatisfaction | Job satisfaction, 1 Low – 4 Very High | int | Ordinal | 4 | Input |
| MaritalStatus | Single, Married or Divorced | object | Nominal | Single | Input; sensitive, treat with care |
| MonthlyIncome | Monthly income | int | Numerical | 5993 | Input |
| MonthlyRate | Monthly rate figure | int | Numerical | 19479 | Input; weak link to actual pay |
| NumCompaniesWorked | Number of companies worked at before | int | Numerical (count) | 8 | Input |
| OverTime | Whether employee works overtime | object (Yes/No) | Binary | Yes | Input |
| PercentSalaryHike | Last salary increase, percent | int | Numerical | 11 | Input |
| PerformanceRating | Performance rating, 1 Low – 4 Outstanding | int | Ordinal | 3 | Input; check how many levels actually occur |
| RelationshipSatisfaction | Satisfaction with working relationships, 1 – 4 | int | Ordinal | 1 | Input |
| StockOptionLevel | Stock option level, 0 – 3 | int | Ordinal | 0 | Input |
| TotalWorkingYears | Total years of professional experience | int | Numerical | 8 | Input |
| TrainingTimesLastYear | Training sessions attended last year | int | Numerical (count) | 0 | Input |
| WorkLifeBalance | Work-life balance, 1 Bad – 4 Best | int | Ordinal | 1 | Input |
| YearsAtCompany | Years at this company | int | Numerical | 6 | Input |
| YearsInCurrentRole | Years in current role | int | Numerical | 4 | Input |
| YearsSinceLastPromotion | Years since last promotion | int | Numerical | 0 | Input |
| YearsWithCurrManager | Years with current manager | int | Numerical | 5 | Input |

## Summary by category
- **Target:** 1 (`Attrition`)
- **Identifier:** 1 (`EmployeeNumber`)
- **Constant (drop):** 3 (`EmployeeCount`, `StandardHours`, `Over18`)
- **Binary:** `Gender`, `OverTime` (plus `Attrition`, `Over18`)
- **Nominal:** `Department`, `EducationField`, `JobRole`, `MaritalStatus`; `BusinessTravel` is categorical with a natural order
- **Ordinal (9):** `Education`, `EnvironmentSatisfaction`, `JobInvolvement`, `JobLevel`, `JobSatisfaction`, `PerformanceRating`, `RelationshipSatisfaction`, `StockOptionLevel`, `WorkLifeBalance`
- **Numerical (14):** `Age`, `DailyRate`, `DistanceFromHome`, `HourlyRate`, `MonthlyIncome`, `MonthlyRate`, `NumCompaniesWorked`, `PercentSalaryHike`, `TotalWorkingYears`, `TrainingTimesLastYear`, `YearsAtCompany`, `YearsInCurrentRole`, `YearsSinceLastPromotion`, `YearsWithCurrManager`

That gives 1 + 1 + 3 + (Gender, OverTime) 2 + 5 categorical + 9 + 14 = 35 columns, with Over18 counted once under Constant.

## Important features in simple language
- **OverTime / WorkLifeBalance / BusinessTravel:** describe workload and strain.
- **MonthlyIncome / PercentSalaryHike / StockOptionLevel:** describe reward.
- **YearsSinceLastPromotion / JobLevel / YearsAtCompany:** describe career progression.
- **JobSatisfaction / EnvironmentSatisfaction:** survey-based sentiment.
- **Age, Gender, MaritalStatus:** demographic and sensitive; use for fairness checks, not for targeting individuals.
