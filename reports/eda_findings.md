# EDA Findings (auto-generated from the dataset)

Source file: `WA_Fn-UseC_-HR-Employee-Attrition.csv`

## 1. Shape
- Rows: **1470**, Columns: **35**

## 2. Data types

| dtype   |   columns |
|:--------|----------:|
| int64   |        26 |
| str     |         9 |

## 3. Missing values
- Total missing cells: **0**
- Columns with any missing value: **none**

## 4. Duplicates
- Fully duplicated rows: **0**
- Duplicate `EmployeeNumber` values: **0**

## 5. Column groups detected from the data
- Constant columns (no information): `['EmployeeCount', 'Over18', 'StandardHours']`
- Identifier: `EmployeeNumber`
- Ordinal-coded columns: `['Education', 'EnvironmentSatisfaction', 'JobInvolvement', 'JobLevel', 'JobSatisfaction', 'PerformanceRating', 'RelationshipSatisfaction', 'StockOptionLevel', 'WorkLifeBalance']`
- Categorical (text) columns: `['BusinessTravel', 'Department', 'EducationField', 'Gender', 'JobRole', 'MaritalStatus', 'OverTime']`
- Numeric columns: `['Age', 'DailyRate', 'DistanceFromHome', 'HourlyRate', 'MonthlyIncome', 'MonthlyRate', 'NumCompaniesWorked', 'PercentSalaryHike', 'TotalWorkingYears', 'TrainingTimesLastYear', 'YearsAtCompany', 'YearsInCurrentRole', 'YearsSinceLastPromotion', 'YearsWithCurrManager']`

## 6. Descriptive statistics (numeric columns)

|                         |   count |     mean |     std |   min |   25% |     50% |      75% |   max |
|:------------------------|--------:|---------:|--------:|------:|------:|--------:|---------:|------:|
| Age                     |    1470 |    36.92 |    9.14 |    18 |    30 |    36   |    43    |    60 |
| DailyRate               |    1470 |   802.49 |  403.51 |   102 |   465 |   802   |  1157    |  1499 |
| DistanceFromHome        |    1470 |     9.19 |    8.11 |     1 |     2 |     7   |    14    |    29 |
| HourlyRate              |    1470 |    65.89 |   20.33 |    30 |    48 |    66   |    83.75 |   100 |
| MonthlyIncome           |    1470 |  6502.93 | 4707.96 |  1009 |  2911 |  4919   |  8379    | 19999 |
| MonthlyRate             |    1470 | 14313.1  | 7117.79 |  2094 |  8047 | 14235.5 | 20461.5  | 26999 |
| NumCompaniesWorked      |    1470 |     2.69 |    2.5  |     0 |     1 |     2   |     4    |     9 |
| PercentSalaryHike       |    1470 |    15.21 |    3.66 |    11 |    12 |    14   |    18    |    25 |
| TotalWorkingYears       |    1470 |    11.28 |    7.78 |     0 |     6 |    10   |    15    |    40 |
| TrainingTimesLastYear   |    1470 |     2.8  |    1.29 |     0 |     2 |     3   |     3    |     6 |
| YearsAtCompany          |    1470 |     7.01 |    6.13 |     0 |     3 |     5   |     9    |    40 |
| YearsInCurrentRole      |    1470 |     4.23 |    3.62 |     0 |     2 |     3   |     7    |    18 |
| YearsSinceLastPromotion |    1470 |     2.19 |    3.22 |     0 |     0 |     1   |     3    |    15 |
| YearsWithCurrManager    |    1470 |     4.12 |    3.57 |     0 |     2 |     3   |     7    |    17 |

## 7. Target variable: Attrition
| Attrition   |   count |   percent |
|:------------|--------:|----------:|
| No          |    1233 |     83.88 |
| Yes         |     237 |     16.12 |

- Imbalance ratio (No : Yes) = **5.20 : 1**

## 8. Skewness of numeric columns (|skew| > 1 means strongly skewed)

|                         |   skew |
|:------------------------|-------:|
| YearsSinceLastPromotion |   1.98 |
| YearsAtCompany          |   1.76 |
| MonthlyIncome           |   1.37 |
| TotalWorkingYears       |   1.12 |
| NumCompaniesWorked      |   1.03 |
| DistanceFromHome        |   0.96 |
| YearsInCurrentRole      |   0.92 |
| YearsWithCurrManager    |   0.83 |
| PercentSalaryHike       |   0.82 |
| TrainingTimesLastYear   |   0.55 |
| Age                     |   0.41 |
| MonthlyRate             |   0.02 |
| DailyRate               |  -0    |
| HourlyRate              |  -0.03 |

## 9. Mean of numeric columns by Attrition

|                         |       No |      Yes |
|:------------------------|---------:|---------:|
| Age                     |    37.56 |    33.61 |
| DailyRate               |   812.5  |   750.36 |
| DistanceFromHome        |     8.92 |    10.63 |
| HourlyRate              |    65.95 |    65.57 |
| MonthlyIncome           |  6832.74 |  4787.09 |
| MonthlyRate             | 14265.8  | 14559.3  |
| NumCompaniesWorked      |     2.65 |     2.94 |
| PercentSalaryHike       |    15.23 |    15.1  |
| TotalWorkingYears       |    11.86 |     8.24 |
| TrainingTimesLastYear   |     2.83 |     2.62 |
| YearsAtCompany          |     7.37 |     5.13 |
| YearsInCurrentRole      |     4.48 |     2.9  |
| YearsSinceLastPromotion |     2.23 |     1.95 |
| YearsWithCurrManager    |     4.37 |     2.85 |

