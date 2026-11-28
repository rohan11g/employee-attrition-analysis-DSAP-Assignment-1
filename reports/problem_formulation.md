# Problem Formulation and KPIs

## 1. Data science formulation
| Item | Definition |
|---|---|
| Problem type | Supervised learning, **binary classification** |
| Target variable | `Attrition` (Yes = 1, No = 0) |
| Input variables | All remaining meaningful features: demographics, job, pay, workload, satisfaction, tenure. Identifier and constant columns removed |
| Output | Probability (0 to 1) that an employee belongs to the "attrition = Yes" class |
| ML task | Estimate P(Attrition = Yes \| features) and rank employees/groups by estimated risk |
| Proposed approach (future) | Stratified train/test split, baseline (logistic regression), tree-based models, evaluate with recall/precision/ROC-AUC/PR-AUC, explain with feature importance, run a fairness audit |
| Expected prediction | A risk score or class label per employee profile, used to find *groups and conditions* needing attention |
| Business use case | Help HR prioritise supportive actions such as workload review, career conversations and pay benchmarking, **never disciplinary action** |

**Key challenges:** class imbalance (minority `Yes`), correlated features, sensitive attributes, small and fictional data, risk of data leakage (e.g., using information only known after someone leaves).

## 2. Business KPIs
These measure organisational outcomes. They are calculated from HR records, not from a model.

| KPI | Formula | Explanation |
|---|---|---|
| Attrition Rate | (Employees who left in period ÷ Average headcount in period) × 100 | Share of workforce lost |
| Employee Retention Rate | ((Employees at end − New hires in period) ÷ Employees at start) × 100 | Share of starting employees still present |
| High-Risk Employee Identification Rate | (Employees who left and had been flagged high-risk ÷ All employees who left) × 100 | Of the people who actually left, how many were flagged in advance. Needs a *future* model and follow-up data |
| Cost of Attrition | Leavers × Average cost per leaver; cost per leaver = recruitment + onboarding/training + vacancy productivity loss | Financial burden. Cost inputs must come from the company, not be assumed |
| Employee Retention Improvement | Retention rate after intervention − Retention rate before (compared against a control group where possible) | Measures whether actions worked. Requires a real intervention and a fair comparison |

**Important:** the data here is a single historical snapshot of a fictional company. **No KPI is claimed to have improved**, because no intervention or experiment has been run. Attrition Rate can be computed from this dataset's `Attrition` column as a *descriptive* figure only. Its value comes from running `src/eda.py`.

## 3. ML evaluation metrics (technical, model-level)
| Metric | What it tells you |
|---|---|
| Accuracy | Overall correct predictions; misleading when classes are imbalanced |
| Precision | Of employees flagged at risk, how many truly left |
| Recall (sensitivity) | Of employees who truly left, how many were flagged |
| F1-score | Balance of precision and recall |
| ROC-AUC / PR-AUC | Ranking quality across thresholds; PR-AUC is more informative for rare classes |
| Confusion matrix | Counts of true/false positives and negatives |
| Fairness metrics (e.g., recall gap across gender/age groups) | Whether errors fall unequally on groups |

## 4. KPIs vs ML metrics
| | Business KPIs | ML metrics |
|---|---|---|
| Measure | Organisation's real outcomes | Model's prediction quality |
| Audience | HR leaders, executives | Data scientists |
| Source | HR records, over time | Test data |
| Example | Attrition rate fell after workload changes | Recall = 0.7 on test set |
| Caution | A good ML metric does not guarantee a better KPI | Only the business outcome shows real value |
