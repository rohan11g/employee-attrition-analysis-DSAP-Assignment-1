# Business Problem Statement

## 1. Background
Employee attrition is the reduction of a company's workforce when employees leave and are not immediately replaced. Large organisations in competitive talent markets, such as technology and professional-services firms, treat it as a key people metric because every departure removes skills, relationships and institutional knowledge.

**Scenario (illustrative and fictional):** *NovaServe Technologies* is a mid-sized IT services company with about 1,500 employees across Sales, Research & Development and Human Resources. Over several quarters, the HR Director notices that experienced employees are resigning, project teams are being reshuffled at short notice, and recruiters are under pressure to fill roles. Exit interviews are inconsistent and arrive only after the employee has decided to leave. Leadership asks the HR Analytics team: *"Can we use the data we already hold to understand why people leave and to see where attrition risk is highest, early enough to act?"*

## 2. Business Problem
The company reacts to resignations after they happen. It has no data-driven view of which factors are associated with attrition or which groups of employees are at higher risk, so retention actions (pay reviews, workload changes, career conversations) are untargeted and late.

## 3. Why the Problem Matters
- **Direct costs:** advertising, recruiter time, interviews, onboarding and training of replacements.
- **Indirect costs:** lost productivity while a role is vacant and while a new hire ramps up; overtime and stress for remaining staff.
- **Knowledge loss:** experienced employees carry client, process and technical knowledge that is slow to rebuild.
- **Morale and team performance:** repeated departures reduce trust and can trigger further resignations.
- **Strategic risk:** delayed projects and weaker customer relationships.

## 4. Objectives
1. Understand the HR dataset and the features that describe employees.
2. Identify attrition patterns by role, department, demographics, compensation, workload and satisfaction.
3. Formulate attrition as a supervised **binary classification** problem for future development.
4. Define business KPIs and keep them separate from machine-learning metrics.
5. Identify ethical risks and set rules for responsible use before any model is built.
6. Produce a project plan and repository for later phases.

## 5. Proposed Analytical Solution
A staged data-science approach: (1) business understanding, (2) dataset understanding and quality checks, (3) exploratory data analysis, (4) problem formulation, (5) ethical assessment, (6) planning. In a **future** phase, interpretable classification models would estimate attrition risk and help HR identify *organisational factors* (workload, pay, promotion gaps) to improve. This assignment covers steps 1–6 only; **no predictive model is trained here.**

## 6. Expected Outcomes
- A documented business case, feature dictionary, dataset report, workflow diagram and ethics report.
- EDA charts and statistics generated from the real dataset, with observations written from actual output.
- A clear, ethically bounded plan for future model development and evaluation.

## 7. Scope and Limitations
**In scope:** problem definition, dataset understanding, basic EDA, KPI definition, ethics, planning.
**Out of scope:** model training, deployment, causal claims, cost savings estimates, or any claim that retention improved.

**Limitations:**
- The IBM dataset is **fictional** and a single snapshot, so findings illustrate method and cannot be generalised to real firms.
- It contains no time dimension, so we cannot study *when* people leave.
- Observed associations are not causes.
- It has only a modest number of records, and the `Yes` class is a minority (see the Dataset Report for the measured figure).
- Sensitive attributes (age, gender, marital status) are present and require careful handling.
