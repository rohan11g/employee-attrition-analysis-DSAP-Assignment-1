# Ethics Report: Employee Attrition Analytics

**Principle:** attrition analytics should help organisations *improve working conditions and support employees*. It must never be used to harm them.

## 1. Data Privacy
HR data contains personal and sensitive information (age, gender, marital status, income, performance). Collect and use only what is necessary (data minimisation), define the purpose in advance, and avoid using data for purposes employees were not told about. Relevant frameworks include India's Digital Personal Data Protection Act 2023 and, for EU staff, the GDPR; confirm local requirements with legal counsel.

## 2. Confidentiality and Data Security
- Restrict access by role; keep an access log.
- Remove or pseudonymise direct identifiers (e.g., `EmployeeNumber`) for analysis.
- Encrypt stored data; never commit real HR data to public repositories.
- Share group-level results, with small groups suppressed, rather than individual scores, to avoid re-identification.

## 3. Employee Consent and Awareness
Employees should be informed what data is used, why and how long it is kept, ideally through a clear privacy notice and, where required by law, consent. Employees should know whether their data feeds a prediction system and have a channel to ask questions or object.

## 4. Bias and Discrimination
Models learn from past data, which may reflect past unfairness.
- **Gender bias:** a model could score women or men as higher risk because of historical hiring, promotion or pay gaps. Decisions based on this would repeat those gaps.
- **Age bias:** younger or older staff might be flagged because of age-linked patterns, which could lead to unfair treatment such as being passed over for opportunities.
- **Proxy variables:** removing `Gender` or `Age` is not enough, because other features (e.g., `MaritalStatus`, `TotalWorkingYears`) can act as proxies.
- Marital status is sensitive and personal; its use should be justified or avoided.

## 5. Fairness
Compare error rates (false positives, false negatives, recall) across gender and age groups in any future model, document gaps, and adjust or stop use if gaps are unacceptable. Fairness is a continuing check, not a one-time test.

## 6. Transparency and Explainability
Prefer interpretable models, or add explanations (feature importance, SHAP). Document what the model does, what data it uses, its error rates and its limits. Employees and HR staff should be able to understand, in plain language, why a group is considered at higher risk.

## 7. Responsible Use of Predictions
A prediction is a **probability, not a fact**. Use scores to prioritise *supportive conversations and organisational fixes* (workload, pay review, career paths), and combine them with human judgement and direct conversations.

## 8. Human Oversight
A trained human must review any action influenced by the model. The model must never trigger automatic decisions. A named owner is responsible for the system, with a route for employees to challenge outcomes and for periodic audits.

## 9. Limitations of Prediction
- Fictional, one-time data; real behaviour changes over time.
- Cannot capture personal reasons (health, family, relocation) or labour-market shifts.
- Minority-class prediction is difficult; errors in both directions are unavoidable.
- Correlation is not causation: a feature that predicts leaving is not proven to *cause* leaving.

## 10. Why the Model Must Not Be Used to Punish or Monitor
The model must not be used to punish, terminate, demote, deny promotions or training, discriminate, or covertly monitor employees. Reasons:
1. **Predictions can be wrong.** Penalising someone for something they have not done is unjust.
2. **Self-fulfilling harm.** Treating a person as a flight risk can reduce trust and push them to leave.
3. **Biased inputs lead to discriminatory outcomes**, with possible legal exposure.
4. **Chilling effect.** Surveillance damages trust, morale and honest feedback, increasing the attrition the project aims to reduce.
5. **Purpose limitation.** Data collected for support should not be repurposed for discipline.

## 11. Risks of Penalising Employees
Loss of trust, lower engagement, legal disputes, reputational damage, discrimination claims, and poorer retention.

## 12. Ethical Retention Interventions
- Review workload and overtime; improve work-life balance and flexible working.
- Benchmark pay and clarify promotion paths.
- Offer mentoring, learning budgets and career conversations.
- Train managers and improve team environment.
- Run anonymous surveys and act visibly on results.
- Offer stay conversations that are voluntary and non-judgemental.

## 13. Responsible Ways HR Can Use Analytics
Use group-level insight to find *systemic* problems (e.g., one department with heavy overtime), evaluate whether interventions work, audit fairness in pay and promotion, and improve workplace conditions. Measure and share outcomes openly.

## 14. Ethical Checklist for This Project
- [x] Public, fictional dataset; no real personal data used
- [x] No model deployed; no individual decisions made
- [ ] Fairness audit planned before any future model use
- [ ] Human-in-the-loop and appeal process defined before any real deployment
