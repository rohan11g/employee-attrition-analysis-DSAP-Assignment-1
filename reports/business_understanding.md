# Business Understanding

## 1. Key terms
| Term | Meaning | Example |
|---|---|---|
| **Attrition** | Employees leave and are *not* replaced, so headcount shrinks (e.g., retirement, resignation, role eliminated). In HR datasets the word is often used loosely for "left the company". | 12 people leave and 5 roles are closed |
| **Turnover** | Employees leave **and** are replaced; measures workforce churn. | 12 leave and 12 are hired |
| **Retention** | The organisation's ability to keep employees. Opposite of leaving. | 90% of staff still employed after a year |
| **Resignation** | A *voluntary* decision by the employee to leave. One type of exit (others: dismissal, retirement, end of contract). | Employee gives notice for a better offer |

The IBM dataset has one `Attrition` column (Yes/No) and does not separate voluntary from involuntary exits, which is a limitation.

## 2. Why attrition is a problem
- **Financial:** recruiting, interviewing, onboarding and training a replacement costs money, often a significant fraction of annual salary (the exact figure varies by company and role and must be measured, not assumed).
- **Operational:** vacancies delay projects; teams re-distribute work.
- **Productivity:** new hires take time to become effective; leavers disengage during notice.
- **Loss of experience:** knowledge, client relationships and mentoring capacity leave with people.
- **Morale and team performance:** extra workload and visible departures lower motivation and can trigger more exits.

## 3. HR Analytics and its role
HR Analytics (people analytics) uses data and statistics to support workforce decisions. It moves HR from opinion and anecdote to evidence. Types: *descriptive* (what happened?), *diagnostic* (why?), *predictive* (what may happen?), *prescriptive* (what should we do?).

## 4. How data science helps with attrition
- Describe attrition by department, role, tenure and pay.
- Identify factors associated with leaving (e.g., overtime, promotion gaps).
- Estimate risk levels to prioritise supportive actions (future work).
- Evaluate whether retention programmes work.

## 5. Employee retention strategies
Competitive and fair pay; career development and promotion clarity; manageable workload and work-life balance; supportive managers; recognition; learning opportunities; healthy culture; flexible work; regular feedback and stay conversations.

## 6. Stakeholders
| Stakeholder | Responsibility / interest |
|---|---|
| HR leadership / CHRO | Owns retention strategy; sponsor of the analysis |
| HR Analytics team / data scientists | Prepare data, analyse, build and validate models |
| Line managers | Act on insights; support team members |
| Senior executives / Finance | Budget, cost of attrition, strategic workforce planning |
| Employees | Affected by decisions; entitled to privacy and fairness |
| Legal / Compliance / Data-protection officer | Ensure privacy and anti-discrimination compliance |
| IT / Data security | Secure data and systems |
| Employee representatives / unions (where present) | Protect employee interests |

## 7. Scenario
See *NovaServe Technologies* in `business_problem_statement.md`.