## 10. Attrition rate (%) by category

### BusinessTravel

| BusinessTravel    |   count |   attrition_rate_% |
|:------------------|--------:|-------------------:|
| Travel_Frequently |     277 |              24.91 |
| Travel_Rarely     |    1043 |              14.96 |
| Non-Travel        |     150 |               8    |

### Department

| Department             |   count |   attrition_rate_% |
|:-----------------------|--------:|-------------------:|
| Sales                  |     446 |              20.63 |
| Human Resources        |      63 |              19.05 |
| Research & Development |     961 |              13.84 |

### EducationField

| EducationField   |   count |   attrition_rate_% |
|:-----------------|--------:|-------------------:|
| Human Resources  |      27 |              25.93 |
| Technical Degree |     132 |              24.24 |
| Marketing        |     159 |              22.01 |
| Life Sciences    |     606 |              14.69 |
| Medical          |     464 |              13.58 |
| Other            |      82 |              13.41 |

### Gender

| Gender   |   count |   attrition_rate_% |
|:---------|--------:|-------------------:|
| Male     |     882 |              17.01 |
| Female   |     588 |              14.8  |

### JobRole

| JobRole                   |   count |   attrition_rate_% |
|:--------------------------|--------:|-------------------:|
| Sales Representative      |      83 |              39.76 |
| Laboratory Technician     |     259 |              23.94 |
| Human Resources           |      52 |              23.08 |
| Sales Executive           |     326 |              17.48 |
| Research Scientist        |     292 |              16.1  |
| Manufacturing Director    |     145 |               6.9  |
| Healthcare Representative |     131 |               6.87 |
| Manager                   |     102 |               4.9  |
| Research Director         |      80 |               2.5  |

### MaritalStatus

| MaritalStatus   |   count |   attrition_rate_% |
|:----------------|--------:|-------------------:|
| Single          |     470 |              25.53 |
| Married         |     673 |              12.48 |
| Divorced        |     327 |              10.09 |

### OverTime

| OverTime   |   count |   attrition_rate_% |
|:-----------|--------:|-------------------:|
| Yes        |     416 |              30.53 |
| No         |    1054 |              10.44 |

### JobSatisfaction

|   JobSatisfaction |   count |   attrition_rate_% |
|------------------:|--------:|-------------------:|
|                 1 |     289 |              22.84 |
|                 3 |     442 |              16.52 |
|                 2 |     280 |              16.43 |
|                 4 |     459 |              11.33 |

### WorkLifeBalance

|   WorkLifeBalance |   count |   attrition_rate_% |
|------------------:|--------:|-------------------:|
|                 1 |      80 |              31.25 |
|                 4 |     153 |              17.65 |
|                 2 |     344 |              16.86 |
|                 3 |     893 |              14.22 |

### EnvironmentSatisfaction

|   EnvironmentSatisfaction |   count |   attrition_rate_% |
|--------------------------:|--------:|-------------------:|
|                         1 |     284 |              25.35 |
|                         2 |     287 |              14.98 |
|                         3 |     453 |              13.69 |
|                         4 |     446 |              13.45 |

### StockOptionLevel

|   StockOptionLevel |   count |   attrition_rate_% |
|-------------------:|--------:|-------------------:|
|                  0 |     631 |              24.41 |
|                  3 |      85 |              17.65 |
|                  1 |     596 |               9.4  |
|                  2 |     158 |               7.59 |

## 11. Correlation with attrition (Pearson, Attrition Yes = 1)

Correlation is not causation; Pearson r with a binary target is only a rough guide.

Most negative:

|                      |      r |
|:---------------------|-------:|
| TotalWorkingYears    | -0.171 |
| JobLevel             | -0.169 |
| YearsInCurrentRole   | -0.161 |
| MonthlyIncome        | -0.16  |
| Age                  | -0.159 |
| YearsWithCurrManager | -0.156 |
| StockOptionLevel     | -0.137 |
| YearsAtCompany       | -0.134 |

Most positive:

|                         |      r |
|:------------------------|-------:|
| DistanceFromHome        |  0.078 |
| NumCompaniesWorked      |  0.043 |
| MonthlyRate             |  0.015 |
| PerformanceRating       |  0.003 |
| HourlyRate              | -0.007 |
| PercentSalaryHike       | -0.013 |
| Education               | -0.031 |
| YearsSinceLastPromotion | -0.033 |

## 12. Feature pairs with |r| >= 0.7 (possible redundancy)

|                                                |     r |
|:-----------------------------------------------|------:|
| ('MonthlyIncome', 'JobLevel')                  | 0.95  |
| ('TotalWorkingYears', 'JobLevel')              | 0.782 |
| ('PercentSalaryHike', 'PerformanceRating')     | 0.774 |
| ('MonthlyIncome', 'TotalWorkingYears')         | 0.773 |
| ('YearsAtCompany', 'YearsWithCurrManager')     | 0.769 |
| ('YearsAtCompany', 'YearsInCurrentRole')       | 0.759 |
| ('YearsInCurrentRole', 'YearsWithCurrManager') | 0.714 |
